# transcripts/

The submission bundle goes here: `transcripts.tar.gz`, built by the kit
from the session log of the agent that wrote this entry.

That agent was DeepAI Code. Its log is not the pi store the kit looks in
by default; this build writes a Zstandard-compressed JSONL file under
`%USERPROFILE%\.deepai-code\userdata\deepai\dsh\sessions\<project>\
<session-id>\session.v4.jsonl.zstd`. Discovery matched no project, so
the file has to be handed to the kit by name:

```sh
node cli/makefun.mjs bundle --repo <repository> --out transcripts.tar.gz \
  --session <the session.v4.jsonl.zstd> \
  --harness-version 0.3.58 --effort high \
  --gap 'in-process-mcp:deepai_code="the harness runs it in-process"'
```

The log names the provider and the model itself (`deepai`,
`deepseek-v4.1-flash`), which is why those two are not passed. The
`deepai_code` server ships inside DeepAI Code and has no URL or launch
command of ours, so it is declared as a gap rather than as a server the
kit could resolve.

Never write a transcript by hand: the bundle is the harness's own log,
only redacted by the kit. The gate wants the recorded session to account
for at least 30% of the counted lines, one authored line in the
entrypoint, five assistant turns and two writes that touch the final
`main.py`, so the program has to be written and revised inside the
session, not dropped in afterwards.
