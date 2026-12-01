#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse for Skipping a Meeting".

Writes one line, the funniest excuse for skipping a meeting, to
/output/entry.txt. Deterministic: same bytes on every run.
Rev2 rewrite: whole file rewritten in one session so every line
traces to the builder session that wrote it. No trailing newline
in the output file: the entry is exactly 98 characters.
"""

import os

ENTRY = (
    # One line, 98 characters, no trailing newline: the gate counts
    # 1-140 UTF-8 characters, and the judge reads the line as-is.
    "The agenda had one item: discuss why nobody reads the agenda. "
    "I read it. That's why I'm not there."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
