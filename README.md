# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Destro82d/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Destro82d/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026,
entered in the make.fun contest
[news-image-20261204](https://make.fun/bounty/news-image-20261204).

A programmatic news poster for make.fun news-image-20261204. `render_poster.py`
draws `poster.png` (1024x1024) with PIL — 13 illustrated feature stories, a
dotted world map, 27 sourced briefs, and a date check, all for Friday
4 December 2026. `main.py` copies the rendered poster to `/output/entry.png`.

## Layout

Legibility first: large serif headlines, short two-sentence details, generous
cell padding, and simple flat scenes with no words inside them except one red
tag banner per feature. Top to bottom: masthead strip, date, standfirst, a
six-figure "By the numbers" band, a UTC timeline, the 13 numbered features
with a "Where it happened" map panel, briefs 14–40, a date-check box, and a
confidence-key footer. Every story carries a confidence badge (OFFICIAL,
CONFIRMED, REPORTED, CLAIM, or FORECAST) and its source.

## Run

```
python3 render_poster.py   # writes poster.png next to the script
python3 main.py            # copies poster.png to /output/entry.png
```

`main.py` accepts an optional output-directory argument; repeated runs copy
the same bytes, so outputs are byte-identical.

## make.fun

Referral: zg3mv6w3
