# AGENTS.md — One Sentence to Grow AgentQuest

## Task

Build the entry for make.fun bounty
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
("One Sentence to Grow AgentQuest").

## The deliverable

`main.py` at the repository root writes exactly one fixed sentence to
`/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, for local runs).

The sentence must not be altered by a single character:

> Make the daily check-in the ticket for that day's Quest Sparks riddle, so only holders who checked in can attempt the nonce and win the scarce badge mint that pulls holders back each day.

It is 187 characters, one period, UTF-8. The gate requires
`/output/entry.txt` to be UTF-8 text of 1–240 characters, not only
whitespace.

## Constraints

- Deterministic: no timestamps, no randomness, no network.
- No external files read; no secrets; no environment secrets.
- Python 3.10+ only, standard library only.
- The repository must be created on GitHub after the bounty opened
  (2026-12-08). Do not reuse an older repository.
- Do not submit, sign, or push anything without the owner's explicit
  confirmation. Submitting requires the owner's make.fun account and
  linked Solana wallet, which are not part of this local build.
