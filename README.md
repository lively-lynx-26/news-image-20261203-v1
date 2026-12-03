# One day of world news — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lively-lynx-26/news-image-20261203-v1/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lively-lynx-26/news-image-20261203-v1/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Bounty: [make.fun/bounty/news-image-20261203](https://make.fun/bounty/news-image-20261203)

This repository holds an entry for the make.fun contest that asks for a
single picture of one day's world news. The picture here covers Thursday
3 December 2026 and nothing else: every item on the page belongs to that
day, and anything from an earlier day is kept out of it.

## What the page shows

The image is laid out like the front page of a newspaper. Across the top
sits a large date masthead naming Thursday 3 December 2026, with a strip
of six big numbers from the day underneath it. A colour-coded strip breaks
the stories down by region, and a short timeline places the day's key
moments on a UTC clock.

Below that, three hero stories get the biggest treatment, each with its
own drawn scene: the overnight strikes on Kyiv, Kim Jong Un wrapping up
his visit to Beijing, and the United Nations report on Lebanon. A numbered
mid-grid carries ten more stories, and a further list gathers the rest of
the day, bringing the total to 44 stories. A world map marks where the
numbered stories happened, with pins that match the story numbers. At the
foot of the page, a date-check note lists well-known stories that were
left out on purpose because they belong to other days, and every story
names the outlet it came from.

## The files

- `entry.png` — the finished front page, 1024 by 1024 pixels.
- `main.py` — the entry program, Python 3.13 standard library only, no
  network. It copies `entry.png` byte-for-byte to the output directory.

## Running it

```sh
python3 main.py
```

By default the program writes to an `output` folder next to `main.py`.
Set `MAKEFUN_OUTPUT_DIR` to point it somewhere else; when that directory
cannot be written to, it falls back to the `output` folder instead. After
writing, the program reads the copy back and checks it matches the
shipped image byte-for-byte before reporting success.
