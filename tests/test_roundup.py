"""A feed's news roundup is summarised without what recent episodes covered (src/roundup.py).

Transformer's Weekly Briefing ran 30 to 40 minutes read in full, and a quarter
to a third of it was news Feedcast's other episodes had already given that
week (docs/transformer-weekly-overlap-2026-12-19.md). The feed's `roundup`
setting picks the Weekly out by its description, and the writer is told what
the last week's episodes covered, through their digests, so it can leave that
out. The feed's other posts keep its mode.
"""

import sqlite3
from datetime import datetime, timedelta

import pytest
from pydantic import ValidationError

from src.config import FeedConfig, Roundup, load_config
from src.monitor import FeedEntry, FeedMonitor
from src.roundup import COVERED_HEADER, roundup_prompt
from tests.conftest import Model, item, needs_ffmpeg, rss

WEEKLY = "https://www.transformernews.ai/p/anthropic-bad-guy"
ESSAY = "https://www.transformernews.ai/p/best-case-unpopular"
# Substack escapes its subtitles twice, so feedparser hands back the entity.
WEEKLY_SUBTITLE = "Transformer Weekly: Lutnick grilled, and Anthropic&amp;#8217;s risk report"
ESSAY_SUBTITLE = "Americans don&amp;#8217;t want AI utopia"
ROUNDUP = {"description_pattern": "^Transformer Weekly:", "covered_days": 7,
           "instructions": "Open with the lead essay, then only the news not yet heard."}
SUMMARY = "Shakeel Hashim argues that Anthropic has lost its way."


def heard(monitor: FeedMonitor, title: str, bullets: list, days_ago: float) -> None:
    """An episode Feedcast narrated `days_ago` days ago, with the digest `bullets`."""
    monitor.mark_processed(FeedEntry(
        id=title, title=title, link=f"https://example.com/{len(title)}", content="text",
        published=datetime.now(), author="Someone", feed_name="Daily News Briefing",
        bullets=bullets))
    with sqlite3.connect(monitor.db_path) as conn:
        conn.execute("UPDATE processed_posts SET processed_at=? WHERE id=?",
                     ((datetime.now() - timedelta(days=days_ago)).isoformat(), title))


@pytest.fixture
def writer(routes):
    """The writer, a paid model: answers every post with SUMMARY and records what it was given."""
    routes["anthropic"] = Model(lambda messages: SUMMARY)
    return routes["anthropic"]


@needs_ffmpeg
class TestTheFeedsRoundup:

    def test_is_summarised_without_what_the_last_week_covered(self, pipeline, writer, capsys):
        heard(pipeline.monitor, "Daily News Briefing - 2026-12-18", [
            {"text": "Lutnick testified on chip smuggling.",
             "sub": [{"text": "He promised chip tracking rules."}]},
            {"text": "The G20 discussed AI.", "sub": ["Trump sent mixed messages."]},
        ], days_ago=2)
        heard(pipeline.monitor, "Daily News Briefing - 2026-12-10", [
            {"text": "The cryptography scare began.", "sub": []},
        ], days_ago=9)
        heard(pipeline.monitor, "An episode with no digest", [], days_ago=1)
        pipeline.feed("Transformer", item("Anthropic looks like the bad guy", WEEKLY,
                                          body="Anthropic is not a typical company.",
                                          description=WEEKLY_SUBTITLE),
                      roundup=ROUNDUP)
        pipeline.run()

        (call,) = writer.calls
        system, post = call["messages"][0]["content"], call["messages"][-1]["content"]
        assert system == "\n\n".join([
            load_config().default_prompt.strip(), ROUNDUP["instructions"],
            COVERED_HEADER.format(days=7),
            "### Daily News Briefing: Daily News Briefing - 2026-12-18 (heard "
            f"{datetime.now() - timedelta(days=2):%Y-%m-%d})\n"
            "- Lutnick testified on chip smuggling.\n"
            "    - He promised chip tracking rules.\n"
            "- The G20 discussed AI.\n"
            "    - Trump sent mixed messages."])
        # The checker reads the script against the post alone, not the digests.
        assert post.startswith("Title: Anthropic looks like the bad guy")
        assert "Anthropic is not a typical company." in post and "Lutnick" not in post
        assert ("    Anthropic looks like the bad guy: a roundup, so summarised without what "
                "the 1 episode of the last 7 days covered") in capsys.readouterr().out.splitlines()
        assert pipeline.monitor.get_entry(WEEKLY)["writer"]

    def test_the_feeds_other_posts_keep_its_mode(self, pipeline, writer, capsys):
        pipeline.feed("Transformer", item("AI's best case is unpopular", ESSAY,
                                          description=ESSAY_SUBTITLE),
                      roundup=ROUNDUP)
        pipeline.run()

        assert writer.calls == []                       # read out in full
        assert "a roundup" not in capsys.readouterr().out
        assert pipeline.monitor.get_entry(ESSAY)["audio_file"]

    def test_is_read_in_full_when_a_reprocess_asks_for_that(self, pipeline, writer, capsys):
        pipeline.feed("Transformer", item("Anthropic looks like the bad guy", WEEKLY,
                                          description=WEEKLY_SUBTITLE),
                      roundup=ROUNDUP)
        pipeline.run(REPROCESS_ENTRY=WEEKLY, FORCE_VERBATIM="true")

        assert writer.calls == []
        out = capsys.readouterr().out
        assert "    Overriding mode to verbatim (force_verbatim)" in out.splitlines()
        assert "a roundup" not in out


def test_with_nothing_heard_the_prompt_says_so():
    prompt = roundup_prompt("Summarise.", Roundup(**ROUNDUP), [])
    assert prompt == "\n\n".join(["Summarise.", ROUNDUP["instructions"],
                                  COVERED_HEADER.format(days=7), "No episodes."])


def test_a_description_pattern_that_is_not_a_regular_expression_fails_loading():
    with pytest.raises(ValidationError, match="description_pattern"):
        FeedConfig(name="T", title_prefix="T", url="https://t.example/feed", mode="verbatim",
                   roundup={**ROUNDUP, "description_pattern": "(Weekly"})


def test_transformers_roundup_is_its_weekly_alone(tmp_path):
    """config.yaml's Transformer setting, on descriptions as Substack's feed gives them."""
    (transformer,) = [f for f in load_config().feeds if f.name == "Transformer"]
    xml = rss("Transformer", item("Weekly", WEEKLY, description=WEEKLY_SUBTITLE),
              item("Essay", ESSAY, hours_ago=2, description=ESSAY_SUBTITLE))
    essay, weekly = FeedMonitor(tmp_path / "posts.db").fetch_feed(
        xml, transformer.name, max_age_hours=None)

    assert weekly.description == "Transformer Weekly: Lutnick grilled, and Anthropic’s risk report"
    assert transformer.roundup.matches(weekly.description)
    assert not transformer.roundup.matches(essay.description)
    assert transformer.mode == "verbatim"
