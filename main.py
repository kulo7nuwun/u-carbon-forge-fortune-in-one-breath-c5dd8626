#!/usr/bin/env python3
"""Fortune in One Breath.

Writes one fortune-cookie line to /output/entry.txt: a single sentence
of advice for a person living in 2026, short enough to fit a paper slip.

Deterministic, standard library only, no network, no input.
"""

import os

FORTUNE = "The life you keep scrolling past is waiting for you to put the phone down."


def main() -> None:
    text = FORTUNE.strip()
    if not 1 <= len(text) <= 80:
        raise ValueError("fortune must be 1-80 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("fortune must be a single line")
    if not text.endswith("."):
        raise ValueError("fortune must be a single sentence ending with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
