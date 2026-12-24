"""Shared test setup: a fresh run's state, fakes for the paid and networked
services the real classes call (the LLM routes, Anthropic's Messages API for
the web search, DeepInfra's voice upload and TTS, the SMTP server and the
sender's inbox), a real MP3, and a scratch repository to run the whole
pipeline on (the `pipeline` fixture)."""

import asyncio
import email
import io
import shutil
import subprocess
import wave
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

import feedparser
import httpx
import pytest
import yaml

import src.main as main
from src import audio, bounces, lesswrong, llm, notices
from src.audio import AudioGenerator
from src.config import CONFIG_PATH, load_config
from src.markets import MarketContext, MarketScout
from src.monitor import FeedMonitor

# The real AudioGenerator joins its chunks with ffmpeg.
needs_ffmpeg = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")


@lru_cache(maxsize=1)
def silent_mp3() -> bytes:
    """Two seconds of silence as a real MP3, made with the ffmpeg the pipeline needs.

    For tests that write an episode's MP3 themselves rather than narrate it
    (narration goes through the real AudioGenerator and `tts`): the feed reads
    each episode's duration with ffprobe, which fails on a fake.
    """
    return subprocess.run(
        ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "2",
         "-c:a", "libmp3lame", "-q:a", "9", "-f", "mp3", "pipe:1"],
        capture_output=True, check=True).stdout


@pytest.fixture(autouse=True)
def _fresh_run(monkeypatch):
    """Each test starts as a new run: every account usable, no notices yet.

    `llm.dead_routes` remembers, for the rest of a run, an account that is out
    of credit, and `notices` every fallback and skip; across tests either would
    leak one test's run into the next.
    """
    monkeypatch.setattr(llm, "dead_routes", {})
    notices.reset()


class FakeApi:
    """One route's client: replies in order, records calls. An Exception reply raises;
    a (text, finish_reason) pair sets the finish reason, which is otherwise "stop"."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    async def _create(self, **kw):
        self.calls.append(kw)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        if reply == "<no-choices>":
            return SimpleNamespace(choices=None, error={"code": 502})
        reply, finish = reply if isinstance(reply, tuple) else (reply, "stop")
        content = None if reply == "<empty>" else reply
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=content), finish_reason=finish)],
            usage=SimpleNamespace(completion_tokens=3))

    def asked(self) -> list[str]:
        """The text each recorded request asked the model to work on: its last message."""
        return [call["messages"][-1]["content"] for call in self.calls]


# Anthropic's native Messages API, a paid network API, is the boundary
# `llm.native_anthropic()` returns; the web search (`llm.complete_with_web_search`,
# which markets.find_cause calls) runs on it. Tests patch `llm.native_anthropic`
# to return a FakeMessagesApi.
class FakeMessagesApi:
    """Anthropic's Messages API: each call records its request and answers with
    the next turn. A turn is a (stop_reason, content blocks) pair, such as a
    paused search; a str, a finished reply with that one text block; or an
    Exception, which the call raises."""

    def __init__(self, *turns):
        self.turns, self.requests = list(turns), []
        self.messages = SimpleNamespace(create=self._create)

    async def _create(self, **kw):
        self.requests.append({**kw, "messages": list(kw["messages"])})
        turn = self.turns.pop(0)
        if isinstance(turn, Exception):
            raise turn
        stop_reason, content = ("end_turn", [block("text", turn)]) if isinstance(turn, str) else turn
        return SimpleNamespace(stop_reason=stop_reason, content=content)


def block(kind: str, text: str = ""):
    """One content block of a Messages API reply: "text", "server_tool_use"..."""
    return SimpleNamespace(type=kind, text=text)


@pytest.fixture
def routes(monkeypatch):
    """Fake clients per route name; a route missing from the dict has no key."""
    fakes: dict[str, FakeApi] = {}
    monkeypatch.setattr(llm, "client_for", lambda route: fakes.get(route.name))

    # Effort-carrying anthropic calls take the native API; the fake anthropic
    # route answers those too, recording the effort it was sent.
    async def native(model, messages, max_tokens, effort):
        return await fakes["anthropic"]._create(model=model, messages=messages,
                                                max_tokens=max_tokens, effort=effort)
    monkeypatch.setattr(llm, "_anthropic_native", native)
    return fakes


def provider_error(error_class, status: int, message: str):
    """What an SDK raises for a provider's HTTP error: `error_class` is the
    openai or anthropic exception for `status` (InternalServerError for 500...)."""
    response = httpx.Response(status, request=httpx.Request("POST", "https://example.com"))
    return error_class(message, response=response, body={"error": {"message": message}})


def silent_wav(seconds: float = 0.1) -> bytes:
    """A short silent WAV, the shape of what DeepInfra's TTS returns for a chunk."""
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000)
        w.writeframes(b"\0\0" * int(24000 * seconds))
    return buf.getvalue()


