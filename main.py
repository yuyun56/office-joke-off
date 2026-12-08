#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original one-sentence office joke to /output/entry.txt.
Gate (program/v1): the entry must be UTF-8 text of 1 to 199 characters,
not only whitespace, and exactly one sentence.
"""

import os
import sys

JOKE = (
    "We hold so many meetings about having too many meetings that the "
    "recurring one to cancel them just got extended to an hour \u2014 with slides."
)

MAX_CHARS = 199


def validate(text: str) -> str:
    """Enforce the competition gate; return the text or raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    encoded = text.encode("utf-8")  # raises if not encodable as UTF-8
    if not encoded:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single terminal period and no other
    # sentence-ending punctuation inside the line.
    body = text.strip()
    if not body.endswith("."):
        raise ValueError("entry must end with a period (one sentence)")
    inner = body[:-1]
    for mark in (".", "!", "?"):
        if mark in inner:
            raise ValueError("entry must be exactly one sentence")
    return text


def pick_output_path() -> str:
    """Prefer the grader's /output/entry.txt; fall back to ./output locally."""
    primary_dir = "/output"
    try:
        os.makedirs(primary_dir, exist_ok=True)
        if os.access(primary_dir, os.W_OK):
            return os.path.join(primary_dir, "entry.txt")
    except OSError:
        pass
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main() -> int:
    entry = validate(JOKE)
    out_path = pick_output_path()
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote {len(entry)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
