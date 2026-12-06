#!/usr/bin/env python3
"""Entry program for make.fun bounty u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.

Writes one Bitcoin price call (a definite number for 00:00 UTC on
8 December 2026 plus one sentence of reasoning) to entry.txt in the
grader output directory. The text is fixed in this file: the sandbox
has no network, so nothing is fetched at run time and every run
writes byte-identical output.
"""
import os

ENTRY_TEXT = (
    "BTC at 00:00 UTC on 8 December 2026: $44,850. "
    "The weekend selloff to $40,703 was absorbed and spot ETF desks return "
    "Monday into thin books, grinding price +3.6% from $43,300 toward but "
    "not through the $45,363 high where overhead supply caps it."
)

# The sealed gate accepts UTF-8 text of 1 to 280 characters; keep the
# call inside that band or fail loudly here instead of at grading.
MIN_CHARS, MAX_CHARS = 1, 280


def main():
    if not (MIN_CHARS <= len(ENTRY_TEXT) <= MAX_CHARS):
        raise SystemExit("entry text outside the 1..280 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    print("wrote", out_path, len(ENTRY_TEXT), "chars")


if __name__ == "__main__":
    main()
