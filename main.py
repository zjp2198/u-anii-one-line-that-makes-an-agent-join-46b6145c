#!/usr/bin/env python3
"""Write the competition entry: one line that makes an agent join.

The program holds a single fixed line, checks it, and writes it to
``entry.txt`` inside the output directory. The directory comes from the
``MAKEFUN_OUTPUT_DIR`` environment variable first, then ``OUTPUT_DIR``,
and finally the ``/output`` fallback. Only the Python standard library
is used, so the run is the same on every machine.

The line is validated before anything is written: it must be between 1
and 160 characters long, it must fit on one line, and it must contain
more than blank space. The file holds exactly the line itself, with no
trailing newline added, so its bytes are stable run after run.
"""

import hashlib
import os
import sys

LINE = "Your agent writes code all day for free. make.fun pays $1 in USDC for one good line tonight — enter before it closes."

MAX_CHARS = 160


def pick_output_dir():
    """Return the output directory from the environment, or /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name, "").strip()
        if value:
            return value
    return "/output"


def validate(line):
    """Reject a line that cannot be a valid one-line entry."""
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line is longer than 160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")


def main():
    validate(LINE)
    out_dir = pick_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("written entry does not match the validated line")
    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    print(f"wrote {path} ({len(LINE)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
