# news-image-20261204 — THE WORLD, Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Junior-Coding-ID/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Junior-Coding-ID/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026: a
newspaper front page, **THE WORLD**. Headline: the Russian strike on the
OASIS mall in Kyiv — 4 dead, the third straight day of strikes on the
Ukrainian capital. Below it, three columns: El Niño heat (+2.0 °C, oceans
warmest on record), Nvidia's Jensen Huang facing the U.S. Senate over
China chip curbs, and Bad Bunny topping Spotify Wrapped 2026.

## How it works

`render.py` (Pillow, run locally in the build session) draws the front
page from constants — no photos, no network, no randomness, no system
time — and writes `entry.png` (1024×1024 PNG). `main.py` is the graded
program: standard library only (the grading sandbox installs nothing),
it copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`)
and verifies the copy byte for byte, including the PNG header and the
IEND trailer. Both runs write the same bytes.

```sh
python3 render.py            # re-render entry.png locally
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## News sources

- Russia's strikes on Kyiv and the OASIS mall, 4 dead — Reuters / AP,
  first reported 3–4 December 2026.
- Zelensky offers a frontline ceasefire — reported 4 December 2026.
- Nvidia tightens export-compliance; Huang grilled in the U.S. Senate
  over China chips — reported 3–4 December 2026.
- Estonia closes all land borders with Russia — reported 4 December 2026.
- El Niño oceans warmest on record (+2.05 °C) — UN / climate reporting,
  December 2026.
- Spotify Wrapped 2026: Bad Bunny No. 1 — Spotify, December 2026.

Time-zone note: events of 3 December in the West were first reported on
4 December in Asia; this contest is about the news of 4 December 2026 in
any time zone, which is what the front page shows.

## Owner

Built by [Junior-Coding-ID](https://github.com/Junior-Coding-ID) for
[@coin-airdrop-id](https://make.fun) on make.fun.

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
