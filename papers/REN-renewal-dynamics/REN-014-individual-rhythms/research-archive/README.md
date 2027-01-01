# Research history of GTT-REN-014

[Project](../README.md) · [Manuscript and proofs](../paper/main.tex) · [Revision identifiers](../provenance.json) · [Reproduction record](../verification/README.md)

This public record covers four supplied drafts, a companion argument on reset defects and the consolidation into v0.1.0 and v0.2.0. D1–D4 identify the files in the order supplied. They do not establish a chronological order. The provenance record gives hashes of the source bytes. Original working files, operational logs and unrelated data remain private. The current arguments and numerical study can be checked from this folder alone.

## Source map

| Source | Inherited argument | Treatment in v0.1.0 |
| --- | --- | --- |
| D1 · *Preserving individual rhythms in higher-order temporal networks* | Framing, lines 259–283 and proposed experiments from 329 | Sections 1 and 7 distinguish group waiting times from an individual's gaps. Empirical placeholders were dropped. |
| D2 · *Preserving Node-Level Renewal Dynamics in Higher-Order Temporal Networks* | Product normalization, lines 673–705, and network regimes from 856 and 1078 | Section 2 gives the reference projection. Sections 3–4 replace the broad topology comparison with explicit assumptions and a test family. |
| D3 · *Fidelity and Residual Memory of Node-Level Renewal Dynamics in Higher-Order Temporal Networks* | Lines 281–578 on hazards, suppression, error and memory. Lines 1032–1373 on dependence, 5275–5314 on the second moment, 7351–7380 and 7443–7534 on contraction | Sections 2–6 retain the suppressed process, conditional exposure estimates, short-gap obstruction and threshold tests. |
| D4 · *Preserving Renewal Dynamics in Higher-Order Temporal Networks* | `thm:main-mean-balancing`, `thm:main-cavity`, `thm:main-fidelity`, `thm:main-additive-floor`, `thm:main-memory` | Provides the order of questions. Sections 2–6 specify which assumptions each answer needs. |
| Companion note · `RESET_DEFECT_THEOREM.tex` | Decomposition of mean shift and variance | Sections 3.1–3.2 separate a systematic shift after the trigger from averaging over partner histories. |

## Mathematical development in v0.2.0

This revision returns to the longer mathematical treatment in D3, with the model and questions from D1, D2 and D4. Line numbers refer to the supplied source, including commented passages. Several appendix proofs adapt D3 directly. New sufficient conditions are separated from the conjectured general behaviour.

| Current location | Material and changes |
| --- | --- |
| [Section 2](../paper/balance.tex) | Relate stationary event sampling to clock-time ages. Distinguish rate calibration from distributional fidelity, including weighted partner overlap and reinforcement. |
| [Section 3](../paper/exposure.tex) | D3, lines 1032-1373. Expand the exposure correction and give covariance and exponential-moment criteria. Record where adaptive weights can bias the mean. |
| [Section 5](../paper/additive.tex) | D3, lines 5338-5445. State the process convergence assumption, establish uniqueness of the scalar rate and take the large-group limit. [Table 2](../paper/closure-table.tex) evaluates the closure independently of the simulations. |
| [Section 6](../paper/memory.tex) | D3, lines 6260-7602. Separate two-sided kernel estimates from sensitivity to forward innovations. A persistent common field can survive averaging. |
| [Section 7](../paper/stationary.tex) | A new argument addresses the stationarity question from D3, lines 1374-2330. It couples labelled histories to independent trees and then conditions a typical proposal on acceptance. This proves a result for finite regular graphs under small contrast. The more general random-graph limit in the draft remains open. |
| [Appendix A](../paper/arrest.tex) | D3, lines 5448-5614. A tail criterion gives a geometric bound on the number of further events before arrest. |
| [Appendix B](../paper/coupling.tex) | D3, lines 3631-4136. Match common and excess resets, derive weighted contraction and work through regularized Weibull and mixture examples. |
| [Appendix C](../paper/transport.tex) | D3, lines 4224-4420 and 4496-4536. Optimize the partial pairing of simultaneous events and derive the dual. The ordered-state obstruction rules out a uniform improvement proportional to distance. |
| [Appendix D](../paper/feedback.tex) | D3, lines 5617-6014, 6042-6135 and 6166-6244. Distinguish the re-equilibration map from the evolving age density. Treat the derivative boundary separately and compare characteristic roots with nonlinear contraction. |

## Choices in the first version

- **Projection.** A unit mean for each normalized hazard applies under independent equilibrium ages. Simultaneous resets may violate that law. Section 2 confines the balancing calculation to the reference ensemble and records the risk of arrest.
- **Conditioning.** Proposition 1 follows one participant and retains the other events until the next incident group fires. Conditioning on the trigger prevents an average over different reset sets from hiding a mean defect. Section 3 derives the uniform estimate by splitting the lower tail of the integrated exposure from its concentrated part.
- **Sharpness.** In Section 4 each independent refractory stream contributes a marked triple with probability 1/d. At a typical focal event exactly one stream is freshly reset. The remaining streams retain stationary ages. Resetting every stream instead keeps all partners unavailable for half a unit, even as d grows. Section 6.1 uses disjoint left and right windows to calculate negative dependence. The exact short-window identities require the stated half-unit restriction.
- **Initiation.** The additive obstruction in Section 5 needs linear expected exposure, second-moment control and a target with sublinear-in-time cumulative exposure at the origin in the sense `H(t)/t → 0`. It does not cover every additive model.
- **Diagnostics.** Section 6 constructs equal-mean laws with visibly different survival and a two-state model with correct one-gap marginals and serial dependence. The contraction argument concerns bounded indicators. A stronger conditional estimate is needed for the finite-block conclusion. We make no raw-gap covariance claim without tail assumptions.

## Experiments and exclusions

Earlier controlled experiments used a discretized hazard and static proxies for dependence. Their fitted slopes were insufficient to justify a general inverse-degree law. Their values were excluded from Table 1. The new experiment samples the continuous Gamma hazard and includes shared exponential controls. The [generation script](../verification/simulate.py), [results](../verification/runs.csv) and [tests](../verification/check.py) record a completed run and an independently executed replay with the same seeds. Replaying the seeds checks reproducibility and adds no replicates.

The broader stationarity, reinforcement and sparse-network extensions need a way to estimate conditional dependence from the actual dynamics. They are open directions. No field data, inferred behavioural mechanisms or measured speedups are claimed. The distinction between a group's duration and a participant's inter-event time must be preserved in any observational extension.

## Review priorities

Check the conditioning and lower-tail steps in Section 3, the hypotheses on innovations in Section 6 and the stopped collision estimate and acceptance conditioning in Section 7. Review the generator inequalities in Appendices B and C and the stability hypotheses in Appendix D separately. Extending the stationary result to clocks with a refractory period and testing larger graph families and horizons remain open. No referee report, formal proof certificate or human sign-off exists for this version.
