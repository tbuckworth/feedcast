# Transformer's Weekly Briefing against the rest of Feedcast, 2026-12-19

Titus found Transformer's episodes too long and too frequent, and suspected
that its Weekly Briefing repeated news the other feeds had already given. This
report measures both. The `roundup` setting of the Transformer feed in
config.yaml (src/roundup.py) is the outcome.

## Share of the feed

The episodes still in the feed on 19 Dec (processed 19 Nov to 19 Dec; older
ones are deleted after 30 days) were measured with ffprobe on their MP3s.

| Source | Episodes | Minutes |
|---|--:|--:|
| Transformer | 13 | 253 |
| of which the Weekly Briefing | 4 | 134 |
| Daily News Briefing | 30 | 171 |
| Scott Alexander | 15 | 158 |
| Zvi Mowshowitz | 23 | 99 |
| All others | 16 | 96 |
| All | 97 | 776 |

Transformer was a third of the feed's audio. Its Weeklies ran 31, 30, 32 and
41 minutes; its other posts 7 to 22 minutes. It published 18 posts in the six
weeks from 8 Nov (Substack's archive API), and the one-post-per-feed-per-run
rule (`_take_newest`) let one of the 14 in the window age out unread.

## What a Weekly is made of

Each of the last three Weeklies (4, 11 and 18 Dec) was split into numbered
items: the paragraphs of the lead essay (THE BIG STORY) and every item of the
news sections. A Claude Sonnet 5.5 judge per Weekly compared each item with
what Feedcast had narrated in the seven days before that Weekly was narrated:
the Daily News Briefing transcripts, the writer's script of every summarised
episode (data/sources), and the text of every post read in full. Each item was
marked covered (the same event was told), partly (the same story, but the item
adds a substantive fact), new, or boilerplate. Every covered or partly
verdict had to quote the episode it matched; all 135 quotes were found word
for word. The judges were told to choose the less covered verdict when unsure.

Shares of each episode's text, weighted by length:

| Weekly | Minutes | Lead essay | Covered or partly | New | News items |
|---|--:|--:|--:|--:|--:|
| 4 Dec | 30 | 10% | 34% | 56% | 143 |
| 11 Dec | 32 | 9% | 30% | 61% | 170 |
| 18 Dec | 41 | 12% | 23% | 63% | 199 |

The repeated stories were each week's biggest: the Nvidia chip-smuggling
hearings, the cryptography scare and California's AI bills, each told in five
to eight earlier episodes, mostly the Daily News Briefing and Zvi. The new
items were mostly small: bills introduced, hires, lobbying, quotes. The lead
essay's subject was new on 4 Dec and partly covered on 11 and 18 Dec, but its
argument was new each time.

## Conclusion

Leaving the repeated items out of a full reading would still leave 20 to 30
minutes. Titus chose (19 Dec) to have the Weekly summarised in about five
minutes, opening with the lead essay and keeping only news not already
narrated, and to keep reading Transformer's other posts in full.
