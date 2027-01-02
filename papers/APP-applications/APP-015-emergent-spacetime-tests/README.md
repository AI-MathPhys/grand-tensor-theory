# Testing emergent spacetime through directional dispersion of gamma rays

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-015** · [Emergent Geometry, Matter and Continuum Limits](../../GEO-emergent-geometry/) · [Operational Reconstruction and Response Theory](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Astronomy* |

**First objective.** Derive a relation between the energy and direction dependence of photon travel times from a specified microscopic model that recovers a common light cone. Establish whether it survives every freedom left by the calibration before testing it on the sky.

## Scope

Several microscopic laws can reproduce the same large-scale geometry. A measurable difference between them might appear in the next term of the wave dispersion relation. The programme's inertial lattice gives a starting calculation for coupled fields, but its modes have yet to be identified with photons. This high-risk proposal depends on a consistent electromagnetic realization and a physical microscopic scale. If either is missing, the first task becomes identifying precisely what additional assumption the observation would test.

## Proposed abstract

Models in which spacetime emerges from microscopic interactions can agree on the speed of light at long wavelengths while differing in the way shorter waves propagate. Gamma-ray bursts offer a way to search for such differences over cosmological distances, although the source itself can emit photons of different energies at different times. We propose to derive the pattern of delays across the sky allowed by a calibrated model of emergent geometry. The central test is whether the same interactions that fix the light cone also constrain the angular pattern of dispersion. If that relation survives changes in the microscopic description, we will use bursts at different redshifts to test its predictions in directions withheld from calibration. A mismatch could rule out a family of microscopic models that agree on the large-scale geometry, while the absence of a robust relation would reveal what the measured light cone leaves undetermined.

## Core pillars

1. **From a wave equation to a photon prediction.** In the six-direction inertial model, expand each spatial factor $2[1-\cos(h\,k\cdot r_a)]/h^2$ through order $h^2$ at fixed wavevector $k$. Here $h$ is the lattice spacing and $r_a$ a root direction. Use the quartic term as a benchmark. Derive the corresponding transverse photon modes from a gauge-invariant dynamics, check both polarizations and establish the physical meaning of $h$.
2. **A test of uniqueness at fixed geometry.** Construct alternative microscopic laws with the same leading cone, including longer-range couplings and rotated domains. Test whether a ratio of angular components of the group delay is fixed after allowing for the unknown orientation and scale. Check for cancellation under averaging along a line of sight. An adjustable coefficient for every direction would remove the predictive constraint.
3. **An observational comparison with existing bounds.** For any surviving relation, derive the delay integrated along the cosmological path at the locally redshifted photon energy. Match it to standard effective photon operators. Quantify whether the relation predicts anything beyond existing constraints on isotropic and anisotropic dispersion.

## Research and writing plan

- [ ] State the physical model, clock calibration, preferred frame if present, admissible couplings and continuum limit. Compare analytic group velocities with direct wave-packet propagation. Separate a physical scale from a numerical mesh by repeating the calculation under refinement.
- [ ] Try to remove or reverse the predicted delay while preserving all calibrated observables. If two admissible models do so, document the ambiguity and narrow the hypothesis. Stop the observational study if no falsifiable photon relation remains.
- [ ] Before examining time lags, fix the predicted angular dependence and nuisance parameters. Use the actual sky coverage and redshift distribution to test identifiability and forecast sensitivity against published limits. Include the cost of fitting a common orientation.
- [ ] Select public Fermi bursts with independently documented redshifts, usable exposure and sufficient photons. Reproduce a published timing analysis. Model energy response, backgrounds, pulse evolution, selection effects and uncertainty in emission times, allowing the source population to evolve with redshift.
- [ ] Compare source-only, isotropic, freely anisotropic and model-constrained fits. Inject both source lags and propagation effects into simulated observations, calibrate false detections under the full search and reserve entire sky regions for prediction. Check sensitivity to removing the most informative burst.
- [ ] Report a conditional bound only where the data distinguish propagation from emission. If existing limits dominate or source assumptions drive the answer, publish the sensitivity analysis in the research archive. Evidence for dispersion alone cannot establish the microscopic origin of spacetime.
- [ ] Organize the figures around models sharing the same cone, the surviving sky pattern, recovery tests and predictions for independent sightlines. Preserve the derivation, counterexamples, selection manifest, response versions and inference code.

## Related papers

- [GTT-GEO-008 · Renewal Geometry and the Emergence of Lorentzian Spacetime](../../GEO-emergent-geometry/GEO-008-emergent-spacetime/) supplies the geometric reconstruction under its stated conditions.
- [GTT-GEO-017 · Collective Selection of a Common Spacetime Geometry in Interacting Renewal Networks](../../GEO-emergent-geometry/GEO-017-collective-geometry/) studies convergence to a common cone. This proposal examines propagation beyond that limit.
- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) motivates testing the full set of models compatible with finite calibration.

## Source passages

- [Grand Tensor monograph, inertial lattice law and common-cone factorization](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L152863-L152936). The electromagnetic identification and the propagation to a cosmological observer are open steps.
- [Kostelecký and Mewes on effective photon operators](https://arxiv.org/abs/0905.0031) provide a comparison basis for dispersion and birefringence.
- [Fermi-LAT time-of-flight constraints](https://arxiv.org/abs/1305.3463) and [anisotropic tests using spectral-lag transitions](https://arxiv.org/abs/2210.03897) provide observational benchmarks.
- NASA's [Fermi science data](https://fermi.gsfc.nasa.gov/ssc/data/access/) include [LAT photon products](https://fermi.gsfc.nasa.gov/ssc/data/access/lat/lat_data_products.html) and [Gamma-ray Burst Monitor data](https://fermi.gsfc.nasa.gov/ssc/data/access/gbm/gbm_data_products.html).