@pytest.fixture
def narrator(monkeypatch):
    """Builds the real AudioGenerator with the configured voice sample.

    Its constructor uploads the sample to DeepInfra, a paid network call, so
    the upload (which also waits for the voice to replicate) answers with a
    fixed voice id instead. The fixture sets DEEPINFRA_API_KEY and replaces the
    upload for the whole test, so every AudioGenerator the test builds works,
    including one the code under test builds itself (main's narration pass);
    such tests request the fixture without calling it.
    """
    monkeypatch.setenv("DEEPINFRA_API_KEY", "test-key")
    monkeypatch.setattr(audio, "upload_voice_to_deepinfra", lambda voice_path, api_key: "voice-1")
    return lambda: AudioGenerator(voice_sample=load_config().tts.voice_path)


def rfc822(when: datetime) -> str:
    return when.strftime("%a, %d %b %Y %H:%M:%S GMT")


def feed_xml(*items: tuple[str, datetime | None]) -> str:
    """A minimal RSS document; a None date means the item publishes no date."""
    entries = []
    for title, when in items:
        date = f"<pubDate>{rfc822(when)}</pubDate>" if when else ""
        entries.append(
            f"<item><title>{title}</title>"
            f"<link>https://example.com/{title.replace(' ', '-')}</link>"
            f"<guid>https://example.com/{title.replace(' ', '-')}</guid>"
            f"<description>Body of {title}</description>{date}</item>"
        )
    return rss("Test feed", *entries)


def rss(title: str, *items: str, generator: str | None = None) -> str:
    """An RSS document holding `items`, each one RSS <item> element.

    `generator` is what the channel's <generator> names, if anything: a
    Substack publication's feed names "Substack".
    """
    made_by = f"<generator>{generator}</generator>" if generator else ""
    return ("<?xml version='1.0'?><rss version='2.0' "
            "xmlns:content='http://purl.org/rss/1.0/modules/content/'><channel>"
            f"<title>{title}</title>{made_by}" + "".join(items) + "</channel></rss>")


class FakeTts:
    """DeepInfra's TTS inference, a paid network API: a silent WAV per request.

    Records the text of each request. A request whose text contains any of
    `fail_on` drops its connection, as DeepInfra's did on 2026-09-08.
    """

    def __init__(self):
        self.texts: list[str] = []
        self.fail_on: set[str] = set()

    async def __call__(self, text, voice_id, api_key, http_client, *, model,
                       save_debug_wav=None, tag=""):
        self.texts.append(text)
        if any(f in text for f in self.fail_on):
            raise httpx.ReadError("connection dropped")
        return silent_wav()


@pytest.fixture
def tts(monkeypatch):
    """The FakeTts that the real AudioGenerator's TTS requests go to."""
    fake = FakeTts()
    monkeypatch.setattr(audio, "generate_with_deepinfra_async", fake)
    return fake


@pytest.fixture
def smtp(monkeypatch):
    """The messages the real send_report hands to the mail server.

    The server is a network service, so a recorder stands in for smtplib.SMTP.
    The environment names a recipient, a BCC list and a login, as CI's do.
    """
    sent = []

    class Server:
        def __init__(self, *a, **kw): pass
        def __enter__(self): return self
        def __exit__(self, *a): pass
        def starttls(self, **kw): pass
        def login(self, *a): pass
        def send_message(self, msg): sent.append(msg)

    monkeypatch.setattr("smtplib.SMTP", Server)
    for key, value in {"FEEDCAST_EMAIL_TO": "operator@example.com",
                       "FEEDCAST_EMAIL_BCC": "list@example.com",
                       "SMTP_USER": "bot@example.com", "SMTP_PASSWORD": "pw"}.items():
        monkeypatch.setenv(key, value)
    for key in ("FEEDCAST_TEST_RUN", "SMTP_PORT"):
        monkeypatch.delenv(key, raising=False)
    return sent


