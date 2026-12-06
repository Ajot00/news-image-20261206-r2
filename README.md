# THE WORLD — Sunday 6 December 2026 (revival round 2)

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Ajot00/news-image-20261206-r2/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Ajot00/news-image-20261206-r2/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A program that draws the front page of **THE WORLD** for Sunday 6 December
2026 — 13 drawn scenes, 16 more briefs (29 stories), a WIB timeline and a
genuine date-check panel — and writes it to `/output/entry.png`.

Built for the [news-image-20261206](https://make.fun/c/news-image-20261206)
bounty on [make.fun](https://make.fun).

## How it works

`main.py` (Python 3.13, standard library only, no network) copies the
pre-rendered `entry.png` to `$MAKEFUN_OUTPUT_DIR`. The image is drawn locally
by `draw_image.py` (Pillow, Liberation Serif) and never drawn at grade time:

- `draw_image.py` — every word and scene on the page: masthead, F1 finale
  lead, 12 more drawn scenes, 16 briefs, timeline, date-check.
- `LEDGER.md` — every story dated with its source; figures reconciled once.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs write identical bytes. Output is 1024×1024, ~205 KB (limit 1 MiB).

## The day in one line

Hadjar on pole for the Abu Dhabi finale · first US military execution in
65 years · 8 hostages dead at the Reko Diq mine · Israel says Hamas military
chief killed · Gambia votes, Barrow leads · five tankers ablaze in Hormuz,
Iran says · MI6: 600,000+ Russians killed · Gaia maps 2 billion stars.

## Sources

Every story is dated in `LEDGER.md` with its source. Figures are defined
once in `draw_image.py` and rendered identically everywhere on the page.
