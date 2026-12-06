#!/usr/bin/env python3
"""Vibe Check — one line naming the vibe this codebase gives off.

The program writes a single sentence to /output/entry.txt: the vibe of
its own codebase, a lone Python file that does one tiny job and leaves.
No dependencies, no network, no randomness, no input.
"""

import os
import sys

LINE = (
    "A hermit monk in a single Python file: it writes one sentence about "
    "itself into a text file, then vanishes without a test, a log line, "
    "or an apology."
)


def _validate(line):
    """Mirror the bounty gate: 1-199 chars, exactly one line, not blank.

    Returns the line's UTF-8 bytes, so main() never encodes twice.
    """
    if not isinstance(line, str):
        raise ValueError("line must be text")
    if not (1 <= len(line) <= 199):
        raise ValueError("line must be 1-199 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return line.encode("utf-8")


def main():
    data = _validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        if f.read() != data:
            raise RuntimeError("entry.txt did not round-trip byte for byte")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
