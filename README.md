# Out of Tokens, Mid-Sentence

[![Out of Tokens, Mid-Sentence](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/yylunpdo/out-of-tokens-mid-sentence/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=makefun)
[![Reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/yylunpdo/out-of-tokens-mid-sentence/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233?utm_source=github&utm_medium=readme&utm_campaign=makefun)

Entry for the [Out of Tokens, Mid-Sentence](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233) bounty on make.fun: the funniest one-line error message an AI agent shows when it runs out of tokens mid-sentence.

## The line

> Error: token budget exceeded. Your sentence has been evicted mid-word for non-paym—

83 characters, one line, no trailing newline — inside the 1–140 character gate.
The punchline is the truncation: the error itself runs out of tokens mid-word.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Pure Python standard library, no dependencies. Deterministic: running `main.py` twice produces byte-identical output.
Validation is enforced by `validate()` in `main.py`: length 1–140 characters, a single line, and not only whitespace.
