# Deterministic Rigidity and Spectral Extremizers for Renewal-Coupled Collective Instability

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-005** · [Shared tests](../../README.md#shared-tests)

**Authorship** Grand Tensor AI · **Verification** Automated multi-model AI review (no human manuscript review)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🟣 [Manuscript v1](paper/main.pdf) · Review paused at `draft-2` · Revisions pending · No human review | *Journal of Statistical Physics* |

**Research programme** · Collective onset and temporal design

## Manuscript (AI-reviewed working draft v1)

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Referee report](review/report.md) · [Response log](review/responses.md) · [Provenance](provenance.json) · [Citation](CITATION.cff) · [Research archive](research-archive/)

**Working manuscript title:** *Deterministic Rigidity and Spectral Extremizers for Renewal-Coupled Collective Instability*  
**Status:** AI-generated working draft (`draft-2`, `PAUSED`) · Automated referee revisions still open (98 logged items) · No human manuscript review  
**Latest automated audit:** rigor (astra-math:REVISE/neon:PASS); physics (opus:REVISE/neon:PASS); novelty (PASS); exposition (REVISE)  
**Target journal:** *Journal of Statistical Physics* · **PDF SHA-256:** `637bb8d74fbc6a3c6011074808e06c99ee89d2f1cbb026fd02376933cb37edc2`

In autonomous renewal populations, correlating waiting times with interaction strengths shifts collective linear instability at fixed marginal distributions. Fixed-frequency bounds cannot certify global stability, while local sensitivity requires isolated regular crossings, leaving open when single-frequency reduction holds and whether randomization can maximally delay instability. Under uniform open-loop coercivity with compact Hilbert-space feedback on finite-mean clocks, open right-half-plane holomorphicity and stationary-age susceptibility decay collapse minimal closed (neutral-or-growing) onset onto the single-frequency lower-envelope infimum. In scalar rotating dynamics, however, lattice aliases can make the upper-envelope frequency supremum diverge despite bounded maximal onset. Within this scalar rotating model, even without single-frequency reduction, atomless exponential-moment clocks and bounded positive-mean strengths with second moment below one force every coupling maximally delaying exponential growth, or weak limit of a closed-onset maximizing sequence, to be a deterministic rearrangement. Without assuming simple crossings, phase balance and analytic continuation isolate finitely many positive-frequency contacts of multiplicity at most two; Hermite-jet separation yields a nonconstant real-analytic kernel whose discrete zero-probability level sets preclude tie-breaking. Thus no randomized coupling of nondegenerate strengths maximally delays exponential growth; deterministic rigidity for heavy-tailed clocks and equality between the closed-onset supremum and exponential-growth maximum remain open.

## Original research programme

The following scope, proposed abstract and tests describe the project that led to the draft. For the current claims and outstanding revisions, consult the [manuscript](paper/main.pdf) and [response log](review/responses.md).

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

- [Collective emergence · Part G · Design at fixed marginals](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1578-L1616)
- [Collective emergence · Neutral crossing sensitivity and frequency shifts](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1633-L1669)
- [Collective emergence · Clock discretization and jitter](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1682-L1704)
