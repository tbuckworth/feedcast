"""News roundups: summarised without what Feedcast has already narrated.

Some feeds publish a weekly roundup beside their other posts, and much of its
news has already reached the listener through Feedcast's other episodes that
week. A feed's `roundup` setting (config.Roundup) picks those posts out by
their description and has them summarised whatever the feed's mode. The writer
gets the feed's prompt and the roundup's instructions, then the digest of
every episode of the last few days, and is told to leave out what those
covered. A digest stands for its episode because it is written from the
episode's script to say what the audio said (src/digest.py). Each digest is
given as one paragraph of plain sentences: as a bulleted list, a week of them
made the writer answer in headings and bullet points, which a listener hears
as fragments.

The digests go in the system prompt, not beside the post. The fidelity check
(src/verify.py) reads the script against the user message alone, so it flags
as unsupported any fact the writer took from another episode instead of from
the roundup.
"""

from .config import Roundup
from .digest import bullet_leaves

COVERED_HEADER = (
    "Already covered: the digest of every episode the listener heard in the last {days} days, "
    "one paragraph each. Use this only to know what to leave out. Do not repeat a story told "
    "here unless the roundup adds a genuinely new development, and then give only that "
    "development. Take no facts, wording or layout from it."
)


def roundup_prompt(prompt: str, roundup: Roundup, episodes: list[dict]) -> str:
    """The writer's system prompt for a roundup.

    `prompt` is the feed's own, then come the roundup's instructions and what
    `episodes` (FeedMonitor.recent_digests rows) covered.
    """
    parts = [prompt.strip(), roundup.instructions.strip(),
             COVERED_HEADER.format(days=roundup.covered_days)]
    for ep in episodes:
        sentences = " ".join(text for text, _is_sub in bullet_leaves(ep["bullets"]))
        parts.append(f"{ep['feed_name']}: {ep['title']} (heard {ep['processed_at'][:10]}). "
                     f"{sentences}")
    if not episodes:
        parts.append("No episodes.")
    return "\n\n".join(parts)
