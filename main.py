#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

Writes a single original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
at most 280 characters, a single line.
"""

import os

ENTRY = (
    "The AI promised to replace my job, then spent three hours "
    "asking me to prove I'm not a robot."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
