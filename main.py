#!/usr/bin/env python3
"""Locked out in pyjamas: one excuse for the missed 9 AM call.

The line is a complete, sendable apology in a single sentence:
a mundane 8:58 recycling run, a whole call spent locked out,
and the pyjamas-and-slippers picture as the final beat.
Writes it to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Standard library only,
no network, deterministic: every run writes identical bytes.
"""

import os

LINE = (
    "Sorry, taking the recycling out at 8:58 locked me out "
    "for the whole call, in pyjamas and slippers."
)


def main():
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(LINE) <= 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