# What Gmail gave as its reason for each of the twelve notices of 2026-11-20.
GMAIL_BLOCKED = ("Message rejected. For more information, go to "
                 "https://support.google.com/mail/answer/69585")


def bounce_notice(recipient: str, when: datetime, action: str = "failed",
                  reason: str = GMAIL_BLOCKED,
                  sender: str = "Mail Delivery Subsystem <mailer-daemon@googlemail.com>") -> bytes:
    """A delivery status notification as Gmail writes one, for `recipient`.

    Copied from a notice of 2026-11-20 (docs/email-incident-2026-11-20.md),
    without its transport headers, HTML alternative and icon, and with the
    addresses replaced.
    """
    return f"""\
Return-Path: <>
Content-Type: multipart/report; boundary="000000000000453dbc0660ae9862"; report-type=delivery-status
To: bot@example.com
Auto-Submitted: auto-replied
Message-ID: <6affdbd7.16c24c18.930ec.3735.GMR@mx.google.com>
Date: {format_datetime(when)}
From: {sender}
Subject: Delivery Status Notification (Failure)
References: <6affdbd5.628c870a.e3c7e.b53b@mx.google.com>
In-Reply-To: <6affdbd5.628c870a.e3c7e.b53b@mx.google.com>
X-Failed-Recipients: {recipient}

--000000000000453dbc0660ae9862
Content-Type: multipart/related; boundary="000000000000454dec0660ae98d4"

--000000000000454dec0660ae98d4
Content-Type: text/plain; charset="UTF-8"


** Message blocked **

Your message to {recipient} has been blocked. See technical details below for more information.

Learn more here: https://support.google.com/mail/answer/69585

The response was:

{reason}

--000000000000454dec0660ae98d4--
--000000000000453dbc0660ae9862
Content-Type: message/delivery-status

Reporting-MTA: dns; googlemail.com
Received-From-MTA: dns; bot@example.com
Arrival-Date: {format_datetime(when)}
X-Original-Message-ID: <6affdbd5.628c870a.e3c7e.b53b@mx.google.com>

Final-Recipient: rfc822; {recipient}
Action: {action}
Status: 5.7.1
Diagnostic-Code: smtp; {reason}
Last-Attempt-Date: {format_datetime(when)}

--000000000000453dbc0660ae9862
Content-Type: text/rfc822-headers

Return-Path: <bot@example.com>
Message-ID: <6affdbd5.628c870a.e3c7e.b53b@mx.google.com>
Subject: Feedcast - 3 new episodes
From: bot@example.com
To: bot@example.com
MIME-Version: 1.0
Content-Type: multipart/alternative; boundary="===============3948882617402941873=="


--000000000000453dbc0660ae9862--
""".replace("\n", "\r\n").encode()


@pytest.fixture(autouse=True)
def inbox(monkeypatch):
    """The sender's inbox, which the real bounce check reads after every send.

    The inbox is a network service, so a stand-in for imaplib.IMAP4_SSL serves
    the notices a test puts in `inbox.notices` (raw messages, as bounce_notice
    writes them), and the wait for them is cut to nothing. As a server does,
    it finds only the messages from a sender the search names. It records the
    login and what was asked of it. Every test gets it, so that no send
    reaches a real server.
    """
    box = SimpleNamespace(notices=[], logins=[], selected=[], searches=[])

    class Inbox:
        def __init__(self, host, port, **kw):
            box.host, box.port = host, port
        def __enter__(self): return self
        def __exit__(self, *a): pass
        def login(self, user, password):
            box.logins.append((user, password))
            return "OK", [b"logged in"]
        def select(self, mailbox, readonly=False):
            box.selected.append((mailbox, readonly))
            return "OK", [str(len(box.notices)).encode()]
        def search(self, charset, *criteria):
            box.searches.append(criteria)
            senders = [c.strip('"') for c in criteria if c.startswith('"')]
            found = [str(n + 1) for n, raw in enumerate(box.notices)
                     if any(s in email.message_from_bytes(raw)["From"].lower() for s in senders)]
            return "OK", [" ".join(found).encode()]
        def fetch(self, number, parts):
            raw = box.notices[int(number) - 1]
            return "OK", [(b"%s (BODY[] {%d}" % (number, len(raw)), raw), b")"]

    monkeypatch.setattr("imaplib.IMAP4_SSL", Inbox)
    monkeypatch.setattr(bounces, "WAIT_SECONDS", 0)
    monkeypatch.delenv("IMAP_HOST", raising=False)
    return box


