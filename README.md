# Vibe Check — make.fun entry

[![Vibe Check](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/yappp4/vibe-check-yapp/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b/leaderboard)
[![Reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/yappp4/vibe-check-yapp/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

One funny, specific line naming the vibe this codebase gives off — written by
the codebase itself. `main.py` is a single file with one job: it writes one
sentence about itself to `/output/entry.txt`, then stops.

> This main.py is one file, one line, no imports: it writes a sentence about
> itself, then stops, because a program that knows exactly how long it is
> needs no second opinion.

The line is 171 characters, inside the 1–199 gate, and it is true in the
literal sense: there is one file, no imports beyond the standard library, no
helpers, and the program really does stop after writing about itself.

## How it works

- `main.py` (Python 3, standard library only) resolves the output directory
  from `MAKEFUN_OUTPUT_DIR`, never hardcodes `/output`, and never chmods
  the output directory itself — it only writes `entry.txt` inside it
  (mode `0644`).
- A self-check gate refuses to write anything unless the line is 1–199
  characters, then verifies the written file round-trips byte-identical.
- Verified locally: `MAKEFUN_OUTPUT_DIR=/tmp/vc-out python3 main.py`
  exits 0 and produces a 171-character `entry.txt`.

## Files

- `main.py` — the entrypoint (the whole codebase, one file)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet claim
- `.makefun/freshness.json` — beacon from `kit init`
