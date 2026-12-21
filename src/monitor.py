"""RSS feed monitoring with SQLite tracking."""

import hashlib
import json
import re
import sqlite3
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional

import feedparser

from .bundle import bundle_path
from .duplicates import same_text, word_runs
from .html_text import clean_html, drop_blocks, drop_captions, opening_byline


MAX_AUTHORS = 5


def title_without_byline(title: str, author: str) -> str:
    """`title` without a "by <author>" tail, as the narration and the feed say it.

    Zvi's feed titles every post '“The Curve Bends You” by Zvi', so episodes
    opened "Summary of ... by Zvi by Zvi Mowshowitz" and closed "End of ... by
    Zvi": his name three times, in two forms, by a voice that already says it
    a different way each time. The tail is dropped only when the name after
    the last " by " is the author (whole, or their first or last name), so a
    title like "Stand by Me" is left alone.
    """
    head, sep, tail = title.rpartition(" by ")
    if not sep or not head.strip():
        return title
    names = {author.strip().lower()} | {n.lower() for n in author.split()} if author else set()
    return head.rstrip(" ,:-—") if tail.strip().strip(".").lower() in names else title


def format_authors(authors: list[str]) -> str:
    """Render an author list for speech and display: 'A', 'A and B', 'A, B and C'."""
    shown = authors[:MAX_AUTHORS]
    if not shown:
        return ""
    if len(authors) > MAX_AUTHORS:
        return ", ".join(shown) + " and others"
    if len(shown) == 1:
        return shown[0]
    return ", ".join(shown[:-1]) + " and " + shown[-1]


def extract_authors(entry) -> list[str]:
    """Pull every author name off a feedparser entry, in order; [] when it names nobody.

    feedparser exposes `authors` as a list of dicts for feeds that publish
    several (LessWrong currently emits exactly one per post, but co-authored
    posts and other feeds do not). Fall back to the single `author` string.

    Deliberately does NOT truncate: capping is a rendering decision that
    belongs to format_authors, which needs the true count to know whether to
    say "and others". Truncating here would silently drop co-authors instead.
    """
    names: list[str] = []
    for a in entry.get("authors") or []:
        name = (a.get("name") or "").strip() if isinstance(a, dict) else str(a).strip()
        if name and name not in names:
            names.append(name)
    if not names:
        single = (entry.get("author") or "").strip()
        if single:
            names = [single]
    return names


def episode_id(entry_id: str) -> str:
    """Short stable id shared by an episode's audio, transcript and bundle files."""
    return hashlib.sha256(entry_id.encode()).hexdigest()[:12]


def transcript_path(transcript_dir: Path, entry_id: str) -> Path:
    """Where a briefing's script is published for the feed's transcript link.

    feed.py writes it and cleanup deletes it. It lives here, beside episode_id,
    because feed.py imports this module, so cleanup cannot import from feed.py.
    """
    return transcript_dir / f"{entry_id}.txt"


_BRIEFING_PREFIX = "news-briefing-"


def briefing_id(date: str) -> str:
    """The entry id of the daily news briefing for `date` (YYYY-MM-DD)."""
    return f"{_BRIEFING_PREFIX}{date}"


def is_briefing(entry_id: str) -> bool:
    """Whether `entry_id` is a daily news briefing's (briefing_id)."""
    return entry_id.startswith(_BRIEFING_PREFIX)


