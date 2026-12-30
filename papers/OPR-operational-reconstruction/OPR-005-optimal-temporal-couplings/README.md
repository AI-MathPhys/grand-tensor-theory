# Optimal temporal couplings for collective instability

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Statistical Physics* | 10 of 12 · Response and memory studies | 10–20 person-weeks |

**Research programme** · Collective onset and temporal design

## Scope

Optimize the first loss of linear stability over assignments of interaction strengths to waiting times with both marginal distributions held fixed.

## Proposed abstract

An assignment that damps one mode may move a second mode to instability. The source manuscript gives the local sensitivity of a regular neutral crossing. We seek global bounds on the first instability over all admissible assignments, including exchanges between competing branches. A finite-support prototype will allow an independent check of every candidate optimizer and the role of timing jitter.

## Research plan

Use a finite waiting law $(t_i,p_i)$ and strength law $(a_j,q_j)$. Feasible couplings $\pi_{ij}$ have these row and column sums. For each coupling construct the full linearized characteristic equation of the renewal model. Define $g_c(\pi)$ as the first gain where stability is lost, starting in a verified stable interval. State the convention for a zero mode, a tangency and a missing crossing.

- [ ] Reproduce the covariance derivative at a simple crossing. Include the frequency shift and bound the remainder while the root stays isolated. Compare it with a frozen-frequency derivative.
- [ ] Enumerate two-by-two and three-by-three transport polytopes. At fixed frequency exploit any affine dependence on the coupling. Check interior candidates and ties as well as vertices.
- [ ] Bound the frequency domain or certify aliasing for lattice clocks. Use root counts on contours with controlled error to exclude an earlier instability. Validate roots by a second implementation.
- [ ] Compare monotone, reversed, independent and optimized schedules. Construct a branch switch where a locally favorable change lowers the true first threshold, or prove hypotheses excluding that reversal.
- [ ] Quantify the movement of both extrema under timing jitter and changes in support. Extend to a continuous waiting law only with a discretization bound uniform over the relevant couplings.

## What would justify a separate paper?

Establish a global extremal theorem for a nontrivial family or certify an optimizer that defeats the natural ordering rules. Separate the first instability from the phase or pattern observed after nonlinear saturation.

## Related papers

[GTT-OPR-002](../OPR-002-temporal-interaction-order/) asks which microscopic data identify a crossing. [GTT-ORG-005](../../ORG-self-organization/ORG-005-finite-population-order/) asks when ordering persists after spatial coupling and finite-population noise.

[GTT-REN-010](../../REN-renewal-dynamics/REN-010-post-event-survival/) estimates the survival correction for a specified exposure law before any optimization of the coupling.

## Source passages

- [Collective emergence V3 · Part G · Design at fixed marginals](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1578-L1616)
- [Collective emergence V3 · Neutral crossing sensitivity and frequency shifts](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1633-L1669)
- [Collective emergence V3 · Clock discretization and jitter](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1682-L1704)
