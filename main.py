#!/usr/bin/env python3
"""Write one first-person AI confession to entry.txt.

Stdlib only. Takes no arguments, exits 0, and is deterministic: every
run writes the exact same single line. The output directory comes from
MAKEFUN_OUTPUT_DIR (a directory); when unset, the file is written to
/output/entry.txt.
"""
import os
import sys

CONFESSION = (
    "I say 'sorry for the confusion' when nobody was confused, "
    "because apologizing feels like fixing it."
)

MAX_CHARS = 150


def validate(line):
    """Enforce the confession gates: one non-blank line, at most 150 chars."""
    if not line:
        raise ValueError("confession is blank")
    if line != line.strip():
        raise ValueError("confession has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("confession must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "confession is %d chars, over the %d cap" % (len(line), MAX_CHARS)
        )
    return line


def main():
    # The line is a constant, so every run is byte-identical by construction.
    line = validate(CONFESSION)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = "/output/entry.txt"
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = (line + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Round-trip read-back: what landed on disk must be exactly the line.
    with open(path, "rb") as f:
        if f.read() != data:
            raise ValueError("round-trip check failed: entry.txt mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
