# transcripts/

This directory is where the transcript bundle for submission goes.

**Do not fabricate transcript files.** make.fun requires the transcripts of the real AI coding-agent sessions that built this entry; an entry without them is not valid and takes no prize. The bundle is produced at submit time from the recorded sessions, e.g. with the kit CLI:

```sh
node <kit>/cli/makefun.mjs bundle --repo <your repository> --system-prompt <file> --effort <level> --out transcripts.tar.gz
node <kit>/cli/makefun.mjs check --kit <kit> --repo <your repository> --transcripts transcripts.tar.gz
```

Then submit with `--bundle transcripts.tar.gz` (see `SUBMIT_STEPS.md`).

Note the transcript gate (from the kit's RULES.txt): transcripts must account for at least 30% of the counted lines, the entrypoint must have at least one authored line, at least 5 assistant turns, and at least 2 file writes that produced the entrypoint's final content — so the entrypoint must be written and revised inside recorded agent sessions, not copied in afterwards.
