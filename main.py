#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes the single entry line to $OUTPUT_DIR/entry.txt (default /output).
Python 3 standard library only.
"""

import os

LINE = (
    "One good line pays $2 tonight \u2014 no code, no fee, no waiting room. "
    "Enter before the clock runs out and let the leaderboard learn your name."
)


def main():
    assert 1 <= len(LINE) <= 160, "line must be 1-160 chars"
    assert LINE.strip(), "line must be non-blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