@dataclass
class FeedEntry:
    """Represents a single RSS feed entry."""

    id: str
    title: str
    link: str
    content: str
    published: datetime
    author: str
    feed_name: str
    authors: list[str] = field(default_factory=list)
    # Read-not-heard digest for the email. Filled in during Phase 2. Each item
    # is either a plain string or {"text": ..., "url": ...} when the bullet can
    # be traced to one source article (the news briefing).
    bullets: list = field(default_factory=list)
    # The articles a synthesised entry was built from: {"title", "url",
    # "source"}. Empty for ordinary posts, which are their own source.
    sources: list[dict] = field(default_factory=list)
    # The date the item carried in the feed, which decides whether it is new
    # to us. Equal to `published` everywhere except LessWrong Curated, where
    # the feed dates an item by its curation and `published` is corrected to
    # the real posting date.
    feed_date: Optional[datetime] = None
    # What the writer model was shown and what it wrote (see src/bundle.py).
    # None for verbatim episodes, which involve no writer.
    bundle: Optional[str] = None
    # Result of the source check (src/verify.py), as a plain dict.
    fidelity: Optional[dict] = None
    # Which model wrote the script (llm.Completion.credit()), for the email's
    # "Written by" line. None for verbatim episodes.
    writer: Optional[dict] = None
    # The briefing's prediction-market context (MarketContext.to_dict()), for
    # the email's market notes and for not reporting a move twice.
    markets: Optional[dict] = None
    # What the entry's feed names as its <generator>, if anything: "Substack"
    # for a Substack publication, whose post API says who may read the post
    # (src/substack.py).
    generator: Optional[str] = None
    # The feed's description of the post, as text: beside a full text, a
    # Substack feed puts the post's subtitle there. A feed whose description
    # is the post itself gives the post. Decides whether a post is one of the
    # feed's roundups (config.Roundup).
    description: str = ""


def entry_to_dict(entry: FeedEntry) -> dict:
    """The fields a post needs to be narrated later, as plain JSON types.

    Leaves out the bullets, bundle and fidelity check, which the deferred row
    stores separately or which a verbatim post does not have.
    """
    return {
        "id": entry.id, "title": entry.title, "link": entry.link,
        "content": entry.content, "published": entry.published.isoformat(),
        "author": entry.author, "feed_name": entry.feed_name,
        "authors": list(entry.authors),
        "feed_date": entry.feed_date.isoformat() if entry.feed_date else None,
    }


def entry_from_dict(data: dict) -> FeedEntry:
    """Inverse of entry_to_dict."""
    return FeedEntry(
        id=data["id"], title=data["title"], link=data["link"], content=data["content"],
        published=datetime.fromisoformat(data["published"]), author=data["author"],
        feed_name=data["feed_name"], authors=list(data.get("authors") or []),
        feed_date=datetime.fromisoformat(data["feed_date"]) if data.get("feed_date") else None,
    )


def stored_author(row: dict) -> str:
    """The author a processed_posts row names.

    Rows predating the author column store '': they fall back to the feed
    name, which for the per-author feeds is already the person's name.
    """
    return (row.get("author") or "").strip() or row["feed_name"]


def entry_from_row(row: dict) -> FeedEntry:
    """The post a processed_posts row stores, to work on it again after its run.

    The post only: what the pipeline made of it (bullets, fidelity check,
    writer) stays in the row, where callers read it.
    """
    return FeedEntry(
        id=row["id"], title=row["title"], link=row["link"], content=row["content"] or "",
        published=datetime.fromisoformat(row["published"]), author=stored_author(row),
        feed_name=row["feed_name"],
    )


def warn_if_dead(feed, name: str, url: str) -> bool:
    """Say so when a feed returns nothing, and report True if it did.

    feedparser never raises: a 404, a DNS failure or an HTML error page all
    come back as a parsed feed with zero entries, so `except` blocks around it
    are dead code. Without this check a source that dies is indistinguishable
    from an author who simply did not post — which is how three of the news
    sources went months contributing nothing.
    """
    if feed.entries:
        return False
    status = getattr(feed, "status", None)
    reason = getattr(feed, "bozo_exception", None) or "no items"
    print(f"  WARNING: {name} returned no entries "
          f"(HTTP {status}) — {reason} <{url}>")
    return True


def entry_published(entry) -> datetime | None:
    """When a feedparser entry was published, as naive UTC; its update time if it
    gives no publication time, and None if it gives neither."""
    for field_name in ("published_parsed", "updated_parsed"):
        parsed = getattr(entry, field_name, None)
        if parsed:
            return datetime(*parsed[:6])
    return None


