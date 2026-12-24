"""Two-call briefing: choose stories from blurbs, write from their full text."""

import asyncio
import multiprocessing
import sys
from datetime import datetime, timezone
from types import SimpleNamespace

import pytest

from src.briefing_kinds import DAILY_NEWS
from src import news, notices
from src.config import load_config
from src.extractor import ExtractionError
from src.llm import EmptyCompletion
from src.markets import MarketContext, MarketRules, MarketScout
from src.news import NewsAggregator
from tests.conftest import FakeApi, feed_xml, rfc822, rss


class FakeClient:
    def __init__(self, replies):
        self.replies = list(replies); self.calls = []
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._create))

    async def _create(self, **kw):
        self.calls.append(kw)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=self.replies.pop(0)))])


def _articles(n):
    return [{"title": f"Story {i}", "source": "BBC World", "category": "world",
             "summary": f"Blurb {i}", "published": datetime.now(timezone.utc),
             "url": f"https://example.com/{i}"} for i in range(n)]


def _agg(client, **kw):
    settings = dict(coverage="Cover AI.", lookback_hours=24, full_text_stories=12, max_article_chars=6000,
                    author="Feedcast Bot", verify=False) | kw
    agg = NewsAggregator(kind=DAILY_NEWS, sources=[], prompt="Write the briefing.", **settings)
    agg.client = client
    return agg


def test_selection_keeps_only_known_urls_in_order_and_caps_n():
    client = FakeClient(['Here you go: ["https://example.com/3", "https://evil.example/x", '
                         '"https://example.com/1", "https://example.com/3", "https://example.com/0"]'])
    agg = _agg(client, full_text_stories=2)
    chosen = asyncio.run(agg.select_stories(_articles(5)))
    assert [a["url"] for a in chosen] == ["https://example.com/3", "https://example.com/1"]
    system = client.calls[0]["messages"][0]["content"]
    assert "Pick 2 stories" in system and "Cover AI." in system


def test_the_selection_reads_the_previous_briefings_before_the_articles():
    """Without them it cannot know that a story ran yesterday, and picks it again."""
    client = FakeClient(['["https://example.com/3"]'])
    agg = _agg(client, full_text_stories=2,
               recent_briefings=[{"date": "2026-12-23", "briefing_text": "Told yesterday."}])
    asyncio.run(agg.select_stories(_articles(5)))
    asked = client.calls[0]["messages"][1]["content"]
    assert asked.startswith(f"{news.PREVIOUS_BRIEFINGS_HEADER}\n### 2026-12-23\nTold yesterday.\n")
    assert asked.index("Told yesterday.") < asked.index(news.ARTICLES_HEADING) < asked.index("Story 0")


def test_an_article_in_two_feeds_is_listed_once(capsys):
    now = datetime.now(timezone.utc)
    agg = _agg(None)
    agg.sources = [
        {"name": "BBC World", "category": "world", "url": feed_xml(("Shared", now), ("World", now))},
        {"name": "BBC Africa", "category": "world", "url": feed_xml(("Shared", now), ("Africa", now))}]
    articles = asyncio.run(agg.fetch_all_sources())
    assert [(a["source"], a["title"]) for a in articles] == [
        ("BBC World", "Shared"), ("BBC World", "World"), ("BBC Africa", "Africa")]
    assert "Left out 1 articles another source had already listed" in capsys.readouterr().out


@pytest.mark.parametrize("reply, urls, problem", [
    ('```json\n["https://example.com/1"]\n```', ["https://example.com/1"], ""),
    ('These two: ["https://example.com/2", "https://example.com/0"]. Done.',
     ["https://example.com/2", "https://example.com/0"], ""),
    ("I cannot decide.", [], "no JSON array in the reply"),
    ('["https://example.com/3",]', [],
     "the array is not valid JSON (Expecting value: line 1 column 26 (char 25))"),
])
def test_selection_reads_the_array_out_of_a_reply(reply, urls, problem):
    by_url = {a["url"]: a for a in _articles(5)}
    chosen, why = news._selection(reply, by_url)
    assert [a["url"] for a in chosen] == urls and why == problem


def test_the_briefing_writer_reads_the_date_history_instructions_then_articles(routes):
    routes["anthropic"] = FakeApi(["Briefing."])   # the writer, a paid model
    agg = _agg(None, recent_briefings=[{"date": "2026-10-29", "briefing_text": "Yesterday."}])
    asyncio.run(agg.synthesize_briefing("ARTICLES", "EXTRA INSTRUCTIONS"))
    (call,) = routes["anthropic"].calls
    assert call["messages"] == [
        {"role": "system", "content": "Write the briefing.\n\nCover AI."},
        {"role": "user", "content":
            f"Today is {datetime.now():%A, %d %B %Y}. Use this date when you open the briefing, "
            f"not a date taken from any article.\n\n{news.PREVIOUS_BRIEFINGS_HEADER}\n"
            "### 2026-10-29\nYesterday.\n---\n\nEXTRA INSTRUCTIONS\n\n"
            "## Today's articles:\nARTICLES"}]