# --- The whole pipeline on a scratch repository ---------------------------------
#
# async_main end to end: the real config.yaml with local feed files, a real
# database, and the real cleaning, normaliser, digest, narrator, retry queue,
# feed generation and email. Stood in for, at the edges only: DeepInfra's voice
# upload and TTS (`narrator`, `tts`), the LLM accounts (`routes`), every other
# HTTP request (`Pipeline.answer`), the article download for an injected URL,
# and the mail server (`smtp`): paid APIs, the network and SMTP.

BROKEN = "https://feeds.example/broken.xml"
# The one bullet of every digest: long enough to count as one (digest.MIN_BULLET_CHARS).
BULLET = "Land value taxes work, the post argues."
ARTICLE = ("<html><head><title>Land</title></head><body><article><p>"
           + "Land value taxes work, and here is why. " * 20 + "</p></article></body></html>")


class Model(FakeApi):
    """An LLM account, a paid API, answering every call with `answer(messages)`."""

    def __init__(self, answer):
        super().__init__([])
        self.answer = answer

    async def _create(self, **kw):
        self.replies = [self.answer(kw["messages"])]
        return await super()._create(**kw)


def item(title: str, link: str, hours_ago: float = 1.0, body: str = "",
         guid: str | None = None, description: str | None = None) -> str:
    """One RSS item, its guid `link` unless `guid` is given.

    Its body, an HTML paragraph, is a sentence about land value taxes unless
    `body` (HTML) is given. The body is the item's <description>, as in a feed
    without full text, unless `description` is given: then, as in a Substack
    feed, the body is the <content:encoded> and `description` (text, entities
    allowed) the <description>.
    """
    when = datetime.now(timezone.utc) - timedelta(hours=hours_ago)
    body = f"<p>{body or f'{title}: land value taxes work, and here is why.'}</p>"
    texts = (f"<description><![CDATA[{body}]]></description>" if description is None else
             f"<description>{description}</description>"
             f"<content:encoded><![CDATA[{body}]]></content:encoded>")
    return (f"<item><title>{title}</title><link>{link}</link><guid>{guid or link}</guid>"
            f"{texts}<pubDate>{rfc822(when)}</pubDate></item>")


