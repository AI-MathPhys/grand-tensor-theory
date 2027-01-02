# Collective phase order at finite local population

[All papers](../../README.md) · [Self-Organization, Robustness and Physical Selection](../README.md) · **GTT-ORG-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🔵 In progress · [Exploration cycle 1](research-archive/exploration_notes_cycle_0001.tex) | *Communications in Mathematical Physics* |

**Research programme** · Spatial coherence and collective emergence

## Scope

Can a population sustain long-range phase order as the lattice grows with a fixed number of rotating blocks at each site? To test the role of microscopic symmetry, impose phase offsets on the links and ask when synchronization depends only on their sums around loops.

## Proposed abstract

A continuous phase model describes the alignment of large populations on a fixed graph. A microscopic population with only a few blocks per site has a preferred set of orientations. This difference matters when we use the phase model to predict order on a growing lattice. We will test the approximation by changing how a phase offset is distributed across links while preserving the total offset around each loop. In a two-site calculation the mean alignment barely changes, yet the third harmonic reverses sign. We will determine how this discrepancy scales with population size and whether it affects long-range order at fixed local population.

## Research plan

On a periodic lattice of side $L$ and dimension $d$, take $M$ rotating blocks per site with the source update rule and field $h_i=H_g(z_i)+(\kappa/M)\sum_{j\sim i}(z_j-z_i)$. Specify the finite-volume invariant law and an order parameter such as $Q_{L,M}=\mathbb E|L^{-d}\sum_i z_i|^2$. Study $\liminf_{L\to\infty}Q_{L,M}$ at a fixed, explicitly bounded $M$. Distinguish equal-time alignment from persistence of a temporal rhythm.

- [ ] Reconstruct the fixed-graph phase reduction and list every constant depending on volume, mixing time and distance to vanishing local amplitude. State whether estimates hold over a finite time interval or for stationary measures.
- [ ] Analyze the one-dimensional reduced chain as a control. Separate the continuous symmetry of the reduced model from the discrete quarter-turn symmetry of the microscopic law. Compute the first allowed anisotropic correction.
- [ ] In a weak-coupling or high-noise region seek a volume-uniform coupling or spatial mixing estimate. Derive decay of correlations sufficient to force $Q_{L,M}$ to vanish. Check each assumption directly for the microscopic rates.
- [ ] In three dimensions investigate a low-noise block comparison at fixed $M$. Control phase slips and amplitude failures on neighboring blocks. If uniform control fails, bound the minimum growth of $M$ with $L$ required by the argument.
- [ ] Run independent sizes and starts. Report the structure factor, spatial correlation length, phase slips and autocorrelation times with uncertainty. Compare fixed $M$, slowly growing $M$ and the phase-only approximation at matched coupling.

## When does synchronization depend only on loop phases?

Introduce a controlled rotation $A_{ij}=-A_{ji}$ into the exchange term. At site $i$ the field becomes

$$
h_i=H_g(z_i)+\frac{\kappa}{M}\sum_{j\sim i}\left(e^{i A_{ij}}z_j-z_i\right).
$$

In the continuous phase model, changing the phase origin at each site moves offsets between links. On a tree these changes can remove every offset. On a graph with cycles the sums around closed paths remain. The microscopic blocks allow exact quarter turns, so a $45^\circ$ offset on a single edge tests whether the continuous symmetry is already a good approximation.

For two sites let $W=e^{iA_{12}}\overline{z_1}z_2$. It compares the two local means after accounting for the imposed rotation. The [stationary calculation](research-archive/README.md) uses two blocks per site and 1,296 joint states.

| Offset | Mean alignment $\mathbb E[\operatorname{Re} W]$ | Third harmonic $\mathbb E[\operatorname{Re}(W^3)]$ |
| --- | ---: | ---: |
| $0^\circ$ | 0.053668782 | +0.013971991 |
| $45^\circ$ | 0.053668451 | −0.013958984 |
| $90^\circ$ | 0.053668782 | +0.013971991 |

Writing $W=R e^{i\psi}$ gives $\operatorname{Re}(W^3)=R^3\cos(3\psi)$. This third harmonic is sensitive to both amplitude and relative phase. Its response to the offset persists when interaction strength is independent of waiting time. A single edge therefore gives a control for the contribution of the discrete orientations themselves.

- [ ] Derive the phase reduction with offsets. Compare a tree with a ring on which the same total phase is concentrated on one link or spread over all links. Compare observables expressed in the same local frames.
- [ ] Bound the difference between the two offset assignments as $M$ increases at fixed graph size. Compare the raw third harmonic with a phase-only statistic away from vanishing amplitudes.
- [ ] Repeat the comparison with independent, short-wait and long-wait strength assignments at fixed strength and waiting-time marginals. Measure how timing alters the first nonzero correction.
- [ ] Determine whether the bound remains uniform as $L$ grows. Test whether the correction changes the conclusion about long-range order in the original system with zero offsets.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The calculation tests the stationary law and its expansion in the exchange strength on a single edge. Long-range order and the emergence of continuous phase symmetry remain open.

## What would justify a separate paper?

An independent paper needs a microscopic theorem in an explicit fixed-population regime, or a sharp quantitative obstruction to interchanging the limits. Report finite-size scaling as evidence only. A proof for the equilibrium reduction alone leaves the central question open.

## Related papers

[GTT-OPR-005](../../OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/) concerns the first linear instability, [GTT-REN-005](../../REN-renewal-dynamics/REN-005-renewal-interchange/) derives fluctuation limits for a different stochastic process and [GTT-MEM-001](../../MEM-collective-memory/MEM-001-correlated-renewal/) tests loss of a discrete sign.

[GTT-REN-009](../../REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) measures the frequency of shared resets on a finite graph. Such coincidences alone do not establish macroscopic order.

[GTT-OPR-011](../../OPR-operational-reconstruction/OPR-011-loop-responses-hopf/) tests whether linear loop measurements predict the type of oscillation at onset. [GTT-GEO-016](../../GEO-emergent-geometry/GEO-016-hidden-circulation/) tests linear stability at fixed geometric data. Here the target is the stationary alignment of finite populations under controlled phase offsets.

## Source passages

- [Collective emergence · Block update and saturation](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L666-L688)
- [Collective emergence · Timing assignments with matching marginals](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L712-L735)
- [Collective emergence · Part I · Population law and exchange scaling](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1955-L1982)
- [Collective emergence · Continuous phase dynamics and its stationary law](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2074-L2097)
- [Collective emergence · Phase corrections and assumptions](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2099-L2148)
- [Collective emergence · Finite lattices and the open order of limits](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2160-L2195)
- [Rotating states in driven clock and XY models](https://doi.org/10.1007/s10955-011-0325-5)
- [Time-periodic behavior in interacting particle systems](https://doi.org/10.1007/s00023-025-01624-5)
- [Shu, Liao and Yin · Relaxation Critical Dynamics with Emergent Symmetry](https://arxiv.org/abs/2311.06203)
