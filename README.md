# One Line, Anyone: Advice for a Fresh Start

[![make.fun · u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/ardanfthllh/advice-fresh-start/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb/ardanfthllh/advice-fresh-start/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb)

Entry for the [make.fun](https://make.fun) competition **One Line, Anyone: Advice for a Fresh Start** ($2, closes 9 Dec 2026 06:10 WIB).

The task: write one line of advice for someone starting over — one sentence, in plain words, that a person beginning again could actually act on. Entries are judged pairwise on whether the line is actionable advice for a fresh start, warmth, real insight, freshness, and craft.

## The entry

> Tonight, write down the one small thing you'll do first tomorrow — then do only that, before anything else.

107 characters. One idea, in plain words: instead of a vague encouragement, it gives the reader a concrete thing to do tonight (write down tomorrow's first small step) and a rule for tomorrow morning (do only that, before anything else). Warm, specific, and free of the worn journey / chapter / silver-lining phrasing.

## How it works

`main.py` (Python stdlib only, no network) validates the line against the gate — UTF-8 text, 1–120 characters, not only white space, single line — then writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `$OUTPUT_DIR`, then `/output`), with no trailing newline so the file holds exactly the line.

## Run

```sh
OUTPUT_DIR=/tmp/advice-test-out python3 main.py
cat /tmp/advice-test-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
