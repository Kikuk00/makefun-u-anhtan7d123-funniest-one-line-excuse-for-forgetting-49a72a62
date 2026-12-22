#!/usr/bin/env python3
"""Funniest one-line excuse for forgetting to reply. Stdlib only.

Drafted 15 candidates (Duolingo owl, Oscar Wilde subway, unsent
'on my way', cat-on-phone/IRS, Mom's curtain album, CVS/Linda, ...).
Winner: the Duolingo line -- specific time, day, verb count and streak,
two comma beats, punchline last ('forget in two languages').
Runner-up: the Oscar Wilde / Brooklyn subway line (171 chars).
"""
import os
import sys

LINE = (
    "I meant to reply after a Duolingo lesson at 7:30 on Tuesday, "
    "but the owl guilt-tripped me through 38 Spanish verbs, "
    "a 212-day streak, and I emerged fluent enough to forget in two languages."
)


def main() -> None:
    # Gate: 1-200 chars, one sentence (single terminal period).
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
