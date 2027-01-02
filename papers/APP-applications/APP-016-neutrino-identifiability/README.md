# Distinguishing neutrino decoherence from detector effects in reactor experiments

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-016** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Quantum Information](../../QIN-quantum-information/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Determine the smallest propagation effect that a reactor experiment can distinguish from every detector response allowed by its calibration data.

## Scope

The primary test uses electron antineutrino disappearance at the different reactor distances sampled by Daya Bay. It compares two physically distinct ways of damping oscillations, wave packet separation and a specified model of dephasing in the neutrino mass basis. For each, we will determine which combinations of detector calibration, energy coverage and baseline information constrain the interpretation. All proposed changes to experimental design will be evaluated in simulation.

## Proposed abstract

Neutrino oscillations provide a sensitive probe of quantum coherence over macroscopic distances. An apparent loss of contrast can arise during propagation, yet uncertainty in the reconstructed energy can wash out the same oscillations. This ambiguity makes the interpretation of a tight bound depend on how well the instrument is known. We propose to map the propagation effects that remain distinguishable as the allowed detector response varies within independent calibration constraints. Starting from the public Daya Bay spectra, we will compare measurements at several distances and construct pairs of competing models that give nearly identical event counts. We will then test which additional calibration measurements or choices of distance would separate those models most efficiently. The result could help experiments decide where improved energy calibration would carry more information about coherence than a larger event sample and where an ambiguity would survive even with unlimited statistics.

## Core pillars

1. **A known ambiguity as a control.** Reproduce the absorption of wave packet damping into an effective energy response under the assumptions of Akhmedov and Smirnov. Determine which effective responses remain compatible with independent detector calibration. Keep that equivalence distinct from loss of power in a finite sample.
2. **A competing propagation law.** Introduce a trace-preserving, completely positive channel that damps coherences between the third mass state and the first two by $\exp[-\Gamma(E)L]$ while leaving the other matrix elements unchanged. Here $L$ is the baseline and $\Gamma(E)$ is a nonnegative rate with a prespecified energy dependence. Compare the resulting spectra with coherent oscillations after applying identical response constraints.
3. **A practical separation criterion.** For each fixed nonzero effect, find the closest pair of allowed predicted count vectors from the competing hypotheses. Use the joint likelihood for spectra and calibration to assess finite-sample sensitivity. Explicitly construct equivalent pairs when possible and certify separation bounds only where the global optimisation can be checked.

## Research and writing plan

- [ ] Reproduce the collaboration’s reference oscillation fit from the full gadolinium-capture release. Track reactor weights, detector periods, energy bins, backgrounds and correlations. Verify which calibration inputs are independent of the oscillation sample.
- [ ] Fit spectra in reconstructed energy, retaining the distinct source distances. Compare a fixed response, calibrated energy-scale and resolution variations, and a wider family of positive normalised migration kernels. Label every assumption that comes from a simulation in place of released calibration data.
- [ ] Profile the oscillation parameters, source spectrum and shared detector uncertainties. Check candidate degeneracies against withheld detector periods and repeat with individual halls omitted. Distinguish exact equivalence from near agreement caused by binning or numerical tolerances.
- [ ] Generate simulated experiments under both mechanisms and coherent propagation. Measure false positives, coverage at zero damping and power under response misspecification. Benchmark against published fixed-model limits before claiming an improvement in interpretation.
- [ ] Compare extra exposure, a narrower calibration uncertainty and a second baseline layout under explicit resource assumptions. If no robust separation survives, report the indistinguishable parameter sets and the calibration information each would require.
- [ ] Begin with two matched spectra and show their residuals across halls. Follow with a map of distinguishability versus calibration precision and exposure. Release the likelihood, response constraints, simulated samples and reproducible parameter pairs.

## Related papers

- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) motivates the separation between calibration uncertainty and predictive ambiguity.
- [GTT-QIN-002 · Fisher information in restricted source families](../../QIN-quantum-information/QIN-002-restricted-source-information/) provides a local information benchmark for comparison with global equivalence of spectra.

## Source passages

- [Grand Tensor monograph, finite calibration and missing measurements](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L5237-L5291). For a local diagnostic, compare the null space of the calibration response with the changes in predicted spectra. The nonlinear comparison still requires a global test.
- [Full Daya Bay data release](https://zenodo.org/records/17587229) and [reference oscillation measurement](https://doi.org/10.1103/PhysRevLett.130.161802), for the spectra, experimental inputs and reproduction target.
- Daya Bay Collaboration, [Study of the wave packet treatment of neutrino oscillation at Daya Bay](https://doi.org/10.1140/epjc/s10052-017-4970-y), for the experiment’s wave packet analysis.
- Akhmedov and Smirnov, [Damping of neutrino oscillations, decoherence and the lengths of neutrino wave packets](https://arxiv.org/abs/2208.03736), for the effective response equivalence.
- [Neutrino oscillation bounds on quantum decoherence](https://arxiv.org/abs/2306.14699), for the energy-dependent dephasing models and earlier reactor and accelerator constraints.
