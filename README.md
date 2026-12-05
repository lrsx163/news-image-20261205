# news-image-20261205 — 5 December 2026 in one image

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)
[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/lrsx163/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/lrsx163/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

An entry for the make.fun bounty **"Sum up 5 December's world news in one
image"** ([bounty page](https://make.fun/bounty/news-image-20261205)).

![The entry image](entry.png)

## The day's stories

The front page sums up Saturday 5 December 2026:

- **Hormuz on fire** — tankers burn off the UAE near the Strait of Hormuz;
  a U.S. F-16 is down and its pilot was rescued, with Iran saying friendly
  fire.
- **Pakistan** — militants kill 5 and seize about 30 hostages at the Reko
  Diq copper-gold mine in Balochistan.
- **China** — a truck fire in a Fujian expressway tunnel kills 26.
- **Ukraine** — Russian attacks kill 4 in Kyiv and Kaniv; the EU says they
  may be war crimes.
- **Markets** — stocks slide on AI fears (S&P 500 −1.47%) as U.S. jobs fall
  6,000 in November.
- Also today: the strongest El Niño on record (UN), Gambia votes on
  Barrow's third term, and Gaza tent camps flood as meningitis cases rise.

Sources: Reuters, BBC, AFP and state media reporting of 5 December 2026,
via One Turn and Horizon.

## How it works

- `entry.png` — the judged image: a 1024×1024 editorial front page. The
  lead illustration (`assets/lead.webp`) was generated for this entry;
  `make_image.py` composites it with PIL-drawn headlines, story panels and
  icons so all text stays crisp and correctly spelled.
- `main.py` — the entry program (Python 3.13, standard library only). It
  copies `entry.png` to `/output/entry.png` and chmods it `0644`. The copy
  is byte-for-byte, so both grader runs write identical bytes.

## Run it locally

```sh
python3 make_image.py            # rebuild entry.png (needs Pillow)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
