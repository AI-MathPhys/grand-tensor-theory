# Causal quantum stopping · Research archive

[Integrated storage](referee-review/README.md) · [Proof coverage](technical-review/README.md) · [Scope decisions](scope-review/README.md) · [All 20 rounds](inventory.md) · [Scope assessment](scope.md) · [Claim history](CLAIMS.md) · [Experiments and checks](checks/README.md) · [Source records](INDEX.md)

This archive documents the research behind GTT-QIN-001. Each assessment applies to the material it examined. For the manuscript and its review record, see the [project page](../README.md).

## Where to start

- For a possible addition to this paper, start with [the population test from round 19](scope.md#first-choice-for-an-expanded-paper-01).
- For the resource cost over time, read [round 8](rounds/0008.md), the storage argument in the [review inputs](review-inputs.zip) and [round 14](rounds/0014.md).
- For noisy memory and side information, read the [partial recovery objection](rounds/0017.md) before the [reported-noise thresholds](rounds/0020.md).

## What was recovered

The 20 saved checkpoints contain 180 proposals paired with 180 investigations. Each proposal and investigation matched a returned scientific response. The graph files preserve 526 entries under 176 labels across those rounds. Those totals include definitions, revisions and related claims. They are not counts of independent discoveries.

The [round pages](inventory.md) give the scientific text and decisions. The [original JSON records](INDEX.md) preserve dependencies and review details. The [reference register](references.json) resolves citation keys from different checkpoints. The [alternatives](alternatives/) include ten superseded model syntheses and one distinct interrupted synthesis. These may have failed formatting or consistency checks. The unfinished round 21 had intake only and contributed no new branch or result.

The [supporting records](earlier/) contain pilot proof tests, analyses of storage costs, technical reviews and proof corrections.

No external source documents, raw prompts, provider sessions, credentials or source datasets are included. The archive is separate from the alphaXiv package. It is shared for inspection and reuse. Inclusion does not imply that a result was accepted or verified.

## Integrity

The [review inputs](review-inputs.zip) contain the exact LaTeX sources and assessment records used in the checks. The [manifest](review-inputs.json) lists each file and its SHA-256 digest. The verification scripts read these files directly from the archive.

Run `python verify.py` in this folder to verify the archive checksums, coverage and the selection of claims. See [reproduction instructions](checks/README.md) for separate arithmetic checks. The orchestrator can validate the managed records using `python -m pwo research-archive PAPER_DIRECTORY --verify` from its checkout.
