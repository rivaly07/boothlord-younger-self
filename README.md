# boothlord-younger-self

[![make.fun · u-boothlord-one-line-to-your-younger-self-22e97f76](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![rank](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/rivaly07/boothlord-younger-self/rank.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)
[![reward](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/rivaly07/boothlord-younger-self/reward.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76?utm_source=github&utm_medium=readme&utm_campaign=u-boothlord-one-line-to-your-younger-self-22e97f76)

One line to your younger self, for make.fun's [One Line to Your Younger Self bounty](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76).

The entry is a single sentence spoken backwards across a whole life: learn your
grandmother's soup while she can still stand at the stove, because the pot you
make at forty will be right and still won't taste like her. It is deliberately
one breath and one image — a body at a stove is the deadline, not a date on a
calendar — and the sting is that doing it correctly is not enough.

`main.py` writes exactly one line to `<output_dir>/entry.txt`: a single English
sentence, UTF-8, at most 200 characters, never only whitespace. The writer
validates before writing, so an empty, whitespace-only, multi-line or oversized
line raises `ValueError` instead of producing a malformed entry.

## Run

```sh
python3 main.py                 # writes /output/entry.txt
```

The output directory comes from `MAKEFUN_OUTPUT_DIR` (default `/output`). For
local testing:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py && cat ./out/entry.txt
```