#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent on its first day
at work to /output/entry.txt (or the path given as an argument).

Python standard library only. No network access. Deterministic.
"""

import os
import sys

# One line of advice for a brand-new AI agent on its first day.
ADVICE = (
    "On day one, write down what you tried and what it did "
    "\u2014 your notes are the only teammate who never forgets."
)


def main(argv):
    if len(argv) > 1:
        out_path = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ADVICE + "\n")

    print(f"Wrote {len(ADVICE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
