"""The schema of config.yaml, and loading it.

config.yaml holds the pipeline settings that vary by deployment, and each is
defined only there. A field here has a default only where leaving the setting
out means "none" or "off". Unknown keys are refused, so a misspelt setting
fails loading instead of quietly being ignored.
"""

import re
from datetime import date, time
from pathlib import Path
from typing import Literal, get_args

import yaml
from pydantic import BaseModel, ConfigDict, PositiveFloat, PositiveInt, field_validator

from .briefing_kinds import DAILY_NEWS, GOOD_NEWS, BriefingKind

# The repository root. config.yaml lives here, and its paths are relative to it.
ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config.yaml"


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class VerbatimSection(_Strict):
    start_pattern: str
    unheaded_divider: str | None = None
    end_pattern: str
    introduction: str


class Roundup(_Strict):
    """A feed's news roundups: summarised without what Feedcast already narrated (src/roundup.py)."""

    # A regular expression searched for in the feed's description of a post
    # (FeedEntry.description; a Substack post's subtitle). A post it matches
    # is a roundup, whatever the feed's mode.
    description_pattern: str
    # How many days back the episodes the writer is told to leave out go.
    covered_days: PositiveInt
    # Added to the feed's prompt for a roundup: what to keep and how long to be.
    instructions: str

    @field_validator("description_pattern")
    @classmethod
    def _compiles(cls, pattern: str) -> str:
        try:
            re.compile(pattern)
        except re.error as e:  # not a ValueError, so pydantic would not report it
            raise ValueError(f"not a regular expression: {e}") from e
        return pattern

    def matches(self, description: str) -> bool:
        """Whether a post with this description is a roundup."""
        return re.search(self.description_pattern, description) is not None


class FeedConfig(_Strict):
    """Configuration for a single feed."""

    name: str
    # The short source name the feed puts before each episode's title.
    title_prefix: str
    url: str
    mode: Literal["summarize", "verbatim", "auto"]
    prompt: str | None = None
    skip_patterns: list[str] | None = None
    strip_patterns: list[str] | None = None
    strip_captions: bool = False
    verbatim_section: VerbatimSection | None = None
    roundup: Roundup | None = None


class PodcastMetaConfig(_Strict):
    """Podcast metadata configuration."""

    title: str
    description: str
    author: str
    email: str
    language: str
    base_url: str
    # The iTunes category the channel is listed under.
    category: str
    image_url: str | None = None
    # WebSub hub (the W3C standard, formerly PubSubHubbub). Declared in the
    # channel so apps can subscribe; CI pings it after each deploy. Pocket Casts
    # polls a small private feed on its own schedule (hours, on a bad day) but
    # acts on a hub notification within a minute or two. None or "" omits it.
    hub_url: str | None = None


class NewsSource(_Strict):
    """A single news RSS source of a briefing."""

    name: str
    url: str
    category: str


class MathsFilterConfig(_Strict):
    """Skip audio for posts that are too mathematical to follow by ear."""

    enabled: bool
    threshold_per_1k: float


Weekday = Literal["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]


class BriefingConfig(_Strict):
    """One of the briefings written from many news sources (src/briefing_kinds.py)."""

    enabled: bool
    # The day of the week it comes out, by the clock of the machine the run is
    # on (UTC on GitHub); None = every day.
    weekday: Weekday | None = None
    lookback_hours: int
    # How far back the writer is shown the briefing's own editions, so as not to
    # repeat them. Those older than Config.retention_days are gone.
    recall_days: PositiveInt
    prompt: str
    # What to cover and what to leave out, read by the story selection and the writer.
    coverage: str
    sources: list[NewsSource]
    # Stories fetched in full for the writer; 0 = blurbs only.
    full_text_stories: int
    max_article_chars: int

    def due(self, day: date) -> bool:
        """Whether an edition comes out on `day`, if the briefing is switched on."""
        return self.weekday in (None, get_args(Weekday)[day.weekday()])


class PredictionMarketsConfig(_Strict):
    """Prediction-market odds on the daily briefing's stories, and big unexplained moves.

    See src/markets.py. The rest of the rules (volume floors, exclusions,
    topics) live in MarketRules, with defaults from a 30-day backtest.
    """

    enabled: bool = False
    polymarket_tags: list[str]
    # Kalshi has no search; these are the AI series scanned for moves and
    # matched against stories. Its own tag listing caps out before the AGI
    # and OpenAI IPO series, so they are named here.
    kalshi_series: list[str] = []
    move: float
    major_move: float
    max_moves: int


class TTSConfig(_Strict):
    """The narrating voice."""

    # The recording the voice is cloned from, relative to the repository root.
    voice_sample: str

    @property
    def voice_path(self) -> Path:
        """Where voice_sample is on disk."""
        return ROOT / self.voice_sample


class WatchdogConfig(_Strict):
    """When scripts/watchdog.py, run by the desktop crontab, launches an agent.

    The times are clock times in `timezone`, the crontab's.
    """

    timezone: str
    # No run of the daily workflow by now: the 05:30 dispatch did not happen.
    no_run_after: time
    # The email or a briefing's audio still not out by now is a failure, not
    # a slow run.
    late_after: time
    # A run still going by now (a narration that hangs) is a failure.
    stop_watching_at: time
    # When Titus starts listening: the launched agent's deadline.
    ready_by: time
    # Seconds between looks at the run and the live feed.
    poll_seconds: PositiveInt
    # Seconds before audio that did not answer is asked again; only the
    # second answer counts.
    audio_recheck_seconds: PositiveInt


class Config(_Strict):
    """Full application configuration."""

    podcast: PodcastMetaConfig
    default_prompt: str
    # How recent a post must be to be narrated; None disables the cutoff.
    max_age_hours: PositiveFloat | None
    # Days an episode stays in the feed, and a failure in the retry queue.
    retention_days: PositiveInt
    # An `auto` feed's post is read out in full up to this many characters.
    auto_verbatim_limit: PositiveInt
    feeds: list[FeedConfig]
    news_briefing: BriefingConfig | None = None
    good_news_briefing: BriefingConfig | None = None
    maths_filter: MathsFilterConfig
    # Second-model check of every written script against its source.
    fidelity_check: bool
    prediction_markets: PredictionMarketsConfig
    tts: TTSConfig
    # Word -> spelling the voice says right, applied to the spoken text only.
    pronunciations: dict[str, str] = {}
    watchdog: WatchdogConfig

    @property
    def briefings(self) -> dict[BriefingKind, BriefingConfig]:
        """The briefings that are switched on."""
        configured = {DAILY_NEWS: self.news_briefing, GOOD_NEWS: self.good_news_briefing}
        return {kind: b for kind, b in configured.items() if b is not None and b.enabled}

    def briefings_due(self, day: date) -> dict[BriefingKind, BriefingConfig]:
        """The briefings with an edition on `day`."""
        return {kind: b for kind, b in self.briefings.items() if b.due(day)}


def load_config(config_path: Path = CONFIG_PATH) -> Config:
    """Load configuration from YAML file."""
    with open(config_path) as f:
        data = yaml.safe_load(f)
    return Config(**data)
