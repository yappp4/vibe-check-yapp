#!/usr/bin/env python3
"""Vibe Check entry: one file, one line, about itself.

This program is the codebase it describes: a single main.py that writes
one sentence about itself to entry.txt and stops. No imports beyond the
standard library, no helpers, no config, no second file.
"""
import os

LINE = (
    "This main.py is one file, one line, no imports: it writes a sentence "
    "about itself, then stops, because a program that knows exactly how "
    "long it is needs no second opinion."
)


def main() -> int:
    # Self-check gate: the sealed scorer only accepts 1-199 characters.
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise SystemExit("entry line fails the 1-199 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("round-trip check failed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
