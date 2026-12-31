# Causal quantum stopping · Research archive

[All 20 rounds](inventory.md) · [Scope assessment](scope.md) · [Claim history](CLAIMS.md) · [Experiments and checks](checks/README.md) · [Source records](INDEX.md)

This archive preserves the work behind GTT-QIN-001, including material omitted from [manuscript v2](../paper/main.pdf). The [final scientific review](../review/report.md) applies only to that version. Historical proofs, objections and forecasts carry their original assumptions and may contain errors.

## Where to start

- For a possible addition to this paper, start with [the population test from round 19](scope.md#first-choice-for-an-expanded-paper-01).
- For the resource cost over time, read [round 8](rounds/0008.md), the earlier [v1 manuscript source](earlier/v1/paper/main.tex) and [round 14](rounds/0014.md).
- For noisy memory and side information, read the [partial recovery objection](rounds/0017.md) before the [reported-noise thresholds](rounds/0020.md).
- For the editorial history, compare [the compact selection](selection.json), [the checkpoint](../checkpoint-20/README.md) and [the final corrections](../review/responses.md).

## What was recovered

The 20 saved checkpoints contain 180 proposals paired with 180 investigations. Each proposal and investigation matched a returned scientific response. The graph files preserve 526 entries under 176 labels across those rounds. Those totals include definitions, revisions and related claims. They are not counts of independent discoveries.

The [round pages](inventory.md) give the scientific text and decisions. The [original JSON records](INDEX.md) preserve dependencies and review details. The [reference register](references.json) resolves citation keys from different checkpoints. The [alternatives](alternatives/) include ten superseded model syntheses and one distinct interrupted synthesis. These may have failed formatting or consistency checks. The unfinished round 21 had intake only and contributed no new branch or result.

The [earlier work](earlier/) contains the pilot proof tests, round 8 manuscript variants and reviews, v1, the three checkpoint drafts and subsequent proof corrections. The first consolidation pass was superseded before assembly. Its claim graph and response survive. The last graph matches [the released proof record](../verification/claims.json).

No external source documents, raw prompts, provider sessions, credentials or source datasets are included. The archive is separate from the alphaXiv package. It is shared for inspection and reuse. Inclusion does not imply that a result was accepted or verified.

## Integrity

Run `python verify.py` in this folder to verify the archive checksums, coverage and v2 correspondence. See [reproduction instructions](checks/README.md) for separate arithmetic checks. The orchestrator can validate the managed records using `python -m pwo research-archive PAPER_DIRECTORY --verify` from its checkout.
