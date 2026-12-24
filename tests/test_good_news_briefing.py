"""The weekly good-news briefing beside the daily one: when it comes out, what it is shown,
where it appears, and what a failure of it costs.

These run async_main end to end on the scratch repository of the `pipeline`
fixture (tests/conftest.py); the models and the mail server are faked there.
"""

from datetime import datetime, timedelta
from typing import get_args

import pytest
from openai import InternalServerError

from src.briefing_kinds import DAILY_NEWS, GOOD_NEWS
from src.config import Weekday
from src.monitor import FeedEntry
from src.news import PREVIOUS_BRIEFINGS_HEADER
from tests.conftest import Model, item, needs_ffmpeg, provider_error

# The real narrator joins its chunks with ffmpeg, and the feed reads each MP3 with ffprobe.
pytestmark = needs_ffmpeg

TODAY = datetime.now()
DATE = f"{TODAY:%Y-%m-%d}"
WEEKDAYS = get_args(Weekday)
NEWS, GOOD = DAILY_NEWS.entry_id(DATE), GOOD_NEWS.entry_id(DATE)
NEWS_SCRIPT = "Here is your daily news briefing.\n\nParliament passed a land tax. It starts in May."
GOOD_SCRIPT = "Here is the good news for the week.\n\nRhinos are back in Uganda. There are fifty."


def is_good_news(messages) -> bool:
    return "weekly programme of good news" in " ".join(messages[0]["content"].split())


@pytest.fixture
def sunday(pipeline, routes):
    """A day on which both briefings come out."""
    pipeline.news(item("Land tax passes", "https://bbc.example/land"))
    pipeline.good_news(item("Rhinos return", "https://mongabay.example/rhinos", hours_ago=100),
                       weekday=WEEKDAYS[TODAY.weekday()])
    pipeline.writer = Model(lambda m: GOOD_SCRIPT if is_good_news(m) else NEWS_SCRIPT)
    routes["anthropic"] = pipeline.writer
    return pipeline


def _scripts(pipeline) -> dict[str, str]:
    """What the database holds of the run's episodes: script by entry id."""
    return {row["id"]: row["content"] for row in pipeline.monitor.get_processed_entries()}


def _edition(monitor, kind, days_ago: int, text: str) -> None:
    """An earlier edition of a briefing, stored as a run stores it."""
    when = TODAY - timedelta(days=days_ago)
    monitor.mark_processed(
        FeedEntry(id=kind.entry_id(f"{when:%Y-%m-%d}"), title="Earlier", link="", content=text,
                  published=when, author="Feedcast Bot", feed_name=kind.name), None, content=text)


def test_on_its_day_it_is_an_episode_and_an_email_section_of_its_own(sunday, routes):
    email = sunday.run()

    assert _scripts(sunday) == {NEWS: NEWS_SCRIPT, GOOD: GOOD_SCRIPT}
    # The daily news first, each under its own heading.
    headings = ["Daily news briefing:", "Weekly good news briefing:"]
    assert [line for line in email.splitlines() if line in headings] == headings
    good_section = email.split("Weekly good news briefing:")[1]
    assert f"* Weekly Good News Briefing - {DATE}" in good_section
    # The narrator is given each script with its own closing line.
    spoken = [m[-1]["content"] for m in (c["messages"] for c in routes["openrouter"].calls)]
    assert any("fifty" in s and "End of weekly good news briefing." in s for s in spoken)
    assert any("May" in s and "End of daily news briefing." in s for s in spoken)
    # Show notes and a transcript, as the daily briefing has.
    feed = (sunday.root / "output" / "feed.xml").read_text()
    assert "- Rhinos are back in Uganda" in feed
    assert (sunday.root / "output" / "transcripts" / f"{GOOD}.txt").read_text() == GOOD_SCRIPT


def test_it_reads_the_whole_week_where_the_daily_news_reads_a_day(sunday):
    """Its one article is a hundred hours old, which the daily briefing would leave out."""
    sunday.run()
    written = {is_good_news(c["messages"]): c["messages"][-1]["content"]
               for c in sunday.writer.calls}
    assert "Rhinos return" in written[True] and "Land tax passes" in written[False]


