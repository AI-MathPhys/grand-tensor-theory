# Fluctuation Limits for a Modulated Renewal–Interchange Process

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-005** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L411-L416) · [Programme PDF, p. 16](../../../draft_notes/Publication_Programme.pdf#page=16)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *The Annals of Applied Probability* | 24 of 33 · Original programme | 18–36+ person-weeks |

## Scope

Derive a field limit for one specified exclusion process with nonconstant renewal modulation at fixed coupling. Quantify how unresolved fluctuations alter the drift of linear observations.

## Proposed abstract

We study the collective fluctuations of an exclusion system whose interchange rates are modulated by a renewal mechanism. For one nonconstant choice of modulation, we seek a generalized Ornstein–Uhlenbeck limit at fixed coupling. The main issue is whether eliminating higher-order fluctuations produces a well-defined correction to the drift of the linear observables. The proposed proof must control particle collisions and the truncation of the orthogonal expansion simultaneously. A calculated drift correction would distinguish this limit from a formal expansion in small coupling.

## Research plan

The fixed-coupling theorem in V158 assumes convergence of the reduced forms, continuum input, Gaussian initial convergence and a jump condition. The task is to check those assumptions together for the same model.

- [ ] Choose a regulator and modulation. Establish the limiting deterministic forms, Gaussian initial field and jump Lindeberg condition for that choice.
- [ ] Control collision clusters uniformly in expansion degree and show the order of the volume and degree limits is justified.
- [ ] Calculate a nonzero drift correction and compare it with the unmodulated process. Check overlap with renewal and collective fluctuation manuscripts.

## Related papers

[GTT-REN-004](../REN-004-tagged-pair-recurrence/) concerns the return of two tags. Here a field limit must account for all collision clusters. [GTT-GEO-003](../../GEO-emergent-geometry/GEO-003-singular-collective-fields/) poses a related question about interchanging cutoffs in a different dynamical model.

[Collective emergence and memory, V3](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2449-L2468) provides a comparison. Compare the finite-time limit for empirical site histories with the equilibrium fluctuation scaling here. Specify the particle and time scales before transferring an estimate.

[GTT-REN-009](../REN-009-overlapping-renewal-synchronization/) studies coincidence counts for clocks sharing participants. [GTT-REN-010](../REN-010-post-event-survival/) isolates the effect of integrated hazard fluctuations on one survival probability.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 15.142 · Exact Schur cell, coercivity, and Mori–Zwanzig memory](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L130615-L130646) (p. 1609) · `thm:modulated-renewal-Schur-Mori`
- [Theorem 15.144 · All-order exponential localization in Walsh degree](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L130793-L130817) (p. 1611) · `thm:renewal-chaos-localization`
- [Theorem 15.148 · Full fixed-coupling generalized OU branch](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L130955-L130973) (p. 1613) · `thm:renewal-fixed-coupling-OU`
