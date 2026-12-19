"""Substack: who may read a post.

A Substack feed carries a post for subscribers only as its title and, where
the author wrote no free preview, a "Read more" link back to the page: on
16-18 December 2026 three Astral Codex Ten posts went out as ten-second
episodes of their titles. The feed has no field that says a post is for
subscribers only, and where the author did write a preview its body cannot be
told from a short free post. Substack's post API says, as ``audience``:
"everyone" for a free post, otherwise the subscribers it is for ("only_paid",
"founding", "only_free").

The API is asked on the host of the post's own link, which for the feeds
followed here is the publication's own domain. GitHub's runners are refused
on *.substack.com but served on those domains (checked on 19 December 2026).
Substack limits requests per client across all its publications, and refused
some of 100 made within four seconds, so the pipeline asks only about the
posts a run might narrate (see main._leave_out_subscriber_only).
"""

import re
from urllib.parse import urlsplit

import httpx

TIMEOUT = 15.0

# What a Substack publication's feed names as its <generator>.
GENERATOR = "Substack"

# The audience of a post anyone may read.
PUBLIC = "everyone"

_POST_PATH = re.compile(r"/p/([^/]+)/?")
# The client the runner check of 19 December 2026 sent.
_HEADERS = {"User-Agent": "Mozilla/5.0 (feedcast)"}


def is_substack_feed(feed) -> bool:
    """Whether a feedparser result is a Substack publication's feed."""
    return feed.feed.get("generator") == GENERATOR


def post_api_url(link: str) -> str:
    """The post API URL for the Substack post at `link` (https://<host>/p/<slug>)."""
    parts = urlsplit(link)
    m = _POST_PATH.fullmatch(parts.path)
    if not (parts.scheme and parts.netloc and m):
        raise ValueError(f"not a link to a Substack post: {link}")
    return f"{parts.scheme}://{parts.netloc}/api/v1/posts/{m.group(1)}"


def audience(link: str) -> str:
    """Who may read the Substack post at `link`: PUBLIC, or the subscribers it is for.

    Raises when Substack cannot be asked or does not say: an unknown audience
    is not "everyone".
    """
    response = httpx.get(post_api_url(link), headers=_HEADERS, timeout=TIMEOUT,
                         follow_redirects=True)
    response.raise_for_status()
    data = response.json()
    who = data.get("audience") if isinstance(data, dict) else None
    if not isinstance(who, str) or not who:
        raise ValueError(f"Substack's post API gave no audience for {link}")
    return who
