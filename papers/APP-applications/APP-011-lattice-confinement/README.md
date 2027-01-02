# Spatial memory beyond pair correlations at the deconfinement transition

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-011** · [Lattice Gauge Theory](../../LGT-lattice-gauge-theory/) · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Predict the part of a four-site Polyakov loop distribution that remains undetermined after measuring all six pair correlations, then test its scaling across the deconfinement transition.

## Scope

In pure SU(2) lattice gauge theory in two spatial dimensions and one Euclidean time dimension, the traced Polyakov loop winds around the periodic time direction. We will use its sign as a binary probe of centre symmetry at a spatial site. Here memory means the information retained across spatial separations in an equilibrium configuration. Monte Carlo update time measures sampling efficiency. The study makes no inference about real-time relaxation or the continuum Yang–Mills mass gap.

## Proposed abstract

Near deconfinement, correlations between static colour sources can extend across much of a gauge system. Measurements at pairs of sites reveal how far this influence reaches, but they leave open how much of the surrounding field is needed to predict a local observation. We propose to study four spatially separated probes of centre symmetry and predict the fourth from the other three. By matching every pair correlation, we can isolate the information in the joint pattern that a pairwise description misses. We will derive a critical scaling prediction from the two-dimensional Ising model and test it in simulations of a finite-temperature gauge theory across several lattice sizes and probe geometries. Agreement would extend a familiar correspondence between the two systems to the cost of compressing a spatial record. Persistent departures would identify where the choice of probe, spatial resolution or distance from criticality limits that description.

## Core pillars

1. **The smallest informative pattern.** In a finite volume with centre symmetry, the law of four signs $s_i$ has vanishing odd moments. Once the six pair moments $C_{ij}$ are specified, only $F=\langle s_1s_2s_3s_4\rangle$ remains free. Compute its feasible range by enforcing positivity of all sixteen probabilities. This gives a check on the measured tables and a reason to use four sites.
2. **A prediction with a controlled reference.** Let $Q$ be the maximum-entropy law on those four signs with the measured pairs and centre symmetry. For the true law $P$, the expected log-score advantage of predicting the fourth sign from the first three under $P$ instead of $Q$ is $D_{\mathrm{KL}}(P\Vert Q)$, since the three-site marginals coincide. A nonzero gain can arise when unobserved sites are integrated out even if the microscopic interactions are pairwise.
3. **A scaling test.** Compare the excess four-point moment $F-F_Q$ relative to $C_{12}C_{34}$ at fixed shapes and increasing separation. Derive the expected geometry dependence from critical Ising spin correlations wherever the denominator is resolved. Test the implied log-score scaling separately because the unscaled gain can vanish with distance.

## Research and writing plan

- [ ] Enumerate the sign tables exactly. Check zero gain for a four-spin pairwise law and a positive gain for a symmetric parity perturbation with the same pairs. Test the estimator on a larger Ising lattice with hidden sites.
- [ ] Generate independent equilibrium ensembles for the Wilson action at several temporal extents and spatial volumes. Locate the transition using an independent Binder cumulant analysis and reproduce the known Polyakov two-point scaling before inspecting the four-point results.
- [ ] Use square and collinear configurations to fix the analysis, then predict results for held-out rectangles. Compare to an Ising simulation with the same aspect ratio and boundary conditions. Keep finite torus corrections separate from infinite-plane predictions.
- [ ] Vary the spacing, block size and distance from criticality. Check both centre sectors, autocorrelation times and effective sample sizes. Split by independent chains, account for overlapping probe sets and propagate pair-fit uncertainty to the fourth-site prediction.
- [ ] Require a predicted shape dependence across volumes for a universality claim. If only the pair law is resolved, report bounds on the residual and the sampling precision needed to distinguish the candidate laws.
- [ ] Illustrate the four probes and two pair-matched laws, then compare the predicted and measured scaling curves. Archive simulation parameters, seeds, sign counts, resampling blocks and finite-size fits.

## Related papers

- [GTT-LGT-006 · Spectral Memory of SU(3) Plaquette Responses](../../LGT-lattice-gauge-theory/LGT-006-plaquette-memory/) studies spectral overlap in one plaquette response. This project studies spatial patterns in a thermal ensemble.
- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) supplies the comparison between a compressed record and a specified prediction.
- [GTT-SPC-011 · When Two Energy Levels Fail to Identify an Interacting Flux Tube](../../SPC-spectral-theory/SPC-011-flux-tube-spectra/) concerns an independent spectroscopic test of confinement.

## Source passages

- [Grand Tensor monograph, a four-point ambiguity at fixed two-point data](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L183662-L183681). This example concerns fermionic kernels. The four-sign argument for thermal gauge fields must be derived independently.
- [Deconfinement for SU(2) gauge theory in 2+1 dimensions](https://doi.org/10.1103/PhysRevLett.55.2839), for the transition and its critical exponent.
- Caristo and colleagues, [On the behaviour of the interquark potential in the vicinity of the deconfinement transition](https://arxiv.org/abs/2203.11504), for the Polyakov loop and Ising two-point comparison.
- Chelkak, Hongler and Izyurov, [Conformal invariance of spin correlations in the planar Ising model](https://annals.math.princeton.edu/2015/181-3/p05), for the critical multipoint scaling benchmark and its domain assumptions.
