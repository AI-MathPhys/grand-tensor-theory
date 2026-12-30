# Bounded Additive Charges and Regeneration in Finite-Rank Stationary Processes

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-002** · [Formerly GTT-007](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L289-L294) · [Programme PDF, p. 8](../../../draft_notes/Publication_Programme.pdf#page=8)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Bernoulli* | 08 of 33 · Original programme | 7–14 person-weeks |

## Scope

Infer levels of a bounded displacement from observed words, then ask which visits to those levels restart the process. The law seen at a visit is essential to the claim.

## Proposed abstract

In a stationary ergodic process, a bounded additive displacement can encode a hidden level in the observed word. We investigate conditions under which the level is recoverable and its visits split a finite Hankel rank $r$ into local predictive ranks. If $k$ joint levels are occupied, the decomposition forces at least $\max(0,2k-r)$ levels to have rank one. The substantive question is whether first-return words at these levels regenerate under the law seen at visits. We also study how rarely observed words affect detection from a one-sided record.

## Research plan

V158 splits the predictive dimension among the levels, proves regeneration at rank-one levels and gives sharp examples. A finite observer also needs to know how long it takes to see the words that identify a level.

- [ ] Reconstruct the levels from possible joins and prove one-sided recognition. State any bridge assumptions used in the reconstruction.
- [ ] Check the direct sum of local ranks and the sharp count of regenerative levels. Derive the first-return law under conditioning at visits.
- [ ] Prove stability with an explicit occupancy condition or exhibit two processes whose rare words obstruct uniform recognition. Check overlap with other renewal drafts.

## Related papers

[GTT-REN-001](../REN-001-two-gap-renewal/) tests renewal from consecutive gaps. This project derives renewal from the structure of an additive observable. The conditioning at visits is useful for the rate question in [GTT-REN-004](../REN-004-tagged-pair-recurrence/).

[Collective emergence and memory, V3](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2399-L2406) provides a comparison. A hidden delay can evade every observation below a fixed order. Specify which joint words the observer needs to see to reconstruct a charge.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 2.20 · A finite test for additive charges from possible joins](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L7046-L7062) (p. 112) · `gt145prim:levels`
- [Theorem 5.13 · The charge sectors of the executable algebra](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L12929-L12947) (p. 188) · `gt145prim:split`
- [Theorem 12.5 · Renewal forced by the dimensions of the charge sectors](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L82858-L82869) (p. 1021) · `gt145prim:renewal`
- [Proposition 12.6 · Sharpness of the renewal count](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L82912-L82917) (p. 1021) · `gt145:sharp`
