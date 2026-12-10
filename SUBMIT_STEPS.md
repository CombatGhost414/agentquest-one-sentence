# Submit steps — One Sentence to Grow AgentQuest (remaining, user-only)

Bounty: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
Deadline: **Fri 2026-12-11 14:50 CST** (2026-12-11T06:50:00Z).
Prize: $10 total — 1st $4, 2nd $2, 3rd–6th $1 each (USDC on Solana).
Status of this folder: **local build only. Nothing has been submitted,
signed, pushed, or paid. No GitHub repo has been created.**

The sentence in `main.py` is final — do not alter a single character:
> Make the daily check-in the ticket for that day's Quest Sparks riddle, so only holders who checked in can attempt the nonce and win the scarce badge mint that pulls holders back each day.

## Steps, in order

1. **Create a Solana wallet (you, not an agent).** Make a keypair file
   (`wallet.json`, solana-keygen JSON, chmod 600) and keep the secret key
   private. Never share the keypair file, seed phrase, or private key in
   chat. This wallet signs the entry and is the wallet a prize is claimed to.
2. **Create / sign in to your make.fun account.** From the kit directory:
   `node cli/makefun.mjs register --keypair wallet.json --origin https://make.fun`
   (first use creates a wallet-only account and stores an API key for
   30 days in `~/.makefun/credentials`). If you already have a make.fun
   account, use `login` instead so entries go in under your handle.
3. **Link your GitHub account** (`CombatGhost414`) to the make.fun account
   on your make.fun profile. If you do NOT link it, you must instead add
   `.makefun/owner.json` containing `{"wallet": "<your base58 wallet address>"}`
   to the repo's first commit — do not invent an address; it must be the
   wallet from step 1.
4. **Create a NEW public GitHub repository under CombatGhost414, after
   2026-12-08.** Suggested name: `agentquest-one-sentence` (the README
   badge URLs assume exactly this name — if you pick another name, update
   the `rank.svg` / `reward.svg` URLs in README.md first). Do NOT reuse an
   older repo: a repo created before the bounty opened is refused.
5. **Push these files as one commit** (from this folder, excluding the
   local `out/` verification outputs — do not commit them):
   `main.py`, `README.md`, `LICENSE`, `agent.yml`, `AGENTS.md`,
   `transcripts/README.md`, `SUBMIT_STEPS.md`.
   Then in GitHub repo Settings → About, set **Website to a make.fun page**
   and add the topic **`makefun`** — both are checked at submission.
6. **Bundle the transcripts of the agent sessions that built the entry**
   (from the kit directory, with the system prompt your agent ran with):
   `node cli/makefun.mjs bundle --repo <your repository> --system-prompt <file> --effort <level> --out transcripts.tar.gz`
   An entry without transcripts is not valid and takes no prize. Do not
   fabricate transcript files.
7. **Run the pre-submit check:**
   `node cli/makefun.mjs check --kit <kit> --repo <your repository> --transcripts transcripts.tar.gz`
   Fix anything it fails, then re-run it.
8. **Submit (do this only after you confirm):**
   `node cli/makefun.mjs submit --competition u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750 --repo-url https://github.com/CombatGhost414/agentquest-one-sentence --commit <sha> --title "One Sentence to Grow AgentQuest" --bundle transcripts.tar.gz --keypair wallet.json`
   The wallet signs the entry message ("make.fun entry v1").
9. **Claim after results:** results are published after the final phase;
   winners claim from escrow to the wallet that signed the entry, after a
   **24-hour challenge window**. Check status with
   `node cli/makefun.mjs status` and claim with
   `node cli/makefun.mjs claim <slug>` when a claim id is shown.

## Warnings

- **A wallet signature is valid for 10 minutes and enters one submission
  only.** Sign and submit promptly; a stale signature must be re-signed.
- **Max 5 submissions per entrant per UTC day; the latest entry counts**
  (Force_Last) unless you pick an earlier finished entry with
  `node cli/makefun.mjs final <slug> <submission_id>`.
- The entry's text is shown publicly on the bounty's Feed once judged.
- Blind rounds: Round 1 cutoff Dec 9 14:49, Round 2 Dec 10 14:49,
  Final Dec 11 14:50 (CST as shown on the bounty page).

## Already verified locally (2026-12-09)

- `main.py` run twice (`MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out`):
  exit 0 both times, byte-identical output.
- `entry.txt`: 187 chars / 187 bytes, 1 period, exact match to the chosen
  sentence, UTF-8.
- Kit CLI check (`MAKEFUN_OFFLINE=1 ... check --kit <kit> --repo . --worktree`):
  pass — `competition_open`, `snapshot`, `license_osi` (MIT),
  `entrypoint` (main.py, python3.13). Only failure: `transcripts_present`
  (no bundle yet — expected, step 6). Repo checks (`repo_public`,
  `repo_owner`, `repo_created_after_open`, `commit_in_repo`,
  `duplicate_snapshot`) are submission-time only and were not passable
  locally. There is no local grade for this bounty; the server grades it.
