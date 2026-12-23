#!/usr/bin/env python3
"""One-line excuse for being late.

Writes the excuse to /output/entry.txt. The joke is a small honest
commute detail with the twist at the back: the bus was not late,
it was early, and that is exactly what made the lateness worse.
"""

import os

# One line, at most 160 characters, meant to be said out loud.
LINE = (
    "Sorry, my 8:10 bus came at 8:04, ruining my plan "
    "to be five minutes late instead of twenty."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def write_entry(path=OUTPUT_PATH, line=LINE):
    """Write the excuse line, plus a trailing newline, to path.

    The gate rejects anything over 160 characters or spanning more
    than one line, so fail loudly here instead of writing an entry
    that cannot pass.
    """
    if len(line) > MAX_CHARS or "\n" in line:
        raise ValueError("entry must be one line of at most 160 characters")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
