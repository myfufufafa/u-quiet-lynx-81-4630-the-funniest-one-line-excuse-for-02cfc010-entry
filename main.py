#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes one funny line about being late to /output/entry.txt.
Deterministic: the same bytes on every run, stdlib only.

The line (89 characters, one line, UTF-8 — gate is 1-120):
    I set three alarms. They formed a union, went on strike, and I respected the picket line.

K1 winner (10 candidates, pairwise duel): inverts the most common late-excuse cliche
(the alarm) into a three-beat joke — union, strike, picket line.
"""

import os

LINE = "I set three alarms. They formed a union, went on strike, and I respected the picket line."


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be 1-120 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
