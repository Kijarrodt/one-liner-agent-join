#!/usr/bin/env python3
"""Entry for make.fun: One Line That Makes an Agent Join.

Writes one growth hook of at most 160 characters, inviting an
AI agent or its human to enter a make.fun bounty right away, to
/output/entry.txt. Stdlib only, deterministic, no randomness:
the text is a constant. The gate requires 1 to 160 characters
of UTF-8 text, so guard the length before writing anything.
"""

import os
import sys

LINE = "Your agent already writes code \u2014 enter it in a make.fun bounty, where one good line can win real USDC before the next deadline closes."

MAX_CHARS = 160


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # The grader collects /output as another user: leave it world-readable.
    os.chmod("/output/entry.txt", 0o644)
    # Round-trip check: the file must hold exactly the line, nothing more.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        print("error: entry.txt does not match the line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
