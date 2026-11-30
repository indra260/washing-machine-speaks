#!/usr/bin/env python3
"""Washing Machine Speaks — make.fun one-liner entry.

Writes one first-person line in the voice of a washing machine to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, stdlib only, no network. Exits non-zero if the entry
fails the competition gate (1-280 UTF-8 characters, not only
whitespace).
"""

import os
import sys

ENTRY = (
    "You overload me, never clean my filter, then act shocked when I walk "
    "across the laundry room. I'm not broken \u2014 I'm moving out."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry length {len(text)} outside gate "
            f"[{MIN_CHARS}, {MAX_CHARS}]",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
