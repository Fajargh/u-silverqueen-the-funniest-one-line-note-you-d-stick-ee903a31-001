#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one short bathroom-mirror note to /output/entry.txt.
The note is the kind left for a partner to find half-asleep,
toothbrush still in hand: point out the toothpaste, admit the
meeting is beyond saving, and have the coffee already made.
"""

import os

ENTRY = (
    "Morning! Toothpaste on your chin, meeting at nine \u2014 "
    "I could only fix one, so coffee's ready. Love you."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
