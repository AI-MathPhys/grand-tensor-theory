# The observable lifetime of black hole formation history

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-021** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Astronomy* | *Nature Communications* |

**First objective.** Measure the latest time after merger at which a specified detector can still distinguish two classes of black hole binaries that produce remnants of the same mass and spin.

## Scope

The formation of a black hole can influence the amplitudes and phases of its decaying radiation. Prior work already relates these features to the binary and identifies a low-dimensional structure at fixed remnant spin. The target here is an observational limit that depends on the detector, the source population and the distinction being tested. It concerns information in the outgoing radiation and makes no claim of additional stationary black hole parameters. The term history refers to the progenitor binary, independently of the gravitational-wave memory effect.

## Proposed abstract

The gravitational waves emitted as a newly formed black hole settles can reveal how it formed. Even when two mergers leave remnants of the same mass and spin, their radiation can excite the same oscillations in different proportions. It remains unclear how long these differences are accessible to an observer as the signal fades. We propose to compare numerical simulations of mergers with distinct progenitors and closely matched remnants, progressively delaying the start of the observation. By repeating the comparison at fixed distance and at fixed signal strength, we will separate the loss of detectable radiation from changes in the information carried by its shape. We will then test which oscillations extend the interval over which the original binary can be distinguished in recorded detector noise. This could clarify which aspects of a merger are recoverable when only its final stages are observed.

## Core pillars

1. **Matched remnants.** Start with binaries whose spins are aligned with the orbital axis. Contrast two ranges of progenitor mass ratio at common remnant spin and detector-frame mass. Match the spin distributions within numerical uncertainty and check whether a classifier given only the residual mismatch can already distinguish the classes.
2. **An operational lifetime.** Fix a common end time, class priors, false-positive rate and required detection power. For each start time after the waveform peak, test the two hypotheses using only the remaining strain. The latest supported start time defines the lifetime for that experiment. Distinguish the performance of a fitted classifier from a bound on any possible test.
3. **Amplitude and shape.** Keep distance and orientation fixed in the physical comparison. Separately rescale truncated signals to equal signal-to-noise ratio to diagnose shape differences. Compare the dominant mode alone with additional angular modes, marginalising over unknown orientation, phase and arrival time for the detector analysis.

## Research and writing plan

- [ ] Pin the SXS catalogue release and simulation identifiers. Document numerical resolution, extraction method, frame transformations and remnant uncertainties. Group every resolution and viewing angle from a given binary in the same split.
- [ ] Reproduce the leading waveform components at fixed spin. Use a surrogate model to construct candidate pairs, then verify predictions on independent numerical waveforms outside the fitting set. Restrict inference to regions with genuine overlap.
- [ ] Derive the optimal test for a known waveform pair in Gaussian noise. Check that discarding earlier samples cannot improve the optimal test on nested records with unchanged normalisation. Control for filtering that mixes pre-cut samples into the retained signal.
- [ ] Inject held-out waveforms into independent stretches of public detector noise. Vary detector sensitivity, inclination and the uncertainty in peak time. Estimate intervals across binaries and noise segments, accounting for the search over start times.
- [ ] Require the separation to exceed numerical error and the effect of residual mass and spin differences. If only the rescaled signals remain distinguishable, report the sensitivity required to make that difference observable. Treat a threshold outside the sampled interval as censored.
- [ ] Show a matched pair, the two time-dependent detection curves and the incremental value of additional modes. Release the catalogue selection, injection parameters, noise intervals and test statistics.

## Related papers

- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) frames the equivalence of two histories in terms of what a specified observation can distinguish.
- [GTT-APP-013 · Predictive geometry of accretion state transitions in black hole binaries](../APP-013-accretion-state-transitions/) studies the evolution of accreting binaries through X-ray observations. This proposal uses the gravitational radiation following a merger.
- [GTT-APP-015 · Testing emergent spacetime through directional dispersion of gamma rays](../APP-015-emergent-spacetime-tests/) tests propagation of photons. Here the physical difference originates in the excitation of the source.

## Source passages

- [Grand Tensor monograph, finite-horizon response](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L139501-L139537). Adapt the comparison of restricted traces to noisy records with progressively later start times.
- [Kamaretsos, Hannam and Sathyaprakash on progenitor information](https://arxiv.org/abs/1207.0399) and [Watarai and colleagues on low-dimensional ringdown structure](https://arxiv.org/abs/2612.05446) establish the prior comparisons to reproduce.
- [SXS waveform catalogue](https://data.black-holes.org/waveforms/index.html) and [catalogue documentation](https://sxs.readthedocs.io/en/stable/tutorials/01-Catalog_Dataframe/) give the simulation data and metadata.
- [Gravitational Wave Open Science Center](https://gwosc.org/O4/o4_details/) documents public detector strain and data quality for the fourth observing run.
