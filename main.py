#!/usr/bin/env python3
"""make.fun entry for "One Sentence to Grow AgentQuest".

Writes one fixed sentence to <output_dir>/entry.txt, where output_dir is
$MAKEFUN_OUTPUT_DIR when that variable is set and /output otherwise.

The program is deterministic on purpose: no clock, no randomness, no
network, and nothing read from outside its own source. Two runs produce
byte-identical output. Python 3.10+, standard library only.

The gate reads entry.txt as UTF-8 text of 1 to 240 characters, so the
sentence goes out verbatim: no trailing newline, no trimming, no
encoding surprises. The sentence is 187 characters, one period.
"""

import os
import sys

ENTRY_FILE = "entry.txt"

SENTENCE = (
    "Make the daily check-in the ticket for that day's Quest Sparks riddle, "
    "so only holders who checked in can attempt the nonce and win the scarce "
    "badge mint that pulls holders back each day."
)


def resolve_output_dir() -> str:
    """Return the directory entry.txt belongs in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output"


def main() -> int:
    """Write the sentence once and return the process exit code."""
    target_dir = resolve_output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, ENTRY_FILE)
    # newline="\n" keeps the bytes the same on Windows and POSIX alike.
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
