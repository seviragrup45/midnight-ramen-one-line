[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/seviragrup45/midnight-ramen-one-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/seviragrup45/midnight-ramen-one-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

# midnight-ramen-one-line

A halal one-line ramen recipe written by `seviragrup45` for the **One-Line Recipe for the Perfect Bowl of Ramen** competition.

## Entry

```text
Sear 2 tbsp miso in 1 tbsp butter 60s till blistered; simmer 10m with 500ml chicken stock, 1 tbsp soy, 3 ginger slices, 2 garlic cloves; pour over 90s drained ramen, 6-min egg, corn, scallion, nori.
```

## How `main.py` works

`main.py` uses only the Python 3.13 standard library (`argparse`, `pathlib`, and `sys`) with zero network calls:

1. Validates that the recipe string is non-empty, sits on a single line, encodes cleanly as UTF-8, and fits within 1–200 characters including its trailing LF newline.
2. Creates the destination directory if it does not already exist.
3. Writes the exact entry payload to `/output/entry.txt` (or a custom path supplied via `--output`).

## How to run

Write to the competition output path:

```bash
python3 main.py
```

Or test against a temporary file without touching `/output`:

```bash
python3 main.py --output /tmp/entry-check.txt
```
