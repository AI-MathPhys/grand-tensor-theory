# Research history of GTT-REN-014

[Project](../README.md) · [Manuscript and proofs](../paper/main.tex) · [Revision identifiers](../provenance.json) · [Reproduction record](../verification/README.md)

This public record covers four supplied drafts, a companion argument on reset defects and the consolidation into v0.1.0. D1–D4 identify the files in the order supplied. They do not establish a chronological order. The provenance record gives hashes of the source bytes. Original working files, operational logs and unrelated data remain private. The current arguments and numerical study can be checked from this folder alone.

## Source map

| Source | Inherited argument | Treatment in v0.1.0 |
| --- | --- | --- |
| D1 · *Preserving individual rhythms in higher-order temporal networks* | Framing, lines 259–283 and proposed experiments from 329 | Sections 1 and 7 distinguish group waiting times from an individual's gaps. Empirical placeholders were dropped. |
| D2 · *Preserving Node-Level Renewal Dynamics in Higher-Order Temporal Networks* | Product normalization, lines 673–705, and network regimes from 856 and 1078 | Section 2 gives the reference projection. Sections 3–4 replace the broad topology comparison with explicit assumptions and a test family. |
| D3 · *Fidelity and Residual Memory of Node-Level Renewal Dynamics in Higher-Order Temporal Networks* | Lines 281–578 on hazards, suppression, error and memory. Lines 1032–1373 on dependence, 5275–5314 on the second moment, 7351–7380 and 7443–7534 on contraction | Sections 2–6 retain the suppressed process, conditional exposure estimates, short-gap obstruction and threshold tests. |
| D4 · *Preserving Renewal Dynamics in Higher-Order Temporal Networks* | `thm:main-mean-balancing`, `thm:main-cavity`, `thm:main-fidelity`, `thm:main-additive-floor`, `thm:main-memory` | Provides the order of questions. Sections 2–6 specify which assumptions each answer needs. |
| Companion note · `RESET_DEFECT_THEOREM.tex` | Decomposition of mean shift and variance | Sections 3.1–3.2 separate a systematic shift after the trigger from averaging over partner histories. |

## What changed and why

- **Projection.** A unit mean for each normalized hazard applies under independent equilibrium ages. Simultaneous resets may violate that law. Section 2 confines the balancing calculation to the reference ensemble and records the risk of arrest.
- **Conditioning.** Proposition 1 follows one participant and retains the other events until the next incident group fires. Conditioning on the trigger prevents an average over different reset sets from hiding a mean defect. Section 3 derives the uniform estimate by splitting the lower tail of the integrated exposure from its concentrated part.
- **Sharpness.** In Section 4 each independent refractory stream contributes a marked triple with probability 1/d. At a typical focal event exactly one stream is freshly reset. The remaining streams retain stationary ages. Resetting every stream instead keeps all partners unavailable for half a unit, even as d grows. Section 6.1 uses disjoint left and right windows to calculate negative dependence. The exact short-window identities require the stated half-unit restriction.
- **Initiation.** The additive obstruction in Section 5 needs linear expected exposure, second-moment control and a target with sublinear-in-time cumulative exposure at the origin in the sense `H(t)/t → 0`. It does not cover every additive model.
- **Diagnostics.** Section 6 constructs equal-mean laws with visibly different survival and a two-state model with correct one-gap marginals and serial dependence. The contraction argument concerns bounded indicators. A stronger conditional estimate is needed for the finite-block conclusion. We make no raw-gap covariance claim without tail assumptions.

## Experiments and exclusions

Earlier controlled experiments used a discretized hazard and static proxies for dependence. Their fitted slopes were insufficient to justify a general inverse-degree law. Their values were excluded from Table 1. The new experiment samples the continuous Gamma hazard and includes shared exponential controls. The [generation script](../verification/simulate.py), [results](../verification/runs.csv) and [tests](../verification/check.py) record a completed run and an independently executed replay with the same seeds. Replaying the seeds checks reproducibility and adds no replicates.

The broader stationarity, reinforcement and sparse-network extensions need a way to estimate conditional dependence from the actual dynamics. They are open directions. No field data, inferred behavioural mechanisms or measured speedups are claimed. The distinction between a group's duration and a participant's inter-event time must be preserved in any observational extension.

## Review priorities

Check the conditional independence and lower-tail steps in Theorem 2, the event-weighted sampling argument in Proposition 3 and the state sufficiency assumption in Proposition 5. Test finite-window sensitivity and additional graph ensembles before drawing empirical conclusions. No referee report, formal proof certificate or human sign-off exists for this version.
