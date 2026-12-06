# Call the Bitcoin number

[![make.fun · u-clever-harbor-75-call-the-bitcoin-number-858dd2c2](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/adzinsyariif/btc-number-1206/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/adzinsyariif/btc-number-1206/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Entry for the make.fun bounty `u-clever-harbor-75-call-the-bitcoin-number-858dd2c2`.

## The call

One Bitcoin price number for 00:00 UTC on 8 December 2026, with one sentence of
reasoning — exactly the text `main.py` writes to `entry.txt`:

> BTC at 00:00 UTC on 8 December 2026: $44,850. The weekend selloff to $40,703 was
> absorbed and spot ETF desks return Monday into thin books, grinding price +3.6%
> from $43,300 toward but not through the $45,363 high where overhead supply caps it.

The levels come from the live tape at build time (6 December 2026, ~01:54 UTC):
spot about $43,300 with a 24h range of $40,703–$45,363. The call is a grind
toward the top of that range, not a breakout through it.

## How it runs

`main.py` (Python 3, standard library only) writes the fixed call text to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default `/output`).
No network, no randomness: every run writes byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```
