"""The briefings Feedcast writes itself from many news sources, and their entry ids.

A stored episode is known by its entry id alone, so the id says which briefing
it is: every part of the pipeline that treats a briefing unlike a post someone
else wrote asks here.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class BriefingKind:
    """One briefing, of which each edition is an episode."""

    # Its feed name, and its editions' titles before the date.
    name: str
    # What its editions' entry ids begin with, before the date.
    id_prefix: str

    def entry_id(self, date: str) -> str:
        """The entry id of the edition for `date` (YYYY-MM-DD)."""
        return f"{self.id_prefix}{date}"

    def title(self, date: str) -> str:
        """The title of the edition for `date` (YYYY-MM-DD)."""
        return f"{self.name} - {date}"


DAILY_NEWS = BriefingKind("Daily News Briefing", "news-briefing-")
GOOD_NEWS = BriefingKind("Weekly Good News Briefing", "good-news-briefing-")

# In the order the email shows them.
BRIEFING_KINDS = (DAILY_NEWS, GOOD_NEWS)


def briefing_kind(entry_id: str) -> BriefingKind | None:
    """Which briefing the entry is an edition of; None for any other episode."""
    return next((k for k in BRIEFING_KINDS if entry_id.startswith(k.id_prefix)), None)


def is_briefing(entry_id: str) -> bool:
    """Whether the entry is an edition of any briefing."""
    return briefing_kind(entry_id) is not None
