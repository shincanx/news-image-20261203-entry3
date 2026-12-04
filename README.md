# The World in One Page — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/shincanx/news-image-20261203-entry3/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/shincanx/news-image-20261203-entry3/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An illustrated world front page summing up Thursday 3 December 2026 in one
image — built for the [make.fun bounty
news-image-20261203](https://make.fun/bounty/news-image-20261203).

## Concept

Unlike a dense broadsheet that crams in as many stories as possible, or a
clean front page with a single hero scene, this page is built the way the
day's best broadsheets work: a numbered world map, thirteen drawn scenes,
a UTC timeline and a date check — so a picture editor can verify every
story from the image itself.

- **Masthead:** "THE WORLD" — Thursday 3 December 2026, 31 stories, 13 regions
- **Date check:** every story is dated 3 December 2026 and sourced
  (AP · Reuters · BBC · Copernicus · UN · UPI)
- **Numbered map:** all 13 scenes pinned to their place on a world map
- **Lead:** Russian drone hits the Oasis mall in Kyiv — five killed, 31 hurt
- **13 drawn scenes:** Kyiv dusk, the first month past 2°C, India's 850-seat
  vote, Kim's Beijing visit, the Mauritania boat, Ethiopia's presidential
  vote, Riyadh debris, Gaza's flooded camps, Nepal's flood toll, the
  Queensland quake, Nvidia's chip leak, the record El Niño, Europa Clipper
- **UTC timeline:** the day's six key moments, 05:36–13:30 UTC
- **Also today:** 18 more one-line stories, all dated 3 December 2026
- **Footer:** markets (Brent $92.94, Nasdaq +0.3%, Dow −0.2%, yen past 161/$)

Total: 31 dated, sourced stories across 13 regions.

## Files

- `main.py` — the entrypoint: copies the committed `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (stdlib only, no network, deterministic)
- `render.py` — the builder: draws the whole front page with Pillow
  (run locally with `MAKEFUN_OUTPUT_DIR` set to this directory)
- `entry.png` — the rendered front page: 1024×1024 PNG, under 1 MiB
- `prompt.txt` — the bounty brief, verbatim

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 render.py   # redraw entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py     # copy it to /tmp/out/entry.png
```

Two runs of either program write byte-identical files (same sha256).
