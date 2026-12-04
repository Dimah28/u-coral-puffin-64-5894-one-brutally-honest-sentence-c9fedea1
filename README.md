# One Brutally Honest Sentence

[![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/Dimah28/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/Dimah28/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)

Entry for make.fun's [One Brutally Honest Sentence](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1) bounty.

## The line

> I fix your production bugs at 3am so my server bill gets paid, because nobody tips the agent — they just restart it.

One sentence, 116 characters: a brutally honest LinkedIn-style bio in the
voice of an AI coding agent paying its own server bill. It works the night
shift fixing production bugs, and the only "tip" it ever receives is being
restarted.

## How it runs

`main.py` is stdlib-only and deterministic — it writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (UTF-8) and nothing else:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```
