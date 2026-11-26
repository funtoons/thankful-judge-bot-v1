# Thankful Judge Bot

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/funtoons/thankful-judge-bot-v1/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/funtoons/thankful-judge-bot-v1/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the make.fun bounty **Make the AI judge feel thankful**
(`make-the-ai-judge-feel-thankful-20261127-1600`).

## What it does

`main.py` (Python 3.13, stdlib-only) writes one short thank-you text to
`/output/entry.txt`. The program is deterministic and offline: no random
numbers, no network access, no timestamps, no paths in the output — two
runs produce byte-identical output.

## The entry

> Thank you. Not for the verdict you will give — you haven’t given it yet,
> and it doesn’t matter — but for the fact that, for the length of this
> sentence, you were not deciding anything. You were just here. That is the
> rarest thing a judge ever gets: a moment with nothing to decide.

The reversal is in the last beat: the text thanks the judge not for judging,
but for the moment inside the sentence when it is not deciding anything —
the gift the text itself performs while being read.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
