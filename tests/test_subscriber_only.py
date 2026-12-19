"""Posts only a publication's subscribers may read are left out.

On 16, 17 and 18 December 2026 Astral Codex Ten published three posts for
paying subscribers. Its Substack feed carries such a post as its title and a
"Read more" link back to the page, and each was narrated as a ten-second
episode of its title, with a digest saying there was nothing to digest. The
feed has no field that marks such a post; Substack's post API does
(`audience`), and the pipeline asks it about each new post of a Substack feed.

These run async_main end to end on the `pipeline` fixture's scratch repository
(tests/conftest.py), with Substack's API answered by the test.
"""

import re

import httpx
import pytest

from src import substack
from tests.conftest import item, needs_ffmpeg
from tests.test_pipeline_failures import listed

# The real narrator joins its chunks with ffmpeg, and the feed reads each MP3 with ffprobe.
pytestmark = needs_ffmpeg

ACX = "https://www.astralcodexten.com/p/"


def read_more(slug: str) -> str:
    """The whole feed body of a post for paying subscribers, as ACX's feed carries it."""
    return f'<a href="{ACX}{slug}">Read more</a>'


def post_api(audiences: dict[str, str | int]):
    """Substack's post API: each slug's `audience`, or the HTTP status it fails with."""
    def answer(request: httpx.Request) -> httpx.Response:
        m = re.fullmatch(r"/api/v1/posts/([^/]+)", request.url.path)
        if not m:
            return httpx.Response(404)
        who = audiences[m.group(1)]
        if isinstance(who, int):
            return httpx.Response(who)
        return httpx.Response(200, json={"slug": m.group(1), "audience": who})
    return answer


def asked(pipeline) -> list[str]:
    """The post API URLs the run requested."""
    return [str(r.url) for r in pipeline.requests if "/api/v1/posts/" in r.url.path]


@pytest.mark.parametrize("audience", ["only_paid", "founding", "only_free"])
def test_a_post_for_subscribers_is_left_out_and_the_free_one_before_it_is_taken(
        pipeline, capsys, audience):
    """The incident: the newest post was for paying subscribers.

    Each feed gives a run only its newest new post, so the paid post must be
    dropped before that choice: otherwise the free post before it waits for a
    later run, and may age out of the window first.
    """
    pipeline.feed("ACX", item("Paradoxes Of Prescriptivism", ACX + "paradoxes", hours_ago=5),
                  item("Load-Bearing", ACX + "load-bearing", body=read_more("load-bearing")),
                  generator="Substack")
    pipeline.answer = post_api({"paradoxes": "everyone", "load-bearing": audience})
    email = pipeline.run()
    assert "\nNew episode:\n* Paradoxes Of Prescriptivism\n" in email
    assert "Load-Bearing" not in email
    assert not pipeline.monitor.is_processed(link=ACX + "load-bearing")
    assert asked(pipeline) == [
        "https://www.astralcodexten.com/api/v1/posts/paradoxes",
        "https://www.astralcodexten.com/api/v1/posts/load-bearing"]
    assert (f"ACX: leaving out Load-Bearing: for subscribers only (Substack audience "
            f"{audience!r}) <{ACX}load-bearing>") in capsys.readouterr().out


def test_a_short_free_post_is_narrated(pipeline):
    """What decides is who may read the post, never how short its feed body is."""
    pipeline.feed("ACX", item("Meetups This Week", ACX + "meetups", body="See you Saturday."),
                  generator="Substack")
    pipeline.answer = post_api({"meetups": "everyone"})
    email = pipeline.run()
    assert "\nNew episode:\n* Meetups This Week\n" in email


def test_a_feed_not_on_substack_is_not_asked(pipeline):
    pipeline.feed("Scott", item("Does Georgism Work?", "https://acx/1"))
    email = pipeline.run()
    assert "\nNew episode:\n* Does Georgism Work?\n" in email
    assert asked(pipeline) == []


@pytest.mark.parametrize("failure", [429, {}], ids=["refused", "no audience"])
def test_a_post_substack_cannot_answer_for_waits_for_the_next_run(pipeline, failure):
    """Not knowing who may read a post is not "everyone": the post waits.

    The email names it, the feed's other posts go on, and it is new again on
    the next run.
    """
    pipeline.feed("ACX", item("Paradoxes Of Prescriptivism", ACX + "paradoxes", hours_ago=5),
                  item("Load-Bearing", ACX + "load-bearing"), generator="Substack")
    if failure == 429:
        pipeline.answer = post_api({"paradoxes": "everyone", "load-bearing": 429})
        reason = "HTTPStatusError: Client error '429 Too Many Requests'"
    else:
        answer = post_api({"paradoxes": "everyone"})
        pipeline.answer = lambda request: (httpx.Response(200, json=failure)
                                           if "load-bearing" in request.url.path
                                           else answer(request))
        reason = f"ValueError: Substack's post API gave no audience for {ACX}load-bearing"
    email = pipeline.run()
    assert "\nNew episode:\n* Paradoxes Of Prescriptivism\n" in email
    (note,) = listed(email, "Fallbacks and skips this run:")
    assert note.startswith("ACX: Load-Bearing held back for the next run: could not ask "
                           f"Substack who may read it ({reason}")
    assert "\n" not in note      # httpx's second line, a link to MDN, is left out
    assert not pipeline.monitor.is_processed(link=ACX + "load-bearing")

    pipeline.answer = post_api({"load-bearing": "everyone"})
    email = pipeline.run()
    assert "\nNew episode:\n* Load-Bearing\n" in email


@pytest.mark.parametrize("link", [ACX + "load-bearing", ACX + "load-bearing/"])
def test_substack_is_asked_on_the_posts_own_host(link):
    """The publication's own domain: GitHub's runners are refused on *.substack.com."""
    assert (substack.post_api_url(link)
            == "https://www.astralcodexten.com/api/v1/posts/load-bearing")


@pytest.mark.parametrize("link", ["https://www.astralcodexten.com/about",
                                  "https://www.astralcodexten.com/p/a/comments", "/p/a", ""])
def test_a_link_that_is_not_to_a_post_is_refused(link):
    with pytest.raises(ValueError, match="not a link to a Substack post"):
        substack.post_api_url(link)
