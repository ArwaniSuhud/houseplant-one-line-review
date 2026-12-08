#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

Writes the review to /output/entry.txt (1-199 chars, one line).
"""

import os

ENTRY = (
    "Lovely conversationalist, catastrophic hydrologist \u2014 "
    "he tells me all his problems and hasn't watered me since October."
)


def main() -> None:
    # Collapse any accidental double spaces so the line stays tight.
    text = " ".join(ENTRY.split())
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"Wrote {len(text)} chars to {path}: {text}")


if __name__ == "__main__":
    main()