def test_few_articles_skip_the_selection_call():
    client = FakeClient([])
    agg = _agg(client, full_text_stories=12)
    assert len(asyncio.run(agg.select_stories(_articles(4)))) == 4 and client.calls == []
    assert asyncio.run(_agg(client, full_text_stories=0).select_stories(_articles(4))) == []


@pytest.mark.parametrize("unusable", [
    "I cannot decide.",                                   # no JSON array
    '["https://example.com/3",]',                         # not JSON
    '["https://elsewhere.example/a"]',                    # no URL from the list
])
def test_an_unusable_selection_goes_to_the_next_writer(routes, unusable):
    """It used to become [] in silence, and the briefing was written from blurbs."""
    routes["anthropic"] = FakeApi([unusable])
    routes["openrouter"] = FakeApi(['["https://example.com/3", "https://example.com/1"]'])
    agg = _agg(None, full_text_stories=2)
    chosen = asyncio.run(agg.select_stories(_articles(5)))
    assert [a["url"] for a in chosen] == ["https://example.com/3", "https://example.com/1"]
    (note,) = notices.report()
    assert note.startswith("story selection: served by anthropic/claude-opus-5.5 via openrouter")


def test_when_no_writer_gives_a_usable_selection_the_briefing_fails():
    """Not written from blurbs: the briefing is retried by the next run."""
    agg = _agg(FakeClient(["I cannot decide."]), full_text_stories=2)
    now = datetime.now(timezone.utc)
    agg.sources = [{"name": "BBC World", "category": "world",
                    "url": feed_xml(*[(f"Story {i}", now) for i in range(5)])}]
    with pytest.raises(EmptyCompletion, match="story selection: no JSON array"):
        asyncio.run(agg.generate_briefing())


def test_a_news_source_whose_fetch_raises_is_a_dead_source(monkeypatch):
    """It was printed, but not listed with the sources that returned nothing."""
    import feedparser
    real = feedparser.parse

    def parse(url, *a, **kw):   # feedparser raises on a socket timeout
        if url == "https://bbc.example/rss":
            raise TimeoutError("timed out")
        return real(url, *a, **kw)
    monkeypatch.setattr(feedparser, "parse", parse)
    agg = NewsAggregator(kind=DAILY_NEWS, sources=[{"name": "BBC World", "url": "https://bbc.example/rss",
                                   "category": "world"}],
                         prompt="Write.", coverage="Cover AI.", lookback_hours=24, full_text_stories=0,
                         max_article_chars=6000, author="Feedcast Bot", verify=False)
    assert asyncio.run(agg.fetch_all_sources()) == []
    assert agg.dead_sources == ["BBC World (TimeoutError: timed out)"]


def test_full_text_fetch_caps_length_and_keeps_blurb_on_failure(monkeypatch):
    def fake_extract(url):
        if url.endswith("/1"):
            raise ExtractionError("paywall")
        return {"text": "Full article text. " * 100}
    monkeypatch.setattr(news, "extract_article", fake_extract)
    agg = _agg(FakeClient([]), max_article_chars=50)
    arts = _articles(2)
    got = asyncio.run(agg.fetch_full_text(arts))
    assert got == 1
    assert len(arts[0]["text"]) == 50 and "text" not in arts[1]


def test_a_refused_page_is_replaced_by_the_article_in_its_feed(monkeypatch):
    """MIT Technology Review answers our fetcher 403 and carries whole articles in its feed."""
    def refuse(url):
        raise ExtractionError("403")
    monkeypatch.setattr(news, "extract_article", refuse)
    whole = "<p>" + "A sentence of the article. " * 40 + "</p>"
    item = ("<item><title>{0}</title><link>https://example.com/{0}</link><pubDate>"
            + rfc822(datetime.now(timezone.utc)) + "</pubDate><description>A blurb.</description>{1}</item>")
    agg = _agg(FakeClient([]), max_article_chars=900)
    agg.sources = [{"name": "MIT", "category": "technology", "url": rss(
        "MIT", item.format("whole", f"<content:encoded><![CDATA[{whole}]]></content:encoded>"),
        item.format("blurb", ""))}]
    articles = asyncio.run(agg.fetch_all_sources())
    # The selection still reads blurbs: whole articles from every feed would swamp it.
    assert [a["summary"] for a in articles] == ["A blurb.", "A blurb."]
    assert asyncio.run(agg.fetch_full_text(articles)) == 1
    assert articles[0]["text"].startswith("A sentence of the article.") and len(articles[0]["text"]) == 900
    assert "text" not in articles[1]


def _page_of_unique_names(url: str) -> str:
    """A long article in which every tag and attribute name is new to the parser."""
    story = url.rsplit("/", 1)[1]
    paragraphs = "".join(
        f'<p data-{story}x{i}="v" a{story}y{i}="w">Sentence {i} of story {story} says something '
        f"about the world. <t{story}z{i}>word</t{story}z{i}></p>" for i in range(1000))
    return f"<html><head><title>Story {story}</title></head><body><article>{paragraphs}</article></body></html>"


