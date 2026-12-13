#!/usr/bin/env python3
"""Entry v3: a game character's one-line Yelp review of its player.

The review is a single line, capped at 199 characters. The program
validates that shape, then writes the line to the path named by the
ENTRY_OUTPUT environment variable (falling back to /output/entry.txt).
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "Five stars for enthusiasm, one star overall: he loots every barrel "
    "in a burning village. The orphans can wait; the cheese cannot."
)
MAX_CHARS = 199
DEFAULT_OUTPUT = "/output/entry.txt"


def check_review(text):
    """Raise ValueError unless text is one non-empty line within the cap."""
    if not text.strip():
        raise ValueError("review must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"review is {len(text)} chars, over the {MAX_CHARS}-char cap"
        )


def main():
    check_review(REVIEW)
    destination = Path(os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT)
    if destination.is_dir():
        raise SystemExit(f"ENTRY_OUTPUT points at a directory: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(REVIEW + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
