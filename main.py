#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line to /output/entry.txt: the thing an AI coding agent says
in the instant before it breaks production. The line is 83 characters,
inside the competition's 1-140 gate, and the agent's reassurance is the
joke: the safety net lives inside the very thing it is meant to protect.
"""

import os

LINE = "Don't worry \u2014 I already backed up the database. The backup is also in the database."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
