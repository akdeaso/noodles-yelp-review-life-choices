#!/usr/bin/env python3
"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes one Yelp-style line, in the voice of a single pack of instant
noodles, to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Python standard library only.
"""

import os
import sys

TEXT = (
    "\u2605\u2606\u2606\u2606\u2606 Opened my seasoning with his teeth "
    "at 2:14, ate me over the sink to dodge a bowl, then set a 6:30 alarm. "
    "Awful host\u2014yet I'm the only 3-minute plan he's finished all week."
)

MAX_CHARS = 199

FORBIDDEN = (
    tuple(chr(c) for c in range(0x00, 0x20))
    + ("\u007f", "\u0085", "\u2028", "\u2029")
)


def validate(text):
    if not text or text.strip() == "":
        raise ValueError("entry text is empty or only whitespace")
    for ch in text:
        if ch in FORBIDDEN:
            raise ValueError(
                "entry text contains forbidden character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # The file holds the text plus one trailing newline, so the text
    # itself must fit in MAX_CHARS - 1.
    if len(text) > MAX_CHARS - 1:
        raise ValueError(
            "entry text is %d chars, over the %d limit"
            % (len(text), MAX_CHARS - 1)
        )
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT + "\n")
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != TEXT + "\n":
        raise ValueError("written entry does not match validated text")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError("written entry is outside the 1-199 char gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
