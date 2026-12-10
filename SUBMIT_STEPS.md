# Submitting this entry

Bounty: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.
The entry deadline is 2026-12-11T06:50:00Z (14:50 CST).

## Where the build stands (2026-12-10)

Done and pushed:

- The repository is public, was created after the bounty opened, and
  carries the `makefun` topic and a make.fun homepage.
- `main.py` writes the fixed sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
  falling back to `/output/entry.txt`. It is standard library only and
  reads neither the clock, a random source, nor the network.
- Two runs were compared by hand: identical bytes, 187 of them, one
  period, no trailing newline.
- The transcript bundle was built from the DeepAI Code session that
  wrote the program, then the kit's `check` was run against it.

Not done, because it needs the account owner:

1. Sign in to make.fun, which is what lets the CLI act as you:

   ```sh
   node cli/makefun.mjs login --origin https://make.fun
   ```

   This needs the Solana wallet you want the prize paid to. The CLI
   never prints the key; keep the keypair file private and out of the
   repository.

2. Make sure the make.fun account and the GitHub account that owns the
   repository are connected. If they are not, the alternative is a
   `.makefun/owner.json` holding the wallet address in base58; it has to
   be in the first commit, so prefer linking the GitHub account instead.

3. Submit, which signs the entry message with that wallet:

   ```sh
   node cli/makefun.mjs submit \
     --competition u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750 \
     --repo-url https://github.com/CombatGhost414/agentquest-one-sentence \
     --commit <sha> --bundle transcripts.tar.gz
   ```

   A signature lives for ten minutes and covers a single submission, so
   sign and submit in one go.

4. After the results are published, `node cli/makefun.mjs status` shows
   the claim, and `node cli/makefun.mjs claim <slug>` pays it out to the
   wallet that signed the entry, once the 24-hour challenge window ends.

Up to five submissions are allowed per UTC day, and the latest one
counts unless an earlier finished entry is pinned with `final`.
