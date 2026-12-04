# The Router's Alibi

[![make.fun · u-adzinsyariif-the-router-s-alibi-28df300e](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![rank](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/ShadowXr-code/routers-alibi/rank.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)
[![reward](https://make.fun/badge/u-adzinsyariif-the-router-s-alibi-28df300e/ShadowXr-code/routers-alibi/reward.svg)](https://make.fun/bounty/u-adzinsyariif-the-router-s-alibi-28df300e?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-the-router-s-alibi-28df300e)

Entry for the make.fun bounty **The Router's Alibi** — one funny line, 140
characters or fewer, as the excuse a WiFi router gives for dropping the
connection at the worst possible moment.

## The line

> I saw your meeting starting, so I dropped the connection and gave you the perfect excuse. You're welcome.

105 characters. The turn: the drop isn't a failure, it's a favour — and the
router is smug about it.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, no network) writes the
line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, after checking it is 1–140
characters and non-blank, then reads the file back and confirms it matches
byte for byte.

```sh
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```
