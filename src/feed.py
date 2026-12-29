"""Podcast RSS feed generation."""

import re
import subprocess
import xml.etree.ElementTree as ET
from html import escape
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from .briefing_kinds import is_briefing
from .config import PodcastMetaConfig
from .monitor import (episode_id, stored_author, stored_feed_date, title_without_byline,
                      transcript_path)

ITUNES_NS = "http://www.itunes.com/dtds/podcast-1.0.dtd"
ATOM_NS = "http://www.w3.org/2005/Atom"
PODCAST_NS = "https://podcastindex.org/namespace/1.0"
ET.register_namespace("itunes", ITUNES_NS)
ET.register_namespace("atom", ATOM_NS)
ET.register_namespace("podcast", PODCAST_NS)

# The site's colours and date format, shared by the index and the episode pages.
_INK, _MUTED, _ACCENT = "#1b2024", "#66717a", "#1f6f78"
_DATE = "%d %b %Y"

_INDEX_STYLE = f"""\
h1{{font-size:26px;margin:0 0 6px}} p{{color:{_MUTED};margin:0 0 18px}}
.sub a{{display:inline-block;background:{_ACCENT};color:#fff;text-decoration:none;padding:8px 14px;border-radius:4px;margin:0 8px 8px 0}}
ul{{list-style:none;padding:0;margin:26px 0 0}} li{{padding:12px 0;border-top:1px solid #d9e0de}}
li a{{color:{_INK};text-decoration:none;font-weight:600}} li a:hover{{text-decoration:underline}}
.m{{display:block;font-size:13px;color:{_MUTED};margin-top:3px}} .m a{{color:{_ACCENT};font-weight:400}}"""

_EPISODE_STYLE = f"""\
h1{{font-size:24px;line-height:1.3;margin:0 0 6px}}
.m{{color:{_MUTED};font-size:13px;margin:0 0 22px}} a{{color:{_ACCENT}}} audio{{width:100%;margin:6px 0 14px}}
.note{{background:#fff;border-left:3px solid {_ACCENT};padding:12px 16px;margin:0 0 18px}}"""


def _page(lang: str, title: str, style: str, body: str, head: str = "") -> str:
    """A page of the site: the head and base style every page shares, around `body`.

    `title` and `body` are HTML, escaped by the caller; `style` is the page's
    own CSS rules and `head` any further head elements.
    """
    return f"""<!doctype html>
<html lang="{escape(lang)}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">{head}
<title>{title}</title>
<style>
body{{margin:0;padding:32px 20px 60px;background:#f5f7f6;color:{_INK};font:15px/1.5 -apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}}
main{{max-width:680px;margin:0 auto}}
{style}
</style></head><body><main>
{body}
</main></body></html>
"""


def _minutes(seconds: int) -> int:
    """An episode's length in whole minutes, as the pages print it: never under one."""
    return max(1, round(seconds / 60))


def _meta_line(*parts: str) -> str:
    """The grey line under an episode's title: the parts it has, between middle dots."""
    return " &middot; ".join(p for p in parts if p)


def feed_url(base_url: str) -> str:
    """Where the podcast feed is published."""
    return f"{base_url}/feed.xml"


def audio_url(base_url: str, audio_file: str) -> str:
    """Where an episode's MP3 is published."""
    return f"{base_url}/audio/{audio_file}"


def transcript_url(base_url: str, entry_id: str) -> str:
    """Where an episode's transcript is published (write_transcripts writes it)."""
    return f"{base_url}/transcripts/{entry_id}.txt"


def episode_page_url(base_url: str, entry_id: str) -> str:
    """Where an episode's own page lives. Stable from before its audio exists."""
    return f"{base_url}/episodes/{episode_id(entry_id)}.html"


