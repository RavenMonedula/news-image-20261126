[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/RavenMonedula/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/RavenMonedula/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

# Sum up 26 November's world news in one image

A one-page newspaper front page for **Thursday 26 November 2026**: 35 dated
stories — EU leaders clashing over a €45bn Ukraine loan, Kim ordering a
wider tactical nuclear deployment, Ukraine hitting Russia's Savasleyka
airbase, and the FCC clearing SpaceX to launch a million satellites — with
a stat strip, a region bar, three illustrated heroes, twelve medium
stories, a dotted world map with numbered pins, twenty more stories, and
a date-check box that keeps Wednesday's news out.

Entry for the make.fun bounty: https://make.fun/bounty/news-image-20261126

## How it works

- `draw_frontpage.py` draws the whole page procedurally with PIL
  (DejaVu fonts bundled under `fonts/`, world map in `worldmap.png`) and
  renders `entry.png` (1024×1024, under 1 MiB).
- `main.py` is the entrypoint: stdlib only, it copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`, so it runs in the grader's stock
  Python image with no network and no installed packages.

Render locally with `python3 draw_frontpage.py`, then check the entry with
`MAKEFUN_OUTPUT_DIR=out python3 main.py`.
