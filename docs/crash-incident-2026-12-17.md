# Daily run aborted on 2026-12-17 with a corrupt heap, probably from extracting pages in threads

[Run 49984134860](https://github.com/tbuckworth/feedcast/actions/runs/49984134860)
(desktop cron dispatch, 05:30 UTC) died in its "Run pipeline" step 21 seconds
after it started:

```
05:31:38.744 corrupted size vs. prev_size while consolidating
05:31:40.759 ##[error]Process completed with exit code 134.
```

The message is from glibc, which aborts a process whose heap is corrupt. The
log held nothing else: Python buffers what it prints to a pipe, and the abort
discarded the buffer. No email had been sent and nothing pushed. Packages,
Python and runner image were the same as in the run of 16 Dec, which succeeded.

## Recovery

The watchdog launched an agent, which dispatched the daily run again at 05:35.
[Run 49984841796](https://github.com/tbuckworth/feedcast/actions/runs/49984841796)
emailed the list (FEEDCAST_EMAIL_TO and 14 BCC) at 05:38 with no bounce, and by
05:43 the live feed listed the briefing and both new posts. All 99 of its
enclosures returned 200 with the length the feed gives.

## Why it crashed

The log does not show which code corrupted the heap. The probable cause is the
step that downloads the chosen news stories, which runs trafilatura in up to
five threads (`fetch_full_text` in `src/news.py`). trafilatura 2.0.0 parses
every page with one module-level lxml parser, and lxml's parser shares a table
of tag and attribute names that is not locked between threads. lxml's notes for
7.0.0b2 describe the fault (GH#594), and trafilatura 2.4.0 gives each call its
own parser (#1092).

The crash was reproduced on the desktop, with the locked packages:

| trafilatura | lxml | threads | input | processes that crashed |
|---|---|---|---|---|
| 2.0.0 | 6.0.2 | 5 | 152 saved news and blog pages | 1 of 19 |
| 2.0.0 | 6.0.2 | 1 | the same pages | 0 of 14 |
| 2.4.0 | 6.2.1 | 5 | the same pages | 0 of 15 |
| 2.0.0 | 6.0.2 | 5 | 40 pages of unique tag and attribute names | 13 of 15 |
| 2.4.0 | 6.2.1 | 5 | the same 40 pages | 0 of 15 |

Each process in the first three rows read 480 pages; a daily run reads about
12, so the crash is rare in production. Upgrading lxml alone to 6.2.1 did not
help: 10 of 15 processes crashed on 24 pages of unique names.

## Fix

- trafilatura 2.4.0 or later is required. On the 152 saved pages its text is
  nearly the same as 2.0.0's: the least similar page scored 0.96 (difflib ratio
  over words), and the same two pages were refused as too short. Of 56 live news
  links, both versions read the same 49. The other seven are Alignment Forum
  posts, which the site refuses to automated clients with a 429. 2.4.0 retries
  a 429, so such a story can take 30 seconds to fall back to its blurb, where
  2.0.0 gave up at once.
- `update-feed.yml` runs Python unbuffered and with its fault handler on, so a
  crash in native code keeps the log and prints each thread's stack.
