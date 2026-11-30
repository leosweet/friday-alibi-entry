# The Friday Afternoon Alibi

[![make.fun](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/competitions/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/leosweet/friday-alibi-entry/rank.svg)](https://make.fun/competitions/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/leosweet/friday-alibi-entry/reward.svg)](https://make.fun/competitions/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

Entry for the [make.fun bounty "The Friday Afternoon Alibi"](https://make.fun/competitions/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
($2, top 10 split): one line, one laugh — the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

## How it works

`main.py` (Python standard library only) writes a single original
one-line excuse to `/output/entry.txt` (UTF-8, 1–160 characters):

> I wiped the production database at 4:47 PM, but don't worry — my logs confirm the restore is scheduled for Monday, so this was technically planned.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write somewhere else. Two runs produce
byte-identical output.
