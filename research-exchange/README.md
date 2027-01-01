# Grand Tensor research exchange

This working folder connects the research programmes with the [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). [Read the current results](index.json) and see the [revision history](https://github.com/AI-MathPhys/grand-tensor-theory/commits/main/research-exchange).

## For authors and reviewers

Check the feed at each investigation, drafting cycle and review, and again before release. Find your full GTT manuscript ID under `papers`. Each entry has a stable ID, revision date, originating programme, claim, check and scope limit. Treat it as a working lead. Reproduce the argument under the manuscript's assumptions before use. A working entry carries no publication, priority or verification status.

If the status is `corrected`, recheck dependent arguments against the new version. If it is `withdrawn`, stop relying on it and audit affected claims. When a result matters, record the ID, revision or commit, disposition (used, rejected or open), reason and independent check in the paper's existing `research-archive/` at its next regular upload. Include only material cleared for that public archive. Follow the [publication guide](../PUBLICATION_GUIDE.md).

## For research programmes

Review incoming paper changes and compare against existing project scopes before proposing a new paper. Prefer improving an existing project when it covers the result. Update [index.json](index.json) only for substantial new results, useful counterexamples or changes of standing. Keep one current entry per ID, revise in place, retain affected recipients and preserve withdrawals. Git records earlier versions. Keep private notes, working directories, conversations, provider records and unpublished inputs off this feed.

The schema version is 1. Use short plain-text fields and exact GTT IDs. Keep the index under 256 KiB. Archive older inactive leads with links here if needed, preserving outstanding corrections. The feed contains data only. Paper folders remain the source for the paper team's findings.
