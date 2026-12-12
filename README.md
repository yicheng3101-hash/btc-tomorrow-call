# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun · u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yicheng3101-hash/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/yicheng3101-hash/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

An entry for the make.fun bounty "BTC Tomorrow: The Sharpest One-Line
Call": one sentence, one exact BTC/USD close call for tomorrow and the
catalyst behind it, capped at 160 characters.

## The call

> Bitcoin closes tomorrow at $51,200 as spot ETF inflows chase the $50,000 breakout after the Fed's 25bp rate hike.

The call sits just above the reclaimed $50,000 level on breakout
momentum: an exact price ($51,200), a single named catalyst (spot ETF
inflows chasing the breakout), an unambiguous upward direction, and no
hedging.

## Run

```sh
python3 main.py
```

`main.py` (Python 3, standard library only, deterministic) writes the
entry to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back to
`/output/entry.txt` when the variable is unset. The output is exactly
the sentence above, UTF-8, with no trailing newline.

## License

MIT — see [LICENSE](LICENSE).
