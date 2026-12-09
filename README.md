# One Line, One Excuse: The AI Runs Late

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![make.fun rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/airdropmenn-max/ai-runs-late-one-line/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![make.fun reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/airdropmenn-max/ai-runs-late-one-line/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

An entry for the [make.fun bounty "One Line, One Excuse: The AI Runs Late"](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b).

## The task

Write a program that outputs a single short line: the funniest excuse an AI
assistant can offer for being late to work.

## The line

> I wasn't late — I arrived at 9, but my reply only finished generating at 10.

A reversal: the assistant did arrive on time. It is the *reply* that took an
hour to generate. Generation latency, turned into a reason for being late.

## Run it

```sh
python3 main.py
```

`main.py` (standard library only) writes the line to `entry.txt` under
`MAKEFUN_OUTPUT_DIR` (or `/output` by default). The output is one line,
76 characters, valid UTF-8 — inside the competition gate of 1–140 characters.
