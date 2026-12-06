#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins -- entry program.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt (or $ENTRY_OUTPUT_DIR/entry.txt when set for
local testing).

The roast aims at the hype itself through one sharp turn: the
"autonomous" agent that only works unsupervised while somebody
watches it every second. No named person or company, no recycled
chatbot gag, no setup that needs a second line to pay off.

Before anything is written, the line is validated against every
rule the gate checks plus the shape the brief demands: non-empty,
at most 160 characters, exactly one sentence, one line, no stray
control characters, and no leading or trailing whitespace.
"""

import os
import sys

ROAST = (
    "The AI agent era: software that finally works unsupervised, "
    "as long as you supervise it constantly."
)

MAX_CHARS = 160
TERMINATORS = ".!?"


def _count_sentences(text):
    """Number of sentence-ending marks in the text."""
    return sum(1 for ch in text if ch in TERMINATORS)


def is_single_sentence(text):
    """True when text is exactly one sentence, ending on its mark."""
    stripped = text.strip()
    return bool(stripped) and (
        _count_sentences(stripped) == 1 and stripped[-1] in TERMINATORS
    )


def validate(text):
    """Raise ValueError unless the roast meets every competition rule."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("roast line is empty or not text")
    if text != text.strip():
        raise ValueError("roast line has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "roast line is %d characters, over the %d cap"
            % (len(text), MAX_CHARS)
        )
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("roast line holds a control character")
    if "\n" in text or "\r" in text:
        raise ValueError("roast line must be a single line")
    if not is_single_sentence(text):
        raise ValueError("roast line is not exactly one sentence")
    return text


def main():
    line = validate(ROAST)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print("wrote %d characters to %s" % (len(line), path))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
