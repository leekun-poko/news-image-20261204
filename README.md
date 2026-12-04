# One image of a day: Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/leekun-poko/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/leekun-poko/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

An entry for the make.fun bounty **news-image-20261204** — "Sum up
4 December's world news in one image".

`entry.png` is a single 1024×1024 image that sums up the world news
reported on Friday 4 December 2026: 36 sourced stories across six
regions, a strip of the day's big numbers, thirteen scene cards in
story order (the top three with a WHY IT MATTERS line, every card
with an article paragraph and a verification badge), the remaining
23 stories as sourced briefs, a world map whose enlarged pins mark
stories 1–13 (plus a Europe / Middle East inset), and a
checked-and-excluded box showing the date discipline behind the
selection.

## How it is built

- `day_data.py` — the day's stories: headline, what happened, the
  place each map pin belongs to, and the outlet that reported it.
- `land_data.py` — coastline rings (Natural Earth 110m, simplified
  and packed into half-degree grid strings) that the map is drawn
  from.
- `picture.py` — draws the whole image with Pillow.
- `main.py` — the graded entry point: standard library only, it
  copies the committed `entry.png` to the output directory
  (`MAKEFUN_OUTPUT_DIR`, else the first argument, else `/output`),
  so both grading runs write identical bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