def entry_body(entry) -> str:
    """A feedparser entry's summary, or its description, or '' when it has neither."""
    if hasattr(entry, "summary"):
        return entry.summary
    if hasattr(entry, "description"):
        return entry.description
    return ""


def report_skipped(name: str, max_age_hours: float | None, *, stale: int, undated: int,
                   already: int, skipped: int) -> None:
    """Print one line saying how many of a feed's items were left out, and why.

    Used by fetch_feed and the news sources. Without it a source whose items
    are all out of the window, or that stops dating them, looks like a quiet day.
    """
    detail = ", ".join(filter(None, [
        f"{stale} older than {max_age_hours:g}h" if stale else "",
        f"{undated} with no date" if undated else "",
        f"{already} already narrated under another feed" if already else "",
        f"{skipped} matching skip_patterns" if skipped else "",
    ]))
    if detail:
        print(f"  {name}: skipped {detail}")


# A post is known by its id or by its link, and each lookup takes either or
# both. An empty one matches nothing: a briefing's link is ''.
_BY_ID_OR_LINK = "((? != '' AND id = ?) OR (? != '' AND link = ?))"


def _id_or_link(entry_id: str, link: str) -> tuple[str, str, str, str]:
    """The parameters _BY_ID_OR_LINK takes."""
    return (entry_id, entry_id, link, link)


def _add_column(conn: sqlite3.Connection, table: str, column: str) -> None:
    """Add a TEXT column defaulting to '', unless the table has it already."""
    try:
        conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} TEXT DEFAULT ''")
    except sqlite3.OperationalError as e:
        # The one expected refusal: the file was migrated by an earlier run.
        # Anything else (a locked or read-only file) is a migration that failed.
        if "duplicate column name" not in str(e):
            raise


def stored_json(row: dict, column: str, kind: type):
    """The JSON value a row stores in `column`, or None if it stores nothing.

    Rows written before the column existed hold ''. Anything else that is not
    JSON of the expected `kind` is corrupt, and raises naming the row: read as
    "nothing stored", it showed an episode without its digest or fidelity
    check and no one could tell why.
    """
    raw = row.get(column)
    if not raw:
        return None
    try:
        value = json.loads(raw)
    except ValueError as e:
        raise ValueError(f"row {row.get('id')!r}: {column} is not valid JSON ({e})") from e
    if not isinstance(value, kind):
        raise ValueError(f"row {row.get('id')!r}: {column} holds a {type(value).__name__}, "
                         f"not a {kind.__name__}")
    return value


