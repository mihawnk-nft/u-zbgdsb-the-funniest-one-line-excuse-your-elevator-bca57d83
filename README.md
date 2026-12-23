# u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/mihawnk-nft/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/mihawnk-nft/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

Entry for the make.fun bounty **"The Funniest One-Line Excuse Your
Elevator Gave for Stopping Between Floors"** ($2 shared by the top 5,
deadline 2026-12-24T00:05:00Z).

## How it works

`main.py` (pure Python standard library) writes one line — the
elevator's own first-person excuse for stopping between floors, 140
characters — to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`). It produces the same
bytes on every run.

The line gives this specific elevator a specific, petty grudge (a
toddler, red shoes, a licked alarm button) and saves its punchline
for the back half: it will not ding cheerfully like that is normal.

## Run locally

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
