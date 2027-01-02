# Information loss and thermalization in the quark–gluon plasma

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-023** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Microscopic Interactions](../../MIC-microscopic-interactions/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Find two descriptions of the earliest stage of a heavy-ion collision that agree on measured hadron distributions, then establish whether a specified photon measurement can distinguish them after uncertainties in the later evolution are included.

## Scope

As the plasma expands, different microscopic initial states can approach similar collective motion. Photons emitted before this convergence can escape with information about the earlier state. Previous work has demonstrated sensitivity to early dynamics. The proposed advance is to determine which distinctions remain measurable after both competing models have been fitted to the same hadron data. The study will distinguish the onset of a useful fluid description from kinetic and chemical equilibration. Information loss refers to what a specified measurement can recover.

## Proposed abstract

The hot matter formed in collisions of heavy nuclei expands into a fluid whose collective motion can be reconstructed from the particles that reach the detectors. Different routes towards equilibrium can lead to similar final motion, making it difficult to infer how the plasma first developed. Photons emitted throughout the collision may preserve a record of its early evolution, although later emission can obscure that signal. We propose to compare models that differ in how rapidly quarks become abundant while reproducing the same measured distributions of hadrons. We will determine which combinations of photon energy and direction can still distinguish those histories as the description of the expanding fluid varies. Establishing what the escaping radiation adds to the particle record could identify which stages of equilibration are accessible to present experiments and where uncertainty in later emission limits that reconstruction.

## Core pillars

1. **Matched hadronic outcomes.** Compare early kinetic evolutions with different quark production histories at a common collision energy. Couple each to a consistent fluid and hadronic evolution. Constrain multiplicity, mean transverse momentum and several flow harmonics jointly, retaining a range of fits compatible with the experimental covariance.
2. **A second record of the collision.** Predict the direct photon spectrum and elliptic flow in the same centrality classes. Separate prompt, early plasma, fluid and hadronic contributions in the calculation. Compare early and late emission in simulation without assigning an emission time to individual measured photons.
3. **A robust separation test.** For a fixed difference in chemical equilibration time, find the closest photon predictions from the two sets of acceptable hadron fits. Refit shared nuisance parameters consistently. Compare the separation with the uncertainty from emission rates, backgrounds and correlated experimental errors.

## Research and writing plan

- [ ] Start with lead–lead collisions at 2.76 TeV per nucleon pair. Reproduce a published fit to low-momentum hadron observables and harmonise centrality, momentum cuts and flow definitions with the photon measurement.
- [ ] Specify the quark abundance measure and the threshold defining chemical equilibration. Check energy and momentum conservation when switching descriptions. Vary the switching time and verify that overlapping emission contributions are counted only once.
- [ ] Fit initial geometry, transport coefficients and late evolution using hadrons alone. Reserve independent simulation runs to validate any emulator. Use synthetic data to test whether known histories can be recovered at the experimental precision.
- [ ] Choose photon bins and a test statistic before comparing with the reserved measurements. Propagate decay subtraction and correlations between inclusive and direct photon estimates. Document any unavailable covariance and repeat the test under alternative assumptions.
- [ ] Compare the additional constraint from photons with that from a richer set of hadron observables. Consider dilepton masses as an independent prediction only if the rate and background models are adequate. If acceptable fits still overlap, exhibit the pair and quantify the remaining ambiguity.
- [ ] Lead with indistinguishable hadron spectra, then trace the photon differences to the stages of emission in each model. Release observable definitions, parameter samples, emission tables and validation residuals.

## Related papers

- [GTT-MIC-009 · Microscopic Nonuniqueness and the Recovery of Hidden Interactions](../../MIC-microscopic-interactions/MIC-009-microscopic-nonuniqueness/) studies how coarse observations can leave microscopic interactions undetermined. The collision calculation needs its own physical evolution and observation model.
- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) motivates propagating calibration uncertainty into the comparison of competing histories.
- [GTT-APP-009 · Predicting the internal structure of QCD jets from wide-angle radiation](../APP-009-qcd-jet-structure/) concerns the branching structure of individual jets. This project studies the evolution of the bulk medium.
- [GTT-APP-011 · Spatial memory beyond pair correlations at the deconfinement transition](../APP-011-lattice-confinement/) studies equilibrium lattice configurations. The primary observable here is radiation from an expanding plasma.

## Source passages

- [Grand Tensor monograph, history equivalence](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L6480-L6515). Use the distinction between agreement on a restricted set of measurements and agreement on every continuation.
- [Review of hydrodynamic attractors](https://doi.org/10.1140/epjc/s10052-022-10282-4) gives the background for the approach to fluid behaviour.
- [Bayesian calibration of lead–lead collisions with a colour glass condensate initial state](https://arxiv.org/abs/2302.09478) provides the hadronic reference.
- [Early dynamics and electromagnetic radiation](https://arxiv.org/abs/1404.3714) and [photon and dilepton production before equilibrium](https://arxiv.org/abs/2404.02861) establish the early-emission comparison.
- [ALICE direct photon elliptic flow](https://arxiv.org/abs/1805.04403) gives the experimental definitions and uncertainties for the two centrality classes.
