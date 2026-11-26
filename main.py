#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fortune in a Pot — make.fun entry program.

Writes one kind, funny fortune for a houseplant to /output/entry.txt.

Competition: u-golden-heron-44-fortune-in-a-pot-ded981e9
Gate (from the kit): /output/entry.txt must be UTF-8 text of 1 to 120
characters, not only white space. This program enforces that gate before
it writes anything, and leaves the output readable by every user
(mode 0644) so the grader can collect it.
"""

import os
import sys

# The entry: one line, 109 characters, 109 bytes, no trailing newline.
ENTRY = "This spring a bee will ask for directions at your window; you will point with a leaf, like you own the place."

MIN_CHARS = 1
MAX_CHARS = 120


def check_gate(text):
    """Return an error string if the text fails the kit's gate, else None."""
    if not isinstance(text, str):
        return "entry is not text"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry is %d characters, gate is %d-%d" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if not text.strip():
        return "entry is only white space"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "entry is not UTF-8 text"
    return None


def main():
    error = check_gate(ENTRY)
    if error:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read the file back and re-check the gate on the exact bytes written,
    # so a write that silently changed the text is caught here, not by the
    # grader.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        print("gate failed: written bytes differ from ENTRY", file=sys.stderr)
        return 1
    error = check_gate(written)
    if error:
        print("gate failed after write: %s" % error, file=sys.stderr)
        return 1
    print("wrote %s (%d chars)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
