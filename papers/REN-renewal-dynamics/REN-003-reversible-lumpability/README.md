# Finite Markov Order at One Sampling Interval Forces Reversible Lumpability

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-003** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L297-L302) · [Programme PDF, p. 9](../../../draft_notes/Publication_Programme.pdf#page=9)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Stochastic Processes and their Applications* | 09 of 33 · Original programme | 5–10 person-weeks |

## Scope

Use a single positive sampling interval to diagnose whether a stationary reversible chain closes on the observed labels. Separate exact identifiability from detection using one trajectory.

## Proposed abstract

A continuous-time Markov chain is observed only through labels sampled at one fixed interval. For a finite reversible chain in stationarity, we study how finite Markov order of the observed sequence forces the generator to preserve label functions. The proposed argument compresses the positive transition operator to strings of repeated labels. Conditional covariances on those strings then measure the coupling between observed and hidden directions. A sharp comparison with the generator would turn an exact lumpability criterion into a quantitative diagnostic and explain the loss of precision at long sampling intervals.

## Research plan

V158 proves the finite-order criterion by compressing the transition operator to repeated labels. A polynomial inverse on the sampled spectrum can be badly conditioned when the sampling interval is large.

- [ ] Reconstruct the conditional covariance argument and check the constants on a three-state chain with two states sharing a label.
- [ ] Translate the population criterion into a finite-trajectory bound that accounts for infrequent labels and decay of the sampled modes.
- [ ] Test a nonreversible counterexample. Compare the precise hypothesis and conclusion with higher-order lumpability results and related renewal drafts.

## Related papers

The clock here is fixed. In [GTT-REN-001](../REN-001-two-gap-renewal/), events determine the observation times. [GTT-REN-002](../REN-002-additive-charges/) supplies a comparison for rare words. The predictive quotient in [GTT-GEO-008](../../GEO-emergent-geometry/GEO-008-emergent-spacetime/) motivates the question.

[Collective emergence and memory, V3](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1184-L1194) provides a comparison. Matching occupations and event fluxes alone leaves timing information unspecified. The sampling theorem requires a finite reversible generator behind the observed labels.

[GTT-OPR-007](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/) studies random event lags induced by thinning and asks which native lag statistics can be recovered.

[GTT-REN-012](../REN-012-degenerate-currents/) uses row supports and stationary weights to find state observables with vanishing long-run variance, including for nonreversible chains.

## Validation focus

Check overlap with the existing renewal manuscripts before pursuing a standalone submission. Identify the new reversible reconstruction or stability result beyond their finite diagnostics.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 5.15 · Finite Markov order under reversible sampling](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L13029-L13046) (p. 190) · `gt147:spacing`
- [Theorem 12.294 · Detection of a conditional refresh from two observations](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L106713-L106731) (p. 1311) · `gt147:refresh`
