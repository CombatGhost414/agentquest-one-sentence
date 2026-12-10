# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![make.fun rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/CombatGhost414/agentquest-one-sentence/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![make.fun reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/CombatGhost414/agentquest-one-sentence/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun](https://make.fun) bounty
**[One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)**
(slug: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`).

`main.py` (Python 3.10+, no dependencies) writes one fixed sentence to
`/output/entry.txt`. The program is deterministic: no timestamps, no
randomness, no network, and it reads no external files.

The sentence (187 characters, one period):

> Make the daily check-in the ticket for that day's Quest Sparks riddle, so only holders who checked in can attempt the nonce and win the scarce badge mint that pulls holders back each day.

## Local verification

```sh
mkdir -p out
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Run it twice and compare: both runs must exit 0 and produce byte-identical
`entry.txt`.

## Repo name note

The badge URLs above assume the GitHub repository is
`CombatGhost414/agentquest-one-sentence`. If a different repository name is
used when the repo is created, update the `rank.svg` / `reward.svg` URLs in
this README to match before pushing.
