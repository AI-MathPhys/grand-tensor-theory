# Recurrence and Positive Exchange Rates for Tagged Pairs in a Renewal System

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-004** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L404-L409) · [Programme PDF, p. 16](../../../draft_notes/Publication_Programme.pdf#page=16)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Applied Probability* | 23 of 33 · Original programme | 8–16 person-weeks |

## Scope

Describe returns of a given pair after a productive crossing in stationary renewal scattering. Measure delays in both encounter layers and elapsed time, and distinguish infinite recurrence from a positive long-run rate.

## Proposed abstract

Two tagged particles in a stationary renewal system can exchange infinitely often and still have zero long-run exchange frequency. We investigate the return law seen from a productive encounter, distinguishing the number of intervening layers from elapsed physical time. For regular scattering, an inverse-square-root upper tail provides a starting point for sharp recurrence estimates. We examine the componentwise formula for the positive exchange rate and seek a sharper description of the residual zero-rate law. Comparing kernels with identical one-particle statistics would isolate the information carried by pair encounters.

## Research plan

V158 identifies positive-rate components through isolated rectangles of the scattering kernel and proves upper tails under regularity. The return law on the residual zero-rate set remains the main opportunity for refinement.

- [ ] Derive the Palm law at a productive encounter. Verify the rate and the waiting-time distribution on each isolated rectangle.
- [ ] Track the conversion from layer lag to physical time and test a matching lower tail or a scaling limit on the residual component.
- [ ] Compare kernels with identical one-particle statistics. Identify a pair statistic that distinguishes them, or classify when they coincide.

## Related papers

[GTT-REN-002](../REN-002-additive-charges/) provides a model for conditioning on visits. [GTT-REN-005](../REN-005-renewal-interchange/) studies collective fluctuations. A pair recurrence theorem could inform its collision estimates, provided the two underlying processes can be matched.

[Collective emergence and memory, V3](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2313-L2335) provides a comparison. The matched-pair construction illustrates how observations of small groups can miss a joint temporal dependence. The observable here is a tagged pair’s return time.

[GTT-REN-009](../REN-009-overlapping-renewal-synchronization/) derives frequency predictions for single and paired shared resets on a fixed overlap graph.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 12.209 · Recurrence of each exchanging pair](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L99049-L99063) (p. 1218) · `v144:pair-return`
- [Theorem 12.211 · Positive exchange rate of a fixed pair](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L99167-L99191) (p. 1220) · `v144:pair-rate`
