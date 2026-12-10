#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story.

Writes a single-sentence developer horror story to entry.txt.
Stdlib only, deterministic: the same sentence on every run.
"""

import os

SENTENCE = (
    "Friday, 6pm: I deployed, ran rm -rf in the wrong folder, "
    "and discovered our only backup was a screenshot of the database "
    "schema \u2014 taken by the intern who quit yesterday."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
