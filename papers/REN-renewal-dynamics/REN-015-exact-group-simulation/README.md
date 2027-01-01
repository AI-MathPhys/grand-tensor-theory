# Exact Simulation of Higher-Order Renewal Networks without Enumerating Groups

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-015** · [Shared tests](../../README.md#shared-tests)

[Read the paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Reproduce the results](verification/README.md) · [Publication guide](../../../PUBLICATION_GUIDE.md)

## Current manuscript

| Field | Record |
| --- | --- |
| Programme ID | GTT-REN-015 · v0.1.0 |
| Target journal | *SIAM Journal on Scientific Computing* |
| Primary and secondary subjects | REN · [Operational Reconstruction and Response Theory](../../OPR-operational-reconstruction/) (OPR) |
| Authorship | Grand Tensor AI · [Question and starting references from Aurélien Pélissier](paper/disclosure.tex) |
| Verification | [Simulation replay, distributional checks and data structure tests](verification/README.md). No formal proof check. |
| Publication status | 🟣 Manuscript · working draft, scientific review pending |
| Research question | How little information about individual clocks can a scheduler use while preserving the law of meeting times and participants? |
| [Research archive](research-archive/README.md) | Literature, derivations, competing algorithms and proposed tests |
| Inherited material | Joint availability, thinning, product intensities, suppressed dynamics and Poisson products. [Source map](research-archive/README.md#source-map) |
| New contribution | A bound on rejections and table updates, an ordered cohort algorithm and an estimator for the return of a focal participant |
| Authorship and review | OpenAI GPT-6 via Codex developed the mathematics, code and text. No independent or human review of this version is recorded. |
| Evidence | [Manuscript](paper/main.pdf) · [Measurements](verification/) · [Provenance](provenance.json) · [CFF](CITATION.cff) · [BibTeX](CITATION.bib) |

## Abstract

One meeting resets several clocks, changing the chances of a combinatorial number of future meetings. For a complete pool with product intensities, a simulator can keep participants ordered by last reset, propose a group from coarse age ranges and test only the proposed clocks at the candidate time. We bound the cost of rejected proposals and of refreshing the table. For a common bounded, nondecreasing Lipschitz hazard, sufficient activity and controlled collision probability, the expected work after initialization divided by the expected number of meetings is linear in group size. We also estimate the survival of one participant by suppressing its meetings and sampling possible partners along the remaining path.

## What the experiments show

- In a population of 8,192 with groups of eight, the median time per accepted meeting fell from 18.88 to 11.81 microseconds when moving from a full product table to budgeted cohorts. For pairs in a population of 512 the full table was faster. [Five-start comparisons](verification/cohorts.csv)
- In one prepared population of 24 with triples, fourfold probing improved the variance–time product by a factor of 5.72 relative to direct simulation with early stopping. This measures performance for one survival probability. [Replicate estimates](verification/cavity.csv)
- The [offline explorer](verification/explorer.html) compares refresh intervals, population sizes and group sizes. Download the HTML file and open it locally. The [diagnostics](verification/diagnostics.txt) also check first-event probabilities and successive times and marks.

All times compare local Python implementations. The [alias-table version](verification/alias_cohorts.py) checks the data structures used in the complexity argument separately. Neither a speed advantage over published software nor performance for arbitrary sparse hypergraphs has been established.

## Programme connections

[GTT-REN-014](../REN-014-individual-rhythms/) asks when the chosen law preserves individual rhythms. This paper asks how to simulate that law, including when it distorts those rhythms. [GTT-OPR-012](../../OPR-operational-reconstruction/OPR-012-multifidelity-inference/) studies what happens to inference costs when a cheaper model discards part of the history.

## Version and corrections

The SHA-256 of the working PDF is `a847c50e177fa79351df93019c446ed554707d7365dc2ed0e8530eb1fe8d7782`. [Report a correction](https://github.com/AI-MathPhys/grand-tensor-theory/issues) with the ID, version and affected equation or experiment.
