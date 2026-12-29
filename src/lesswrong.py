"""LessWrong and Alignment Forum over GraphQL: a post's markdown, date and authors' names.

``fetch_lesswrong_markdown`` returns a post's markdown source, used by the
maths filter (mathiness.py) and full-text recovery (fulltext.py).

``posted_at`` says when a LessWrong post was actually written, as opposed to
curated. The curated feed carries the curation date as its pubDate, and
curation lags publication by anything from hours to weeks. Both dates are
wanted, for different jobs: curation decides whether an item is new to us and
dates its podcast episode (feed.Episode.released), publication is what the
email should call the release date.

Only the second needs asking the site, and only for LessWrong and Alignment
Forum links.

``author_names`` gives the people behind a post by the names a listener knows
them by. The feeds credit a post to its author's username ("TurnTrout"), and
the writer is told to add no name the source does not give, so on 1 Nov 2026
the briefing called Alex Turner "a former Google DeepMind safety researcher".
The site's profile carries the full name.
"""

import re
from datetime import datetime, timezone
from functools import lru_cache
from typing import Optional

import httpx

from . import notices

TIMEOUT = 15.0

_LW_HOSTS = ("lesswrong.com", "alignmentforum.org")
_POST_ID = re.compile(r"/posts/([A-Za-z0-9]{17})")
_UA = {"User-Agent": "Mozilla/5.0 (feedcast)"}


def lesswrong_post_id(link: str) -> Optional[str]:
    """Extract the 17-character post id from a LessWrong/Alignment Forum URL."""
    if not link or not any(h in link for h in _LW_HOSTS):
        return None
    m = _POST_ID.search(link)
    return m.group(1) if m else None


def _graphql_url(link: str) -> str:
    """The GraphQL endpoint of the site the link points at; both serve the same API."""
    host = "alignmentforum.org" if "alignmentforum" in link else "lesswrong.com"
    return f"https://www.{host}/graphql"


def _parse(stamp: str | None) -> datetime | None:
    """LessWrong returns UTC ISO-8601 with a Z; the pipeline works naive UTC."""
    if not stamp:
        return None
    try:
        parsed = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed.astimezone(timezone.utc).replace(tzinfo=None)


async def _post_fields(link: str, pid: str, fields: str) -> tuple[dict | None, str]:
    """(the post's `fields`, "") from the site's GraphQL, or (None, what went wrong).

    A GraphQL error comes back as a 200 with `errors` and a null where the
    post should be, and is reported like a failed request.
    """
    query = '{post(input:{selector:{_id:"%s"}}){result{%s}}}' % (pid, fields)
    try:
        async with httpx.AsyncClient(timeout=TIMEOUT) as client:
            response = await client.post(_graphql_url(link), json={"query": query}, headers=_UA)
            response.raise_for_status()
            data = response.json()
    except Exception as exc:
        return None, f"{type(exc).__name__}: {str(exc)[:160]}"
    result = (((data.get("data") or {}).get("post") or {}).get("result")
              if isinstance(data, dict) else None)
    if not isinstance(result, dict):
        errors = data.get("errors") if isinstance(data, dict) else None
        return None, f"no post in the reply; errors: {str(errors)[:300]}"
    return result, ""


def _failed(what: str, pid: str, reason: str, stands: str) -> None:
    """Print a failed lookup with the post id and add it to the run's notices."""
    note = f"LessWrong {what} lookup for {pid} failed ({reason}); {stands}"
    print(f"    {note}")
    notices.add(note)


async def posted_at(link: str) -> datetime | None:
    """When the post behind this link was published, or None if unknown.

    Never raises: a date that cannot be improved simply stays as the feed
    reported it, and a missing date is not worth losing an episode over. A
    lookup that fails is printed with the post id and added to the run's
    notices, because the email then gives the curation date as the release
    date.
    """
    pid = lesswrong_post_id(link)
    if not pid:
        return None
    result, problem = await _post_fields(link, pid, "postedAt")
    if result is not None and not result.get("postedAt"):
        problem = "no postedAt in the reply"
    if problem:
        return _failed("date", pid, problem, "the feed's date stands")
    return _parse(result["postedAt"])


def _byline(user: dict) -> str:
    """One author as "Full Name (username)", or the username when that is all there is."""
    shown = (user.get("displayName") or "").strip()
    full = (user.get("fullName") or "").strip()
    if not full or full.lower() == shown.lower():
        return shown
    return f"{full} ({shown})" if shown else full


async def author_names(link: str) -> list[str] | None:
    """The authors of the post behind this link, each as "Full Name (username)".

    None when the link is not a LessWrong or Alignment Forum post, when no
    author's profile gives a full name, or when the lookup fails; the caller
    then keeps the names the feed gave. Never raises. A failed lookup is
    printed with the post id and added to the run's notices, because the
    writer then sees a username and may describe its author by role alone.
    """
    pid = lesswrong_post_id(link)
    if not pid:
        return None
    result, problem = await _post_fields(
        link, pid, "user{displayName fullName} coauthors{displayName fullName}")
    if problem:
        return _failed("author", pid, problem, "the feed's names stand")
    users = [u for u in [result.get("user"), *(result.get("coauthors") or [])] if u]
    bylines = [(_byline(u), (u.get("displayName") or "").strip()) for u in users]
    # A profile with no full name adds nothing, and the feed may say more than
    # the site does: Zvi's feed credits "Zvi Mowshowitz", his profile "Zvi".
    if not any(line != shown for line, shown in bylines):
        return None
    return [n for n in dict.fromkeys(line for line, _ in bylines) if n]


@lru_cache(maxsize=128)
def _graphql_markdown(post_id: str, url: str, timeout: float) -> Optional[str]:
    """Fetch one post's markdown, raising on transport failure.

    Raising rather than returning None is what makes the cache safe. lru_cache
    stores return values and not exceptions, so a timeout or a 502 is retried
    by the next caller, while a real "this post has no markdown" answer is
    remembered. Caching the failure instead would be quietly destructive: the
    maths filter runs first, so one flaky GraphQL call would poison the entry
    for fulltext.py, the episode would be built from the 3% podcast blurb, and
    marking it processed means it never gets another chance.
    """
    query = ('{post(input:{selector:{_id:"%s"}}){result{contents{markdown}}}}'
             % post_id)
    r = httpx.post(url, json={"query": query}, timeout=timeout, headers=_UA)
    r.raise_for_status()
    data = r.json()
    # `or {}` at every level, not `.get(k, {})`. GraphQL answers a deleted,
    # draft or unknown post with an explicit null rather than a missing key, and
    # .get("result", {}) hands back that null. The AttributeError that follows
    # would read as a failed fetch, which inverts this function's whole
    # contract: a permanent "no markdown here" gets refetched every run and is
    # reported to the user as a transient failure.
    return ((((data.get("data") or {}).get("post") or {})
             .get("result") or {}).get("contents") or {}).get("markdown")


def fetch_lesswrong_markdown(link: str, timeout: float = 30.0) -> Optional[str]:
    """Fetch a post's markdown source, where the LaTeX survives.

    None means there is no markdown to have: the link is not a LessWrong or
    Alignment Forum post, or the site answered that the post has none. A
    request that fails raises, so the caller fails the entry rather than
    scoring or narrating the feed body, whose maths is stripped and which may
    be an excerpt.
    """
    post_id = lesswrong_post_id(link)
    if not post_id:
        return None
    return _graphql_markdown(post_id, _graphql_url(link), timeout)
