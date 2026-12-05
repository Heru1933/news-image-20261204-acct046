# Friday 4 December 2026 — The World in One Day (42 stories)

A one-page illustrated front page summing up Friday 4 December 2026:
15 drawn hero stories + 27 more in brief, a Friday-in-numbers strip, a
Friday-in-UTC timeline, a world map with numbered pins, a DATE CHECK box
and a HOW SURE legend.

## What is on the page

- Navy header: "THE WORLD ON ONE DAY" + "Friday 4 December 2026" +
  "42 STORIES · 15 DRAWN · 27 IN BRIEF · ALL TIMES UTC".
- 15 numbered heroes (3 large + 12 small), each with a drawn illustration
  (no faces, victims, blood, or real logos), a CONFIRMED / OFFICIAL /
  REPORTED tag, and WHY IT MATTERS on the big three: Kyiv evening strike,
  Bitcoin's crash to $42,000, Papua riots (62 dead), US jobs (−6,000),
  RBI hike to 6%, Bolton's six-month sentence, the F-16 rescue, Duterte's
  trial, Kim's return from China, the 500-strong Gaza force, Yoon's
  sentence cut to 23 years, Hezbollah clashes in Beirut, the Woolworths
  breach (14 million), Estonia's Baltic warning, and the Bougainville
  vote rejection.
- ALSO ON FRIDAY 4 DECEMBER: 27 stories in three columns.
- WHERE IT HAPPENED: a world map with real Natural Earth coastlines,
  numbered pins 1–15 and dots 16–42.
- FRIDAY IN NUMBERS strip (62 / −6,000 / 6.0% / $42k / 500 / 14m) and
  the teal FRIDAY IN UTC bar (04:30 RBI · 07:22 Papua · 13:30 US jobs ·
  18:05 Bitcoin · 20:49 Gaza).
- A red DATE CHECK bar and a sources footer.

## Sources

- 26 stories from the user's own verified list
  (`berita-hard-news-4-desember-2026.md`, Part A).
- 16 stories from the 4 December fresh research
  (`RESEARCH-04DEC-FRESH.md`): Kyiv evening strike, Operation Whale,
  EU €1.79bn, Kim's return, RBI hike, Papua toll 62, Gaza force of 500,
  Yoon's sentence cut, Estonia's Baltic warning, PNG's Bougainville vote,
  Paris shadow-fleet meeting, UN nuclear-control call, Trump–Xi G20 plan,
  SpaceX double launch, Gukesh game 8, F1 Abu Dhabi.

Excluded on purpose: the Sarov blast (happened Thursday 3 Dec evening)
and the reference-only items that are not verified in either source
(Senegal migrant boat, Abby Choi verdict, Tunisia shipwreck, Japan
student). Bitcoin uses full-day verified figures (low ~$42,000).

## Build

`entry.png` is 1024×1024, drawn at 3× supersampling from the v2 render
script (kept in the workdir, not in this repo). This account's copy uses
the seeded variant illustrations (seed 46); the layout, text, numbers,
chart, and map are identical across all variants. `main.py` only copies
the finished image to the harness output directory.

## Run it

```sh
python3 main.py   # writes /output/entry.png
```
