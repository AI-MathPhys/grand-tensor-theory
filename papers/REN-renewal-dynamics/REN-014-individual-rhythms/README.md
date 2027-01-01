# Preserving Individual Rhythms in Higher-Order Temporal Networks

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-014** · [Shared tests](../../README.md#shared-tests)

[Read the paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Reproduce the results](verification/README.md) · [Publication guide](../../../PUBLICATION_GUIDE.md)

## Current manuscript

| Field | Record |
| --- | --- |
| Programme ID | GTT-REN-014 · v0.1.0 |
| Target journal | *Physical Review E* |
| Primary and secondary subjects | REN · [Collective memory](../../MEM-collective-memory/) (MEM) |
| Authorship | Aurélien Pélissier, as credited in the four drafts. [AI assistance and contributions](paper/disclosure.tex) |
| Verification | [Analytical examples, simulation replay and Table 1 checks](verification/). PDF SHA-256 below. No formal proof check. |
| Publication status | 🟣 Manuscript · working draft, scientific review pending |
| Research question | When several participants reset together, which group hazards preserve each participant's prescribed gap law? |
| [Research archive](research-archive/README.md) | Source map, retained arguments, exclusions and open problems |
| Inherited material | Group hazards, incidence balancing, suppressed process and memory questions. [Source passages](research-archive/README.md#source-map) and [revision hashes](provenance.json) |
| New contribution | A uniform bound in terms of the partners' histories, a stationary example attaining inverse-degree error and a calculation of adjacent-gap dependence |
| Authorship and review | OpenAI Codex assisted with proof revisions, simulation, figures and writing. No independent or human review of this version is recorded. |
| Evidence | [Manuscript](paper/main.pdf) · [Run table](verification/runs.csv) · [Provenance](provenance.json) · [CFF](CITATION.cff) · [BibTeX](CITATION.bib) |

## Abstract

A meeting resets several clocks. Even if each participant has the desired mean time between meetings, a partner may initiate another meeting during a refractory period. We remove events involving one participant temporarily and track what their partners do in the meantime. This gives a survival formula and separates the effect of a shared reset from fluctuations in partner availability. Under stated independence and boundedness assumptions, a product rule can approach the desired gap law as the effective number of partners grows. A stationary construction attains the predicted order of error. A common reset can defeat it. A second example has exactly the desired gap distribution while consecutive gaps remain dependent.

## What to check

1. **Calibration.** Section 2 balances incidence rates in a reference law. The interacting process need not have that law.
2. **Distribution.** Sections 3–5 distinguish mean exposure from fluctuations. The colouring assumption concerns complete partner histories conditional on the triggering group. A large static degree alone gives no guarantee.
3. **Memory.** Section 6 calculates adjacent short-gap dependence and gives a contraction criterion for threshold indicators. This criterion needs a separate argument in applications.
4. **Experiment.** Section 7 compares two hazards on the same regular triples. At degree 32 the mean fractions of gaps shorter than a quarter unit were 0.1724 (additive) and 0.0400 (product), against a Gamma target of 0.0405. Three graph replicates per degree illustrate the mechanisms. They cannot establish an asymptotic rate.

## Related papers

- [GTT-REN-001](../REN-001-two-gap-renewal/) asks when consecutive gaps identify marked renewal.
- [GTT-REN-008](../REN-008-fast-environment-renewal/) studies recovery of renewal through fast mixing. Here, many partner histories can average out even at fixed environmental speed.
- [GTT-REN-010](../REN-010-post-event-survival/) asks what survival laws determine about post-event environments.
- [GTT-MEM-006](../../MEM-collective-memory/MEM-006-local-temporal-prediction/) studies local prediction with partial observations.

PDF SHA-256 for v0.1.0 is `641ae639e5411e0f3b0d48c4f5518b357ca294a9e4afe2d0fe43582831be4e32`.

## Corrections

No corrections are recorded for this version. Please send the version, page and affected claim to [Aurélien Pélissier](mailto:aurelien.pelissier.38@gmail.com).
