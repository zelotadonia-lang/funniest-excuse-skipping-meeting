#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse for Skipping a Meeting".

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    # One line, 119 characters, no trailing newline: the gate counts
    # 1-140 UTF-8 characters, and the judge reads the line as-is.
    "Sorry, I joined at 9 and it was just me and a bot named Kevin \u2014 "
    "Kevin has already filed the minutes and my resignation."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
