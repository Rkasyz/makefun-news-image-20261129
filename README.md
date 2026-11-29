[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/c/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Rkasyz/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Rkasyz/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# The World in One Day — Sunday 29 November 2026

A newspaper front page that sums up the world's news of Sunday
29 November 2026 in one image, for the make.fun competition
[news-image-20261129](https://make.fun/c/news-image-20261129).

## The day's news on the page

- **Spain goes to the polls** — snap general election; polls open 9am–8pm
  CET. The centre-right PP leads at about 30%, ahead of PM Pedro
  Sánchez's Socialists, but needs Vox support to reach the 176 seats for
  a majority. A far-right party could enter national government for the
  first time since Franco.
- **Quake shakes Los Angeles** — magnitude 5.0 off Manhattan Beach;
  ceiling tiles fall at LAX as tremors roll across the city.
- **Bus plunge kills 9 in Honduras** — 28 hurt as a passenger bus leaves
  the road and falls into a ravine.
- **Palmeiras lift the Copa Libertadores** — Ramon Sosa's goal beats
  Estudiantes 1–0 in Montevideo, a fourth title.
- **India 206–8 after NZ 356** — day three of the second Test in
  Christchurch.
- **PSG win nine in a row** — Dembélé scores in a 2–0 win over Lorient.

Sources: Reuters and the Associated Press, as reported on 29 November 2026.

## How it works

`main.py` (Python 3.13, standard library only) copies the front page,
`entry.png`, to `/output/entry.png`. Before copying it checks the PNG is
whole (every chunk's CRC, ending at IEND), within the gate limits
(≤ 1 MiB, ≤ 1024×1024), writes it atomically, and verifies the output's
SHA-256 matches the source. Two runs write the same bytes.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the program (copies and validates `entry.png`)
- `entry.png` — the front page, 1024×1024 PNG
- `README.md` — this file
- `LICENSE` — MIT