class Pipeline:
    """One scratch repository: its feeds, its database, and what each run emailed."""

    def __init__(self, root: Path, monkeypatch, sent: list):
        self.root, self.mp, self.sent = root, monkeypatch, sent
        self.feeds: list[dict] = []
        # The sources of each briefing that is switched on, and the settings a
        # test gave it, by its key in config.yaml.
        self.briefings: dict[str, dict] = {}
        self.maths = True
        # The RunReport main handed to send_report each time, and the keyword
        # arguments it sent it with, in step with each other.
        self.reports: list = []
        self.sent_with: list[dict] = []
        self.requests: list[httpx.Request] = []
        self.answer = lambda request: httpx.Response(404)
        self.monitor = FeedMonitor(root / "data" / "posts.db")

    def feed(self, name: str, *items: str, mode: str = "verbatim",
             generator: str | None = None, **settings) -> None:
        """A feed of `items` in config.yaml, with any other feed `settings` (`roundup`...)."""
        path = self.root / "feeds" / f"{name}.xml"
        path.parent.mkdir(exist_ok=True)
        path.write_text(rss(name, *items, generator=generator))
        self.feeds.append({"name": name, "title_prefix": name, "url": str(path), "mode": mode,
                           **settings})

    def news(self, *items: str) -> None:
        """The news briefing's one source, a local feed of `items`.

        The briefing's prediction-market scout asks Polymarket and Kalshi over
        the network, so it finds no markets here; a test that wants some
        patches MarketScout._build after this.
        """
        self._briefing("news_briefing", "BBC", items)

        async def no_markets(scout, selected):
            return MarketContext()
        self.mp.setattr(MarketScout, "_build", no_markets)

    def good_news(self, *items: str, weekday: str) -> None:
        """The weekly good-news briefing's one source, a local feed of `items`."""
        self._briefing("good_news_briefing", "Mongabay", items, weekday=weekday)

    def _briefing(self, key: str, source: str, items: tuple[str, ...], **settings) -> None:
        path = self.root / f"{key}.xml"
        path.write_text(rss(source, *items))
        self.briefings[key] = {**settings, "sources": [
            {"name": source, "url": str(path), "category": "politics"}]}

    def broken_feed(self, name: str) -> None:
        """A feed whose fetch raises, as feedparser does on a socket timeout."""
        self.feeds.append({"name": name, "title_prefix": name, "url": BROKEN, "mode": "verbatim"})

    def run(self, **env) -> str | None:
        """Run the pipeline once; the plain text of the email it sent, or None."""
        data = yaml.safe_load(CONFIG_PATH.read_text())
        data["feeds"] = self.feeds
        data["fidelity_check"] = False
        data["maths_filter"]["enabled"] = self.maths
        for key in ("news_briefing", "good_news_briefing"):
            data[key].update({"enabled": key in self.briefings, "full_text_stories": 0,
                              **self.briefings.get(key, {})})
        data["prediction_markets"]["enabled"] = "news_briefing" in self.briefings
        config = self.root / "config.yaml"
        config.write_text(yaml.safe_dump(data))
        for key, value in env.items():
            self.mp.setenv(key, value)
        before = len(self.sent)
        asyncio.run(main.async_main(config))
        if len(self.sent) == before:
            return None
        (msg,) = self.sent[before:]
        return msg.get_body(("plain",)).get_content()

    def ntfy(self) -> list[httpx.Request]:
        return [r for r in self.requests if r.url.host == "ntfy.sh"]


@pytest.fixture
def pipeline(tmp_path, monkeypatch, routes, narrator, tts, smtp):
    # `narrator` is not called: it sets the key and fake upload for main's own AudioGenerator.
    monkeypatch.setattr(main, "ROOT", tmp_path)
    for var in ("REPROCESS_ENTRY", "FORCE_VERBATIM", "INJECT_URL", "INJECT_MODE", "NTFY_TOPIC",
                "FEEDCAST_PASS", "RESEND_REPORT", "PREVIEW_BRIEFING", "FEEDCAST_EMAIL_ALWAYS",
                "GITHUB_OUTPUT", "GITHUB_ACTIONS"):
        monkeypatch.delenv(var, raising=False)
    routes["openrouter"] = Model(lambda m: m[-1]["content"])     # the normaliser repeats it
    routes["openai"] = Model(lambda m: f"- {BULLET}")            # the digest
    p = Pipeline(tmp_path, monkeypatch, smtp)
    real_send = main.send_report

    def send_report(report, **kw):
        # Kept on the way through to the real send_report and the `smtp` recorder.
        p.reports.append(report)
        p.sent_with.append(kw)
        return real_send(report, **kw)
    monkeypatch.setattr(main, "send_report", send_report)

    # Every HTTP request goes to the test: LessWrong's GraphQL, Substack's post
    # API and ntfy.
    lesswrong._graphql_markdown.cache_clear()
    real_client = httpx.AsyncClient

    def handle(request):
        p.requests.append(request)
        return p.answer(request)

    def request(method):
        """httpx's module-level `method` (httpx.get, httpx.post), answered by the test."""
        def send(url, **kw):
            with httpx.Client(transport=httpx.MockTransport(handle)) as client:
                return client.request(method, url, **kw)
        return send
    monkeypatch.setattr(httpx, "AsyncClient", lambda *a, **kw: real_client(
        *a, transport=httpx.MockTransport(handle), **kw))
    monkeypatch.setattr(httpx, "post", request("POST"))
    monkeypatch.setattr(httpx, "get", request("GET"))
    real_parse = feedparser.parse

    def parse(url, *a, **kw):
        if url == BROKEN:
            raise TimeoutError("timed out")
        return real_parse(url, *a, **kw)
    monkeypatch.setattr(feedparser, "parse", parse)
    monkeypatch.setattr("src.extractor.trafilatura.fetch_url", lambda url: ARTICLE)
    yield p
    lesswrong._graphql_markdown.cache_clear()
