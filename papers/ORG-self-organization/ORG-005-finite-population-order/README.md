# Collective phase order at finite local population

[All papers](../../README.md) · [Self-Organization, Robustness and Physical Selection](../README.md) · **GTT-ORG-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* | 11 of 12 · Response and memory studies | 24–52+ person-weeks |

**Research programme** · Spatial coherence and collective emergence

## Scope

Establish or rule out long-range phase order for a specified spatial population model when the local population stays finite as the lattice grows.

## Proposed abstract

The collective-emergence manuscript derives an averaged phase dynamics on a fixed graph with many rotating blocks at each site. That argument leaves open whether the microscopic system can sustain spatial order with a fixed number of blocks per site. We will isolate the estimates that deteriorate with volume, identify the effects of discrete microscopic symmetry and test which conclusions survive the change in the order of limits.

## Research plan

On a periodic lattice of side $L$ and dimension $d$, take $M$ rotating blocks per site with the source update rule and field $h_i=H_g(z_i)+(\kappa/M)\sum_{j\sim i}(z_j-z_i)$. Specify the finite-volume invariant law and an order parameter such as $Q_{L,M}=\mathbb E|L^{-d}\sum_i z_i|^2$. Study $\liminf_{L\to\infty}Q_{L,M}$ at a fixed, explicitly bounded $M$. Distinguish equal-time alignment from persistence of a temporal rhythm.

- [ ] Reconstruct the fixed-graph phase reduction and list every constant depending on volume, mixing time and distance to vanishing local amplitude. State whether estimates hold over a finite time interval or for stationary measures.
- [ ] Analyze the one-dimensional reduced chain as a control. Separate the continuous symmetry of the reduced model from the discrete quarter-turn symmetry of the microscopic law. Compute the first allowed anisotropic correction.
- [ ] In a weak-coupling or high-noise region seek a volume-uniform coupling or spatial mixing estimate. Derive decay of correlations sufficient to force $Q_{L,M}$ to vanish. Check each assumption directly for the microscopic rates.
- [ ] In three dimensions investigate a low-noise block comparison at fixed $M$. Control phase slips and amplitude failures on neighboring blocks. If uniform control fails, bound the minimum growth of $M$ with $L$ required by the argument.
- [ ] Run independent sizes and starts. Report the structure factor, spatial correlation length, phase slips and autocorrelation times with uncertainty. Compare fixed $M$, slowly growing $M$ and the phase-only approximation at matched coupling.

## What would justify a separate paper?

An independent paper needs a microscopic theorem in an explicit fixed-population regime, or a sharp quantitative obstruction to interchanging the limits. Report finite-size scaling as evidence only. A proof for the equilibrium reduction alone leaves the central question open.

## Related papers

[GTT-OPR-005](../../OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/) concerns the first linear instability, [GTT-REN-005](../../REN-renewal-dynamics/REN-005-renewal-interchange/) derives fluctuation limits for a different stochastic process and [GTT-MEM-001](../../MEM-collective-memory/MEM-001-correlated-renewal/) tests loss of a discrete sign.

[GTT-REN-009](../../REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) measures the frequency of shared resets on a finite graph. Such coincidences alone do not establish macroscopic order.

## Source passages

- [Collective emergence V3 · Part I · Population law and exchange scaling](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1955-L1982)
- [Collective emergence V3 · Phase corrections and assumptions](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2099-L2148)
- [Collective emergence V3 · Finite lattices and the open order of limits](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2160-L2195)
- [Rotating states in driven clock and XY models](https://doi.org/10.1007/s10955-011-0325-5)
- [Time-periodic behavior in interacting particle systems](https://doi.org/10.1007/s00023-025-01624-5)