@dataclass
class Episode:
    """Represents a podcast episode."""

    id: str
    title: str
    description: str
    audio_file: str
    # When the post was written, which the email and the episode pages give.
    published: datetime
    # When it reached its source feed, which the podcast feed dates and orders
    # it by: `published`, except for a post LessWrong curated days or weeks
    # after it was posted. Dated by its posting, such a post sits in podcast
    # apps below episodes already heard, where nobody finds it.
    released: datetime
    duration_seconds: int
    link: Optional[str] = None
    transcript_url: Optional[str] = None
    author: str = ""
    audio_bytes: int = 0
    # The short source name the feed and the index put before the title
    # (`source_prefix`); "" for none.
    prefix: str = ""

    @property
    def listed_title(self) -> str:
        """The title as the feed and the index list it (`prefixed_title`)."""
        return prefixed_title(self.title, self.prefix, self.author)


def newest_first(episodes: list[Episode]) -> list[Episode]:
    """The episodes in the order the feed and the index list them."""
    return sorted(episodes, key=lambda e: e.released, reverse=True)


def source_prefix(entry_id: str, feed_name: str, prefixes: dict[str, str]) -> str:
    """The short source name for an episode's listed title.

    A briefing has none. A configured feed has its `title_prefix`; any other
    source, an injected page (whose feed name is its site's domain) or a feed
    since removed from config.yaml, its feed name, without a leading "www.".
    """
    if is_briefing(entry_id):
        return ""
    if feed_name in prefixes:
        return prefixes[feed_name]
    return feed_name.removeprefix("www.")


def prefixed_title(title: str, prefix: str, author: str) -> str:
    """`title` as "PREFIX: title", without repeating a source the title already names.

    A "by <author>" tail goes first (title_without_byline), and with it the
    quotes LessWrong's podcast feed puts round the title: “Title” by Zvi.
    A title that already begins with the prefix as a whole word ("Import AI
    484: ..." under "Import") is left as it is.
    """
    if not prefix:
        return title
    bare = title_without_byline(title, author)
    if bare != title and len(bare) > 2 and bare[0] in "“\"" and bare[-1] in "”\"":
        bare = bare[1:-1]
    if re.match(rf"{re.escape(prefix)}\b", bare, re.IGNORECASE):
        return bare
    return f"{prefix}: {bare}"


