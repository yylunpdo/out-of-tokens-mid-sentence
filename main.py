#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence - entry 274.

Writes a single funny one-line error message (<=140 chars) to /output/entry.txt.
Pure stdlib, deterministic: the same line every run.
The joke: the error message itself gets cut off mid-word, like the sentence it mourns.
"""
import os

LINE = "Error: token budget exceeded. Your sentence has been evicted mid-word for non-paym—"
MIN_LEN = 1
MAX_LEN = 140


def validate(line: str) -> None:
    assert MIN_LEN <= len(line) <= MAX_LEN, f"line length {len(line)} out of range"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