def test_on_another_day_only_the_daily_news_is_written(sunday):
    sunday.briefings["good_news_briefing"]["weekday"] = WEEKDAYS[(TODAY.weekday() + 1) % 7]
    email = sunday.run()
    assert list(_scripts(sunday)) == [NEWS] and "good news" not in email.lower()


def test_each_briefing_is_shown_its_own_earlier_editions_and_no_others(sunday):
    _edition(sunday.monitor, DAILY_NEWS, 1, "Yesterday's news.")
    _edition(sunday.monitor, DAILY_NEWS, 6, "News of last week.")          # past its 5 days
    _edition(sunday.monitor, GOOD_NEWS, 7, "Good news of last week.")
    _edition(sunday.monitor, GOOD_NEWS, 28, "Good news of a month ago.")
    sunday.run()
    shown = {is_good_news(c["messages"]): c["messages"][-1]["content"]
             for c in sunday.writer.calls}
    earlier = {good: text.split(PREVIOUS_BRIEFINGS_HEADER)[1].split("\n---\n")[0].split("\n")[1:]
               for good, text in shown.items()}
    day = lambda n: f"### {TODAY - timedelta(days=n):%Y-%m-%d}"
    assert earlier == {
        False: [day(1), "Yesterday's news."],
        True: [day(7), "Good news of last week.", day(28), "Good news of a month ago."]}


def _provider_down(routes, for_messages) -> None:
    """Every LLM account answers HTTP 500 to the requests `for_messages` picks."""
    def failing(answer):
        def reply(messages):
            if for_messages(messages):
                raise provider_error(InternalServerError, 500, "provider down")
            return answer(messages)
        return reply
    for name, account in list(routes.items()):
        routes[name] = Model(failing(account.answer))


def test_a_failure_of_it_costs_the_day_nothing_else(sunday, routes):
    """The daily email and its episodes go out, and the email says what is missing."""
    working = dict(routes)
    _provider_down(routes, is_good_news)
    email = sunday.run()

    assert list(_scripts(sunday)) == [NEWS]
    failed = email.split("\nFailed:\n")[1].splitlines()[0]
    assert failed.startswith(f"  - Weekly Good News Briefing - {DATE}: write: ")
    assert "provider down" in failed

    # A forced run the same day writes the missing one, and only that.
    routes.update(working)
    sunday.run()
    assert set(_scripts(sunday)) == {NEWS, GOOD}
    assert [is_good_news(c["messages"]) for c in sunday.writer.calls] == [True]


def test_a_day_without_its_daily_news_still_fails_the_run(sunday, routes):
    """The failed job is what the watchdog recovers from."""
    _provider_down(routes, lambda messages: not is_good_news(messages))
    with pytest.raises(Exception, match="provider down"):
        sunday.run()
    assert _scripts(sunday) == {} and sunday.reports == []


def test_when_both_fail_the_log_has_both(sunday, routes, capsys):
    _provider_down(routes, lambda messages: True)
    with pytest.raises(Exception, match="provider down"):
        sunday.run()
    log = capsys.readouterr().out
    for kind in (DAILY_NEWS, GOOD_NEWS):
        assert f"Error processing {kind.title(DATE)} at write: " in log


def test_a_preview_shows_every_briefing_whatever_the_day(sunday):
    sunday.briefings["good_news_briefing"]["weekday"] = WEEKDAYS[(TODAY.weekday() + 1) % 7]
    sunday.run(PREVIEW_BRIEFING="true")
    (report,) = sunday.reports
    assert [(e.briefing, e.title, e.briefing_text) for e in report.episodes] == [
        (DAILY_NEWS, f"Preview: Daily News Briefing - {DATE}", ""),
        (DAILY_NEWS, "Full script", NEWS_SCRIPT),
        (GOOD_NEWS, f"Preview: Weekly Good News Briefing - {DATE}", ""),
        (GOOD_NEWS, "Full script", GOOD_SCRIPT)]
    assert _scripts(sunday) == {}