def _read_many_stories_at_once() -> None:
    from src import extractor
    # The download is the only network call; the extraction is trafilatura's own.
    extractor.trafilatura.fetch_url = _page_of_unique_names
    sys.setswitchinterval(1e-4)  # switch threads often, to meet the race in seconds
    arts = _articles(80)
    assert asyncio.run(_agg(FakeClient([])).fetch_full_text(arts)) == len(arts)


def test_stories_read_at_the_same_time_do_not_corrupt_memory():
    """trafilatura before 2.4.0 shared one lxml parser between threads, the
    probable cause of docs/crash-incident-2026-12-17.md. The unique names make
    the parser's name table grow while other threads read it. The stories are
    read in a child process because a crash would kill pytest.
    """
    child = multiprocessing.get_context("spawn").Process(
        target=_read_many_stories_at_once, daemon=True)
    child.start()
    child.join(timeout=120)
    assert child.exitcode == 0


def test_writer_input_has_full_text_for_chosen_and_headlines_for_the_rest():
    agg = _agg(FakeClient([]))
    arts = _articles(3)
    arts[0]["text"] = "THE FULL TEXT OF STORY 0"
    formatted = agg._format_briefing_input(arts, [arts[0]])
    assert "## Selected stories" in formatted and "THE FULL TEXT OF STORY 0" in formatted
    assert "Blurb 0" not in formatted
    assert "## Other headlines" in formatted and "Story 1" in formatted and "Blurb 1" not in formatted
    # No selection: exactly the old blurb listing.
    assert agg._format_briefing_input(arts, []) == agg._format_articles_for_prompt(arts)


def test_a_headline_without_its_article_is_not_to_be_told():
    """A bare headline misleads: "Death toll from Nepal flood disaster rises to
    4,568" was about missing people declared dead four months after the flood."""
    arts = _articles(3)
    assert "## Other headlines" in _agg(None)._format_briefing_input(arts, [arts[0]]).splitlines()
    prompt = " ".join(load_config().news_briefing.prompt.split())
    assert "Of the articles, tell only the selected stories." in prompt
    assert "so give none of them a sentence" in prompt


def test_generate_briefing_wires_select_fetch_write(monkeypatch):
    arts = _articles(3)
    client = FakeClient(['["https://example.com/2"]', "Here is your daily news briefing."])
    agg = _agg(client, full_text_stories=1, author="The Podcast")

    async def fake_fetch_all():
        return arts
    monkeypatch.setattr(agg, "fetch_all_sources", fake_fetch_all)
    monkeypatch.setattr(news, "extract_article", lambda url: {"text": "FULL 2"})

    entry = asyncio.run(agg.generate_briefing())
    assert entry.content == "Here is your daily news briefing."
    assert entry.author == "The Podcast" and entry.authors == ["The Podcast"]
    writer_input = client.calls[1]["messages"][1]["content"]
    assert "FULL 2" in writer_input and "Story 0" in writer_input and "Blurb 0" not in writer_input
    assert "FULL 2" in entry.bundle and entry.fidelity is None
    # Links for the email come only from the stories the writer was given in
    # full, not every headline it saw.
    assert [x["url"] for x in entry.sources] == ["https://example.com/2"]


def _scout(monkeypatch) -> tuple[MarketScout, list]:
    """The real MarketScout, and a list of the stories each build was given.

    Its _build is patched out because it calls Polymarket, Kalshi and the
    checker model over the network.
    """
    given = []

    async def record(self, selected):
        given.append(selected)
        return MarketContext()
    monkeypatch.setattr(MarketScout, "_build", record)
    rules = MarketRules(move=0.15, major_move=0.20, max_moves=3)
    return MarketScout(rules=rules, polymarket_tags=["ai"]), given


def test_market_odds_are_looked_up_for_the_stories_read_in_full(monkeypatch):
    arts = _articles(5)
    scout, given = _scout(monkeypatch)
    agg = _agg(FakeClient(['["https://example.com/3", "https://example.com/1"]', "Briefing."]),
               full_text_stories=2, markets=scout)
    monkeypatch.setattr(agg, "fetch_all_sources", lambda: asyncio.sleep(0, arts))
    monkeypatch.setattr(news, "extract_article", lambda url: {"text": "FULL"})
    asyncio.run(agg.generate_briefing())
    assert [[a["url"] for a in stories] for stories in given] == \
        [["https://example.com/3", "https://example.com/1"]]


def test_with_no_stories_read_in_full_the_scout_gets_none(monkeypatch):
    """It used to get the first 12 articles in fetch order: a silent `or 12`."""
    scout, given = _scout(monkeypatch)
    agg = _agg(FakeClient(["Briefing."]), full_text_stories=0, markets=scout)
    monkeypatch.setattr(agg, "fetch_all_sources", lambda: asyncio.sleep(0, _articles(20)))
    asyncio.run(agg.generate_briefing())
    assert given == [[]]