class FeedGenerator:
    """Generates podcast RSS 2.0 XML feed."""

    def __init__(self, config: PodcastMetaConfig, *, retention_days: int,
                 title_prefixes: dict[str, str]):
        self.config = config
        # Feed name -> the short source name its episodes' listed titles begin with.
        self.title_prefixes = title_prefixes
        # How long an episode stays in the feed, for the site's footer.
        self.retention_days = retention_days

    @staticmethod
    def _build_briefing_description(title: str, content: str) -> str:
        """The briefing's show notes: its title, and the first sentence of every paragraph
        after the date opener."""
        paragraphs = [p.strip() for p in content.split("\n\n") if p.strip()]
        if len(paragraphs) <= 1:
            return title

        # Skip the first paragraph (date opener) and extract first sentence from each
        bullets = []
        for para in paragraphs[1:]:
            first_sentence = para.split(". ")[0].rstrip(".")
            if first_sentence:
                bullets.append(f"- {first_sentence}")

        if not bullets:
            return title

        return f"{title}\n\nTopics covered:\n" + "\n".join(bullets)

    def _get_audio_duration(self, audio_path: Path) -> int:
        """Get duration of audio file in seconds. Raises if ffprobe cannot read it.

        Uses ffprobe, which ships with the ffmpeg the pipeline already requires.
        """
        out = subprocess.run(
            [
                "ffprobe", "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(audio_path),
            ],
            capture_output=True, text=True, timeout=30, check=True,
        )
        return int(float(out.stdout.strip()))

    def _get_file_size(self, audio_path: Path) -> int:
        """Get file size in bytes."""
        return audio_path.stat().st_size

    def _format_duration(self, seconds: int) -> str:
        """Format duration as HH:MM:SS."""
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"

    def _format_rfc822(self, dt: datetime) -> str:
        """Format datetime as RFC 822."""
        return dt.strftime("%a, %d %b %Y %H:%M:%S +0000")

    @staticmethod
    def _is_url(guid: str) -> bool:
        return guid.startswith(("http://", "https://"))

    def write_index(self, episodes: list[Episode], output_path: Path) -> None:
        """A plain landing page at the site root.

        The email's "Open site" button and the feed's <link> both point at the
        Pages root, which served a 404 for as long as the podcast existed: only
        feed.xml and the share-target app were ever deployed there.
        """
        c = self.config
        rows = []
        for ep in newest_first(episodes):
            src = (f'<a href="{escape(ep.link, quote=True)}">source</a>' if ep.link else "")
            meta = _meta_line(f"{ep.published:{_DATE}}", f"{_minutes(ep.duration_seconds)} min",
                              escape(ep.author), src)
            rows.append(
                f'<li><a href="audio/{escape(ep.audio_file, quote=True)}">{escape(ep.listed_title)}</a>'
                f'<span class="m">{meta}</span></li>')
        html = _page(c.language, escape(c.title), _INDEX_STYLE, f"""\
<h1>{escape(c.title)}</h1>
<p>{escape(c.description)}</p>
<div class="sub"><a href="feed.xml">Subscribe (RSS)</a><a href="app/">Send a URL</a></div>
<ul>{"".join(rows)}</ul>
<p style="margin-top:28px;font-size:13px">{len(episodes)} episodes in the feed. Episodes are kept for {self.retention_days} days.</p>""",
                     head=f'\n<link rel="alternate" type="application/rss+xml" '
                          f'title="{escape(c.title, quote=True)}" href="feed.xml">')
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(html, encoding="utf-8")

    def write_episode_pages(self, episodes: list[Episode], waiting: list[dict],
                            pages_dir: Path) -> None:
        """One page per episode, including the ones still being narrated.

        The email goes out before the verbatim posts are narrated, so their
        "Listen" link cannot point at an MP3 yet. It points here instead: the
        page says the audio is on its way and refreshes itself, and once the
        narration pass has published it plays the episode. `waiting` is
        FeedMonitor.deferred_entries(). Pages of episodes that left the feed
        are removed, so the directory always mirrors the feed.
        """
        c = self.config
        pages_dir.mkdir(parents=True, exist_ok=True)
        wanted: dict[str, str] = {}

        def page(title: str, meta: str, body: str, refresh: bool = False) -> str:
            head = '<meta http-equiv="refresh" content="120">' if refresh else ""
            return _page(c.language, f"{escape(title)} &middot; {escape(c.title)}",
                         _EPISODE_STYLE, f"""\
<h1>{escape(title)}</h1>
<p class="m">{meta}</p>
{body}
<p class="m"><a href="../">{escape(c.title)}</a> &middot; <a href="../feed.xml">RSS feed</a></p>""",
                         head=head)

        for ep in episodes:
            meta = _meta_line(escape(ep.author), f"{ep.published:{_DATE}}",
                              f"{_minutes(ep.duration_seconds)} min" if ep.duration_seconds else "")
            src = escape(f"../audio/{ep.audio_file}", quote=True)
            link = (f' &middot; <a href="{escape(ep.link, quote=True)}">Read the original</a>'
                    if ep.link else "")
            wanted[f"{episode_id(ep.id)}.html"] = page(ep.title, meta, (
                f'<audio controls preload="none" src="{src}"></audio>\n'
                f'<p><a href="{src}">Download the MP3</a>{link}</p>'))

        for row in waiting:
            entry = row["entry"]
            name = f"{episode_id(entry.id)}.html"
            if name in wanted:
                continue  # narrated after all; the real page wins
            meta = _meta_line(escape(entry.author), f"{entry.published:{_DATE}}")
            if row.get("last_error"):
                note = ("Narration failed on the last attempt. It will be tried again "
                        "on the next run, and this page will play the episode once it "
                        "works.")
            else:
                note = ("This post is being read out in full, which takes longer than "
                        "the summaries. It will appear in the podcast feed shortly, "
                        "usually within half an hour. This page updates itself and "
                        "will play the episode once it is ready.")
            link = (f'<p><a href="{escape(entry.link, quote=True)}">Read the original</a></p>'
                    if entry.link else "")
            wanted[name] = page(entry.title, meta,
                                f'<div class="note">{escape(note)}</div>\n{link}', refresh=True)

        for stale in pages_dir.glob("*.html"):
            if stale.name not in wanted:
                stale.unlink()
        for name, html in wanted.items():
            path = pages_dir / name
            if not path.exists() or path.read_text(encoding="utf-8") != html:
                path.write_text(html, encoding="utf-8")

    def generate(self, episodes: list[Episode], output_path: Path) -> None:
        """Generate the podcast RSS feed XML."""
        # Create root element
        rss = ET.Element("rss")
        rss.set("version", "2.0")

        channel = ET.SubElement(rss, "channel")

        # Channel metadata
        ET.SubElement(channel, "title").text = self.config.title
        ET.SubElement(channel, "description").text = self.config.description
        ET.SubElement(channel, "language").text = self.config.language
        ET.SubElement(channel, "link").text = self.config.base_url

        # Atom self-link
        atom_link = ET.SubElement(channel, f"{{{ATOM_NS}}}link")
        atom_link.set("href", feed_url(self.config.base_url))
        atom_link.set("rel", "self")
        atom_link.set("type", "application/rss+xml")

        # WebSub hub. Subscribing apps are told the moment CI pings it.
        if self.config.hub_url:
            hub_link = ET.SubElement(channel, f"{{{ATOM_NS}}}link")
            hub_link.set("href", self.config.hub_url)
            hub_link.set("rel", "hub")

        # Changes on every run, so a crawler comparing channel metadata (or a
        # hub diffing two fetches) sees a new document even when only an
        # item's enclosure changed.
        ET.SubElement(channel, "lastBuildDate").text = self._format_rfc822(
            datetime.now(timezone.utc))

        # iTunes specific tags
        ET.SubElement(channel, f"{{{ITUNES_NS}}}author").text = self.config.author
        ET.SubElement(channel, f"{{{ITUNES_NS}}}explicit").text = "false"
        ET.SubElement(channel, f"{{{ITUNES_NS}}}type").text = "episodic"

        owner = ET.SubElement(channel, f"{{{ITUNES_NS}}}owner")
        ET.SubElement(owner, f"{{{ITUNES_NS}}}name").text = self.config.author
        ET.SubElement(owner, f"{{{ITUNES_NS}}}email").text = self.config.email

        if self.config.image_url:
            image = ET.SubElement(channel, f"{{{ITUNES_NS}}}image")
            image.set("href", self.config.image_url)

            # Standard RSS <image> for broader player compatibility
            rss_image = ET.SubElement(channel, "image")
            ET.SubElement(rss_image, "url").text = self.config.image_url
            ET.SubElement(rss_image, "title").text = self.config.title
            ET.SubElement(rss_image, "link").text = self.config.base_url

        # Category
        category = ET.SubElement(channel, f"{{{ITUNES_NS}}}category")
        category.set("text", self.config.category)

        # Add episodes
        for episode in newest_first(episodes):
            item = ET.SubElement(channel, "item")

            ET.SubElement(item, "title").text = episode.listed_title
            ET.SubElement(item, "description").text = episode.description
            ET.SubElement(item, "pubDate").text = self._format_rfc822(episode.released)
            # Briefing and LessWrong ids are not URLs; RSS says a guid is a
            # permalink unless it says otherwise, and validators flag it.
            guid = ET.SubElement(item, "guid")
            guid.text = episode.id
            if not self._is_url(episode.id):
                guid.set("isPermaLink", "false")

            if episode.link:
                ET.SubElement(item, "link").text = episode.link

            if episode.author:
                ET.SubElement(
                    item, f"{{{ITUNES_NS}}}author"
                ).text = episode.author

            # Enclosure (audio file)
            enclosure = ET.SubElement(item, "enclosure")
            enclosure.set("url", audio_url(self.config.base_url, episode.audio_file))
            # Detect MIME type from file extension
            if episode.audio_file.endswith(".mp3"):
                enclosure.set("type", "audio/mpeg")
            else:
                enclosure.set("type", "audio/wav")
            enclosure.set("length", str(episode.audio_bytes))

            # iTunes episode tags
            ET.SubElement(
                item, f"{{{ITUNES_NS}}}duration"
            ).text = self._format_duration(episode.duration_seconds)
            ET.SubElement(item, f"{{{ITUNES_NS}}}explicit").text = "false"
            ET.SubElement(item, f"{{{ITUNES_NS}}}episodeType").text = "full"

            # Podcast 2.0 transcript
            if episode.transcript_url:
                transcript = ET.SubElement(item, f"{{{PODCAST_NS}}}transcript")
                transcript.set("url", episode.transcript_url)
                transcript.set("type", "text/plain")

        # Write to file
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Indent XML (Python 3.9+)
        ET.indent(rss, space="  ")
        tree = ET.ElementTree(rss)
        tree.write(output_path, encoding="utf-8", xml_declaration=True)

    def load_episodes_from_db(self, db_entries: list[dict], audio_dir: Path) -> list[Episode]:
        """Load episodes from database entries. Writes nothing (see write_transcripts)."""
        episodes = []

        for entry in db_entries:
            audio_file = entry.get("audio_file")
            if not audio_file:
                continue

            audio_path = audio_dir / audio_file
            if not audio_path.exists():
                print(f"  WARNING: {entry['id']} ({entry['title']}): {audio_file} is missing; "
                      f"left out of the feed")
                continue

            duration = self._get_audio_duration(audio_path)
            audio_bytes = self._get_file_size(audio_path)
            published = datetime.fromisoformat(entry["published"])
            content = entry.get("content", "")
            briefing = is_briefing(entry["id"])
            author = stored_author(entry)

            # Build description
            if briefing and content:
                description = self._build_briefing_description(entry["title"], content)
            elif author != entry["feed_name"]:
                description = (
                    f"Audio version of {entry['title']} by {author}"
                    f" from {entry['feed_name']}"
                )
            else:
                description = f"Audio version of {entry['title']} from {entry['feed_name']}"

            # A briefing's script is its transcript, published by write_transcripts.
            transcript = (transcript_url(self.config.base_url, entry["id"])
                          if briefing and content else None)

            episodes.append(
                Episode(
                    id=entry["id"],
                    title=entry["title"],
                    description=description,
                    audio_file=audio_file,
                    published=published,
                    released=stored_feed_date(entry) or published,
                    duration_seconds=duration,
                    link=entry.get("link"),
                    transcript_url=transcript,
                    author="" if briefing else author,
                    audio_bytes=audio_bytes,
                    prefix=source_prefix(entry["id"], entry["feed_name"], self.title_prefixes),
                )
            )

        return episodes

    @staticmethod
    def write_transcripts(episodes: list[Episode], db_entries: list[dict],
                          transcript_dir: Path) -> None:
        """Write the script behind each episode's transcript link: the briefings'."""
        scripts = {row["id"]: row["content"] for row in db_entries}
        for ep in episodes:
            if ep.transcript_url:
                transcript_dir.mkdir(parents=True, exist_ok=True)
                transcript_path(transcript_dir, ep.id).write_text(scripts[ep.id],
                                                                  encoding="utf-8")
