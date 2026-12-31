# Detecting Marked Renewal from Two Consecutive Waiting Times

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-001**

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Applied Probability* |

## Scope

Determine when a finite panel of Laplace probes of two successive gaps certifies regeneration of an entire marked process. The second observation omits its mark.

## Proposed abstract

A hidden process reports an event time and a mark at each visit. Can a passive observer decide whether the marked gaps regenerate? We compare a Laplace probe of the first marked gap with a probe of the next gap, ignoring the second mark. With $d$ probes including zero, invertibility of a split single-gap matrix and at most $d$ hidden states, we examine the equivalence between vanishing cross-covariances, a common reset law and independent identically distributed marked gaps. The rank condition forces the hidden state count to equal $d$, making identifiability testable.

## Research plan

The Grand Tensor monograph gives an exact equivalence under a hidden-state bound and an invertible probe matrix. Its result for independently varied rates leaves a separate statistical question for tied clocks and nearly singular panels.

- [ ] Reconstruct the two probe matrices and verify that full rank forces the hidden dimension to equal the panel size.
- [ ] Check genericity on directed supports. Construct a tied-clock or singular-panel example in which the test loses information.
- [ ] Quantify error from a dependent sequence of gap pairs, retaining explicit dependence on the smallest singular value. Compare the observation model with existing renewal manuscripts.

## Related papers

[GTT-REN-002](../REN-002-additive-charges/) locates regenerative visits using charges. [GTT-REN-003](../REN-003-reversible-lumpability/) observes labels at regular clock times. All three draw on predictive structure as in [GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/), but each has a different observation rule.

[Collective emergence and memory](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1184-L1194) provides a comparison. The factorized reference preserves occupations and stationary event fluxes. Check which statistics of successive gaps can separate models that share those quantities.

[GTT-OPR-007](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/) quantifies the effect of missed events on adjacent marks. [GTT-OPR-008](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) studies calibration error for controlled experiments with longer continuations.

## Source passages

### [The Renewal Grand Tensor](../../../draft_notes/Grand_Tensor_Monograph_V163.tex)

- [Theorem 12.182 · A passive test for marked renewal](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L99123-L99136) (p. 1220) · `thm:GT-two-gap-renewal`
- [Proposition 12.184 · Timed prediction from the two-gap measurements](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L99206-L99224) (p. 1221) · `v143:propagation`
- [Theorem 12.187 · Renewal under independent variations of edge rates](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L99429-L99436) (p. 1224) · `thm:GT-renewal-edge-support`
