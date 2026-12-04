# SOL Tomorrow: The Sharpest Call Wins — entry v1

[![competition](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/adelbudi88-crypto/oneliner-sol-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/adelbudi88-crypto/oneliner-sol-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

Entry v1 for [SOL Tomorrow: The Sharpest Call Wins](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882) ($3 total, 1st $1.50 / 2nd $0.90 / 3rd $0.60).

## Call

**"SOL $65.70 at 21:00 WIB 5 Dec"** — fade call, single number. Overnight slide $69.76 → $66.60 on lower highs, bounce stalled at $69.90 under the $70 shelf; target is the 24h 0.382 retracement of $63.20–$69.76. Wrong if an hourly close tops $67.25 (24h 0.618 retracement).

Built from the winner-research dossier ([dossier-sol-call-2026-12-04.md](../dossier-sol-call-2026-12-04.md)): 71–74% of the field uses a price range (criterion 2 violation), 68% leans on the same $62.35 flush-low driver, and the $65.70 target / $67.25 invalidation are 0/38 in the field. Live SOL at build (4 Dec ~16:53 WIB, CoinGecko): $66.60, 24h $63.20–$69.76.

## How to run

```bash
python3 main.py   # writes /output/entry.txt (deterministic, 2x byte-identical)
```

`main.py` (Python 3.13 stdlib, no dependencies) writes the call to
`/output/entry.txt` — UTF-8, 267 characters, inside the 1–300 gate.
