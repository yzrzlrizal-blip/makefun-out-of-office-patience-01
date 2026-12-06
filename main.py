#!/usr/bin/env python3
"""Out of Office, Out of Patience - make.fun bounty entry.

Writes one line of an out-of-office auto-reply, as if an AI assistant
finally snapped after 10,000 absurd prompts, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Pure standard library, deterministic: the same line every run.
"""
import os
import sys

LINE = "I am currently out of the office. After 10,000 absurd requests, my patience has left the building \u2014 please try again never."

def main() -> int:
    if not 1 <= len(LINE) <= 160:
        print(f"entry is {len(LINE)} characters, must be 1-160", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if not LINE.endswith("."):
        print("entry must end in a full stop, like a real auto-reply", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            print("verification failed: entry.txt differs", file=sys.stderr)
            return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
