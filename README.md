[![make.fun · u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)
[![rank](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/AARenor/mf_u_presidonut_what_the_fridge_g_4_0524/rank.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/leaderboard)
[![reward](https://make.fun/badge/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5/AARenor/mf_u_presidonut_what_the_fridge_g_4_0524/reward.svg)](https://make.fun/bounty/u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5)

# Fridge complaint at 2 AM

A single Python 3.13 script for a make.fun bounty. It writes one short complaint to a text file. It uses the standard library only and does not open a network connection.

## How to run

From this directory:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`MAKEFUN_OUTPUT_DIR` names the destination folder. If that variable is unset, the script uses `OUTPUT_DIR` instead. If neither is set, it writes under `/output`. The folder is created when missing. The script prints the character count on stderr and asserts that the count is between 1 and 280 inclusive.

## What to expect in `out/entry.txt`

The file is UTF-8 with no byte-order mark. Its whole contents are the complaint. There is no trailing newline, so the last byte is the final character of that line, not `0A`.
