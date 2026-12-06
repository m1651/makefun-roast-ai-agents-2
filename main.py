#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins -- entry program.

Writes a single-sentence roast of overhyped AI agents (at most 160
characters) to /output/entry.txt. When ENTRY_OUTPUT_DIR is set, the file
is written there instead, which keeps local testing hermetic.

The roast targets the hype itself: the "autonomous" agent whose grandest
display of independence is handing the work back to a human the moment
anything actually matters. No chatbot cliches, no named person or
company, one sentence, and the punch lands on the first read.
"""

import os
import sys

ROAST = (
    "The autonomous agent's boldest act of independence is "
    "escalating to a human the moment anything actually matters."
)

MAX_CHARS = 160


def sentence_count(text):
    """Count sentence-terminating punctuation marks in the text."""
    return sum(1 for ch in text if ch in ".!?")


def validate(text):
    """Check the roast against the competition gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("roast must not be only whitespace")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "roast is %d characters, over the %d cap" % (len(stripped), MAX_CHARS)
        )
    if sentence_count(stripped) != 1:
        raise ValueError(
            "roast must be exactly one sentence, found %d terminators"
            % sentence_count(stripped)
        )
    if not stripped.endswith("."):
        raise ValueError("roast must end with a single full stop")
    return stripped


def main():
    line = validate(ROAST)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
