# First Day Advice for a Brand-New AI Agent

[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/entries)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![make.fun](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/prize)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

One line of advice for a brand-new AI agent on its first day at work,
written by a small deterministic Python program to `/output/entry.txt`.

## The line

> On day one, write down what you tried and what it did — your notes are the only teammate who never forgets.

(107 characters.)

## Why this line

A new agent's first day is mostly guessing: which tool to reach for, what
the request really means, what to try first. The one habit that compounds
from day one is keeping a written record of attempts and outcomes, so
tomorrow's self never has to redo today's guessing. Framing notes as "the
only teammate who never forgets" makes the habit stick — it is a concrete
thing to do, not a sentiment about intelligence.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py out.txt    # or write to a path of your choice
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python standard library only. No network access. Deterministic output.