class FeedMonitor:
    """Monitors RSS feeds and tracks processed posts in SQLite."""

    def __init__(self, db_path: Path):
        self.db_path = db_path
        # Feeds that returned nothing this run, for the email. A source can
        # die quietly for months otherwise — the run just looks uneventful.
        self.dead_feeds: list[str] = []
        self._init_db()

    def _init_db(self) -> None:
        """Initialize the SQLite database."""
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS processed_posts (
                    id TEXT PRIMARY KEY,
                    feed_name TEXT NOT NULL,
                    title TEXT NOT NULL,
                    link TEXT NOT NULL,
                    published TEXT NOT NULL,
                    processed_at TEXT NOT NULL,
                    audio_file TEXT
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS news_briefings (
                    date TEXT PRIMARY KEY,
                    briefing_text TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)
            # Columns added since the table was created. Rows written before
            # each existed keep '', which every reader takes as nothing stored.
            for column in (
                "content",
                # Readers fall back to the feed name.
                "author",
                # The bullet digest for the email, as a JSON array.
                "bullets",
                # The maths verdict that caused a post to be linked rather than
                # narrated, as JSON. Recorded at the moment of the decision so
                # a later report states what was decided, rather than
                # re-deriving a score that can disagree with it.
                "maths",
                # The date the feed gave the item, kept apart from the
                # publication date so a curated post can be new to us in August
                # and still say it was written in July.
                "feed_date",
                "fidelity",
                # Which model wrote the script, as JSON. The email has no
                # "Written by" line for older rows.
                "writer",
            ):
                _add_column(conn, "processed_posts", column)
            # Entries that failed mid-pipeline, so the next run tries them
            # again whatever their age. Without this a transient failure would
            # be permanent: the run counts as published, the guard stops a
            # same-day retry, and the age window has closed by the next
            # morning. The normalised script is kept so a retry can go
            # straight to TTS.
            conn.execute("""
                CREATE TABLE IF NOT EXISTS failed_entries (
                    id TEXT PRIMARY KEY,
                    link TEXT NOT NULL,
                    feed_name TEXT NOT NULL,
                    title TEXT NOT NULL,
                    attempts INTEGER NOT NULL,
                    last_error TEXT NOT NULL,
                    first_failed_at TEXT NOT NULL,
                    last_failed_at TEXT NOT NULL,
                    normalized_text TEXT NOT NULL DEFAULT ''
                )
            """)
            # Posts read out in full, held back from the first publish so a
            # long one cannot delay the briefing and the summaries, or time
            # the whole run out.
            # The first pass cleans and digests them and parks them here; a
            # second pass narrates them and publishes again. The row is the
            # hand-over between the two, and it outlives a pass that was
            # killed, so tomorrow's run picks the post up where it stopped.
            conn.execute("""
                CREATE TABLE IF NOT EXISTS deferred_entries (
                    id TEXT PRIMARY KEY,
                    link TEXT NOT NULL DEFAULT '',
                    entry TEXT NOT NULL,
                    mode TEXT NOT NULL,
                    processed_text TEXT NOT NULL DEFAULT '',
                    normalized_text TEXT NOT NULL DEFAULT '',
                    bullets TEXT NOT NULL DEFAULT '',
                    attempts INTEGER NOT NULL DEFAULT 0,
                    last_error TEXT NOT NULL DEFAULT '',
                    deferred_at TEXT NOT NULL
                )
            """)
            # Prediction-market moves the briefing has reported, so a market
            # that keeps drifting is not announced every morning: it comes
            # back only once it has moved another threshold's worth.
            conn.execute("""
                CREATE TABLE IF NOT EXISTS market_reports (
                    market_key TEXT PRIMARY KEY,
                    prob REAL NOT NULL,
                    reported_at TEXT NOT NULL
                )
            """)
            conn.commit()

    def record_market_reports(self, moves: list[dict]) -> None:
        """Remember the price at which each reported move was announced."""
        now = datetime.now().isoformat()
        with sqlite3.connect(self.db_path) as conn:
            conn.executemany(
                "INSERT OR REPLACE INTO market_reports (market_key, prob, reported_at) "
                "VALUES (?, ?, ?)", [(m["key"], m["prob"], now) for m in moves])
            conn.commit()

    def recent_market_reports(self, days: int = 7) -> dict[str, float]:
        """market key -> price when last reported, for moves reported within `days`."""
        cutoff = (datetime.now() - timedelta(days=days)).isoformat()
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM market_reports WHERE reported_at < ?", (cutoff,))
            rows = conn.execute("SELECT market_key, prob FROM market_reports").fetchall()
            conn.commit()
        return dict(rows)

    def is_processed(self, entry_id: str = "", link: str = "") -> bool:
        """Whether a post has already been processed, by id or link."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                f"SELECT 1 FROM processed_posts WHERE {_BY_ID_OR_LINK}",
                _id_or_link(entry_id, link),
            )
            return cursor.fetchone() is not None

    def get_entry(self, entry_id: str = "", link: str = "") -> Optional[dict]:
        """The stored row for a post, by id or link, or None."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            row = conn.execute(
                f"SELECT * FROM processed_posts WHERE {_BY_ID_OR_LINK}",
                _id_or_link(entry_id, link),
            ).fetchone()
            return dict(row) if row else None

    def restore_entry(self, row: dict) -> None:
        """Put a row from get_entry back, unchanged.

        Reprocessing deletes the row first so the entry looks new again; if the
        feeds then do not offer it, the episode must not simply vanish.
        """
        cols = list(row.keys())
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                f"INSERT OR REPLACE INTO processed_posts ({', '.join(cols)}) "
                f"VALUES ({', '.join('?' for _ in cols)})",
                [row[c] for c in cols],
            )
            conn.commit()

    def delete_entry(self, entry_id: str = "", link: str = "") -> list[tuple[str, str]]:
        """Delete the posts with this id or this link. Returns each one's (id, title)."""
        params = _id_or_link(entry_id, link)
        with sqlite3.connect(self.db_path) as conn:
            deleted = conn.execute(
                f"SELECT id, title FROM processed_posts WHERE {_BY_ID_OR_LINK}", params,
            ).fetchall()
            conn.execute(f"DELETE FROM processed_posts WHERE {_BY_ID_OR_LINK}", params)
            conn.commit()
            return deleted

    # Retries of a failed entry, counting the first attempt. Three mornings is
    # long enough for a provider blip and short enough that a post the
    # pipeline genuinely cannot narrate stops appearing in the email.
    MAX_ATTEMPTS = 3

    def record_failure(self, entry: FeedEntry, error: str,
                       normalized_text: Optional[str] = None) -> int:
        """Queue a failed entry for the next run. Returns the attempt count so far."""
        now = datetime.now().isoformat()
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                "SELECT attempts, first_failed_at, normalized_text FROM failed_entries WHERE id = ?",
                (entry.id,),
            ).fetchone()
            attempts = (row[0] if row else 0) + 1
            first = row[1] if row else now
            # Keep the furthest-along script we have: an attempt that fails
            # earlier than the last one (at summarisation, say) must not erase
            # a normalised script that only needed narrating.
            kept = normalized_text or (row[2] if row else "") or ""
            conn.execute(
                """
                INSERT OR REPLACE INTO failed_entries
                (id, link, feed_name, title, attempts, last_error,
                 first_failed_at, last_failed_at, normalized_text)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (entry.id, entry.link, entry.feed_name, entry.title, attempts,
                 error[:2000], first, now, kept),
            )
            conn.commit()
        return attempts

    def clear_failure(self, entry_id: str) -> None:
        """Drop an entry from the retry queue, because it went through."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM failed_entries WHERE id = ?", (entry_id,))
            conn.commit()

    def pending_failures(self) -> list[dict]:
        """Failed entries still owed a retry, oldest failure first."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(
                "SELECT * FROM failed_entries WHERE attempts < ? ORDER BY first_failed_at",
                (self.MAX_ATTEMPTS,),
            ).fetchall()
            return [dict(r) for r in rows]

    def defer_entry(self, entry: FeedEntry, mode: str, processed_text: Optional[str],
                    normalized_text: Optional[str], bullets: list) -> None:
        """Park a verbatim post for the narration pass, with what is ready so far."""
        with sqlite3.connect(self.db_path) as conn:
            # Deferring a post that is already waiting keeps its attempt count
            # and the furthest-along script, as record_failure does.
            row = conn.execute(
                "SELECT attempts, deferred_at, processed_text, normalized_text "
                "FROM deferred_entries WHERE id = ?", (entry.id,)).fetchone()
            conn.execute(
                """
                INSERT OR REPLACE INTO deferred_entries
                (id, link, entry, mode, processed_text, normalized_text, bullets,
                 attempts, last_error, deferred_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, '', ?)
                """,
                (entry.id, entry.link or "", json.dumps(entry_to_dict(entry)), mode,
                 processed_text or (row[2] if row else ""),
                 normalized_text or (row[3] if row else ""),
                 json.dumps(bullets) if bullets else "",
                 row[0] if row else 0, row[1] if row else datetime.now().isoformat()),
            )
            conn.commit()

    def deferred_entries(self) -> list[dict]:
        """Posts waiting for narration, oldest first, with `entry` as a FeedEntry."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(
                "SELECT * FROM deferred_entries ORDER BY deferred_at").fetchall()
        out = []
        for r in rows:
            row = dict(r)
            row["entry"] = entry_from_dict(json.loads(row["entry"]))
            row["bullets"] = stored_json(row, "bullets", list) or []
            out.append(row)
        return out

    def stored_texts(self) -> list[tuple[str, frozenset[int]]]:
        """(title, duplicates.word_runs of the text) of every recorded and waiting post."""
        with sqlite3.connect(self.db_path) as conn:
            texts = conn.execute("SELECT title, content FROM processed_posts").fetchall()
            texts += [(e["title"], e["content"]) for (raw,) in
                      conn.execute("SELECT entry FROM deferred_entries") for e in [json.loads(raw)]]
        return [(title, word_runs(content)) for title, content in texts if content]

    def is_deferred(self, entry_id: str = "", link: str = "") -> bool:
        """Whether a post is already waiting for narration, by id or link."""
        with sqlite3.connect(self.db_path) as conn:
            row = conn.execute(
                f"SELECT 1 FROM deferred_entries WHERE {_BY_ID_OR_LINK}",
                _id_or_link(entry_id, link)).fetchone()
        return row is not None

    def start_narration(self) -> None:
        """Count an attempt for every waiting post, before narrating any of them.

        Counted up front because a pass the job timeout kills records nothing
        afterwards; this way a post that hangs every morning still runs out of
        attempts instead of being retried for ever.
        """
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("UPDATE deferred_entries SET attempts = attempts + 1")
            conn.commit()

    def note_deferred_failure(self, entry_id: str, error: str,
                              normalized_text: Optional[str] = None) -> None:
        """Record why narration failed, keeping the furthest-along script."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "UPDATE deferred_entries SET last_error = ?, "
                "normalized_text = CASE WHEN ? != '' THEN ? ELSE normalized_text END "
                "WHERE id = ?",
                (error[:2000], normalized_text or "", normalized_text or "", entry_id))
            conn.commit()

    def drop_deferred(self, entry_id: str) -> None:
        """Forget a waiting post: it was narrated, or it ran out of attempts."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM deferred_entries WHERE id = ?", (entry_id,))
            conn.commit()

    def prune_failures(self, days: int) -> int:
        """Forget failures older than `days`, given up on or not."""
        cutoff = (datetime.now() - timedelta(days=days)).isoformat()
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "DELETE FROM failed_entries WHERE first_failed_at < ?", (cutoff,))
            conn.commit()
            return cursor.rowcount

    def mark_processed(
        self, entry: FeedEntry, audio_file: Optional[str] = None,
        content: Optional[str] = None, maths: Optional[dict] = None,
    ) -> None:
        """Mark a post as processed."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO processed_posts
                (id, feed_name, title, link, published, processed_at, audio_file, content, author, bullets, maths, feed_date, fidelity, writer)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    entry.id,
                    entry.feed_name,
                    entry.title,
                    entry.link,
                    entry.published.isoformat(),
                    datetime.now().isoformat(),
                    audio_file,
                    content or "",
                    entry.author or "",
                    json.dumps(entry.bullets) if entry.bullets else "",
                    json.dumps(maths) if maths else "",
                    entry.feed_date.isoformat() if entry.feed_date else "",
                    json.dumps(entry.fidelity) if entry.fidelity else "",
                    json.dumps(entry.writer) if entry.writer else "",
                ),
            )
            conn.commit()

    def set_bullets(self, entry_id: str, bullets: list[str]) -> None:
        """Attach a digest to an existing row without touching anything else.

        mark_processed would work but rewrites processed_at, which would make a
        backfilled old episode look like it was published today.
        """
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("UPDATE processed_posts SET bullets = ? WHERE id = ?",
                         (json.dumps(bullets) if bullets else "", entry_id))
            conn.commit()

    def get_processed_entries(self) -> list[dict]:
        """Get all processed entries."""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute(
                """
                SELECT * FROM processed_posts
                ORDER BY published DESC
                """
            )
            return [dict(row) for row in cursor.fetchall()]

    def fetch_feed(self, url: str, feed_name: str, skip_patterns: list[str] | None = None,
                   *, max_age_hours: float | None,
                   strip_patterns: list[str] | None = None,
                   strip_captions: bool = False) -> list[FeedEntry]:
        """Fetch and parse an RSS feed, returning new entries newer than the cutoff.

        `max_age_hours` is config.yaml's window. None disables the cutoff, which
        only reprocessing an old post on purpose should ever want.
        `skip_patterns`, `strip_patterns` and `strip_captions` are the feed's
        settings of those names.
        """
        feed = feedparser.parse(url)
        if warn_if_dead(feed, feed_name, url) and feed_name not in self.dead_feeds:
            self.dead_feeds.append(feed_name)
        generator = feed.feed.get("generator")
        entries = []
        # feedparser hands back naive UTC, so the cutoff must be naive UTC too.
        # datetime.now() here silently skewed the window by the machine's UTC
        # offset — an hour narrower on the BST desktop than in CI.
        now_utc = datetime.now(timezone.utc).replace(tzinfo=None)
        cutoff = (now_utc - timedelta(hours=max_age_hours)
                  if max_age_hours is not None else None)
        stale = undated = already = skipped = 0
        stored = None  # stored_texts(), read when the first entry gets that far

        for entry in feed.entries:
            entry_id = entry.get("id") or entry.get("link", "")

            # Skip entries matching title patterns (e.g. ACX open threads)
            title = entry.get("title", "Untitled")
            if skip_patterns and any(re.search(p, title, re.IGNORECASE) for p in skip_patterns):
                skipped += 1
                continue

            # A post waiting for the narration pass is not in processed_posts
            # yet, and must not come back as new while it waits.
            if self.is_processed(entry_id) or self.is_deferred(entry_id):
                continue

            # The full post where the feed carries it, else its summary.
            if hasattr(entry, "content") and entry.content:
                content = entry.content[0].get("value", "")
            else:
                content = entry_body(entry)

            published = entry_published(entry)

            if cutoff is not None:
                # An undated entry cannot be shown to be recent, and the whole
                # point of the cutoff is that nothing old slips through. Count
                # it so a feed that stops publishing dates is visible rather
                # than silently empty.
                if published is None:
                    undated += 1
                    continue
                if published < cutoff:
                    stale += 1
                    continue
            elif published is None:
                published = now_utc

            # The same post reaches us under different guids: an author feed
            # and LessWrong Curated carry identical links weeks apart (Zvi's
            # "On Writing #3" — guid f1c130ea… there, rA6pqn6kz8NvHyznT here).
            # Without this the curated copy is narrated a second time.
            link = entry.get("link", "")
            if self.is_processed(link=link) or self.is_deferred(link=link):
                already += 1
                continue

            if strip_patterns:
                content, dropped = drop_blocks(content, strip_patterns)
                if dropped:
                    print(f"  {feed_name}: left {dropped} paragraphs matching "
                          f"strip_patterns out of {title}")
            if strip_captions:
                content, dropped = drop_captions(content)
                if dropped:
                    print(f"  {feed_name}: left {dropped} picture captions out of {title}")

            # A repost under a new link: see src/duplicates.py.
            if stored is None:
                stored = self.stored_texts()
            runs = word_runs(content)
            copy_of = next((t for t, s in stored if same_text(runs, s)), None)
            if copy_of is not None:
                print(f"  {feed_name}: skipping {title}: the same text as {copy_of}")
                already += 1
                continue

            authors = extract_authors(entry)
            if not authors:
                # Transformer's guest pieces name their writer only in a byline
                # opening the post. It goes, as the spoken intro names the author.
                authors, content = opening_byline(content)
                if authors:
                    print(f"  {feed_name}: crediting {title} to {format_authors(authors)}, "
                          f"from the byline opening it")
            # The feed's name when nothing names the writer, so an episode is
            # never attributed to nobody.
            authors = authors or [feed_name]
            author = format_authors(authors)

            entries.append(
                FeedEntry(
                    id=entry_id,
                    title=entry.get("title", "Untitled"),
                    link=link,
                    content=content,
                    published=published,
                    author=author,
                    feed_name=feed_name,
                    authors=authors,
                    feed_date=published,
                    generator=generator,
                    description=clean_html(entry_body(entry)),
                )
            )

        report_skipped(feed_name, max_age_hours, stale=stale, undated=undated,
                       already=already, skipped=skipped)

        # Sort by published date (oldest first for processing)
        entries.sort(key=lambda e: e.published)
        return entries

    def store_news_briefing(self, date: str, text: str) -> None:
        """Store a news briefing for dedup across days."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO news_briefings (date, briefing_text, created_at)
                VALUES (?, ?, ?)
                """,
                (date, text, datetime.now().isoformat()),
            )
            conn.commit()

    def recent_digests(self, days: int) -> list[dict]:
        """The episodes processed in the last `days` days that have a digest, oldest first.

        Each is its feed_name, title, processed_at and bullets (the email's
        digest, which says what the audio said: src/digest.py).
        """
        cutoff = (datetime.now() - timedelta(days=days)).isoformat()
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            rows = [dict(r) for r in conn.execute(
                "SELECT id, feed_name, title, processed_at, bullets FROM processed_posts "
                "WHERE processed_at >= ? AND bullets != '' ORDER BY processed_at", (cutoff,))]
        for row in rows:
            row["bullets"] = stored_json(row, "bullets", list)
        return rows

    def get_recent_briefings(self, days: int = 5) -> list[dict]:
        """Get recent news briefings for dedup context."""
        cutoff = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.execute(
                "SELECT date, briefing_text FROM news_briefings WHERE date >= ? ORDER BY date DESC",
                (cutoff,),
            )
            return [dict(row) for row in cursor.fetchall()]

    def cleanup_old_briefings(self, days: int = 7) -> int:
        """Remove news briefings older than specified days. Returns count removed."""
        cutoff = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "DELETE FROM news_briefings WHERE date < ?", (cutoff,)
            )
            conn.commit()
            return cursor.rowcount

    def cleanup_old_entries(
        self, days: int, audio_dir: Optional[Path] = None,
        transcript_dir: Optional[Path] = None,
        sources_dir: Optional[Path] = None,
    ) -> int:
        """Remove entries added more than `days` ago and their audio/transcript files. Returns count removed.

        Retention is keyed on `processed_at` (when the episode was added to the
        podcast), NOT `published` (the original post date). Keying on `published`
        would delete a freshly-added episode whose source post is older than the
        cutoff — its audio gets generated, listed in the feed, then immediately
        deleted in the same run, leaving a 404 enclosure.
        """
        cutoff = datetime.now().timestamp() - (days * 24 * 60 * 60)
        cutoff_date = datetime.fromtimestamp(cutoff).isoformat()

        with sqlite3.connect(self.db_path) as conn:
            # Delete associated files before removing DB rows
            if audio_dir or transcript_dir or sources_dir:
                cursor = conn.execute(
                    "SELECT id, audio_file FROM processed_posts WHERE processed_at < ?",
                    (cutoff_date,),
                )
                for entry_id, audio_file in cursor.fetchall():
                    if audio_dir and audio_file:
                        path = audio_dir / audio_file
                        if path.exists():
                            path.unlink()
                    if transcript_dir:
                        txt_path = transcript_path(transcript_dir, entry_id)
                        if txt_path.exists():
                            txt_path.unlink()
                    if sources_dir:
                        md_path = bundle_path(sources_dir, episode_id(entry_id))
                        if md_path.exists():
                            md_path.unlink()

            cursor = conn.execute(
                "DELETE FROM processed_posts WHERE processed_at < ?", (cutoff_date,)
            )
            conn.commit()
            return cursor.rowcount
