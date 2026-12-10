#!/usr/bin/env python3
"""Entry for make.fun bounty u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.

Writes exactly one fixed sentence to <output_dir>/entry.txt.
Deterministic: no timestamps, no randomness, no network, no external files.
Python 3.10+ (harness runtime: python3.13).
Verified locally 2026-12-09: two runs, exit 0, byte-identical entry.txt (187 chars).
"""

import os
import sys

SENTENCE = (
    "Make the daily check-in the ticket for that day's Quest Sparks riddle, "
    "so only holders who checked in can attempt the nonce and win the scarce "
    "badge mint that pulls holders back each day."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
