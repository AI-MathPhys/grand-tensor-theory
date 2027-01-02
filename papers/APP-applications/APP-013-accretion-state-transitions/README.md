# Predictive geometry of accretion state transitions in black hole binaries

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-013** · [Operational Reconstruction and Response Theory](../../OPR-operational-reconstruction/) · [Renewal Theory and Stochastic Dynamics](../../REN-renewal-dynamics/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Astronomy* | *Nature Physics* |

**First objective.** Establish when two hard-state outbursts with similar X-ray spectra and variability first acquire measurably different prospects of reaching the soft state.

## Scope

In a hardness–intensity diagram, two outbursts can trace similar paths before one turns towards a soft spectrum and the other fades. Early changes in the distribution of variability over frequency offer a competing explanation for any apparent benefit of a longer record. Test whether a short set of contemporary measurements captures that information or whether the order in which the flow evolved still matters. Here geometry refers to distances between the future behaviours predicted from different histories. Inferring the shape of an accretion disc would require additional physical modelling.

## Proposed abstract

Black holes in binary systems can brighten through a succession of hard X-ray spectra before their accretion flows enter a soft state. Some outbursts fade without making that transition, even when their early evolution resembles that of a complete outburst. Changes in X-ray variability can precede spectral softening, but the extent to which these changes capture the relevant history of the flow remains unclear. We propose to map outburst trajectories according to the futures they predict, bringing together observations with similar prospects of softening or fading. By comparing trajectories at matched brightness, spectral hardness and variability, we will test when their earlier paths first distinguish the two outcomes. Testing the same map on other binaries would establish whether the flow carries a reproducible record of its evolution and could identify the point at which further monitoring would best discriminate between models of accretion.

## Core pillars

1. **Geometry defined by an observable future.** At each observation during the hard state, estimate the probabilities of entering a sustained soft state, fading first or remaining at risk over prespecified intervals. Use Hellinger distance between these probability distributions to compare histories. Estimate neighbourhoods on training data and test their calibration on unseen outbursts.
2. **A fair test of history.** Match trajectories on current flux, hardness, broad-band variability, power spectral hue, recent slope and elapsed time. Hue summarizes how variability power is distributed across frequencies. Measure the additional value of earlier observations as the history window grows. Include a flexible model using only this matched set of measurements.
3. **Competing physical accounts.** Compare a state model with a changing transition threshold against a model in which fluctuations in the outer flow take time to reach the inner emitting region. Simulate both through the same observation windows. Seek a predicted ordering of variability changes and spectral softening that distinguishes the models on independent systems.

## Research and writing plan

- [ ] Assemble a source and outburst inventory from public RXTE data, beginning with GX 339−4. Record energy bands, detector configurations, dead time, background, usable frequency ranges and gaps. Count independent transitions and failed transitions before setting the model complexity.
- [ ] Define hard-state entry, sustained softening and fading using an independent labelling protocol. Bracket transition times between observations. Treat loss of coverage as censoring, and retain ambiguous outcomes for sensitivity analysis.
- [ ] Reproduce the power spectral hue comparison and the published failed-transition controls. Benchmark against hardness–intensity position, rate of rise, state duration, a model with latent states and a predictor based on observing cadence alone.
- [ ] Fit using observations available at each decision time. Exclude normalization by future peak flux and alignment to a future transition. Hold out complete outbursts, then entire binaries. Evaluate calibrated probabilities, forecast scores and lead time at a fixed false-alarm rate with source-level uncertainty.
- [ ] Test transfer to public NICER observations only where common energy and frequency bands can be calibrated. Match sampling schedules and inject missing observations to assess the influence of extra visits triggered by suspected transitions.
- [ ] If local timing measurements account for the gain, report the shortest adequate observation window and its uncertainty. If model predictions overlap, retain the forecast result without selecting a physical mechanism.
- [ ] Show matched tracks, their separation in predictive space, forecast reliability across sources and the competing models' timing predictions. Archive source selections, label decisions, response files, analysis scripts and data splits.

## Related papers

- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) motivates grouping histories by their future observations.
- [GTT-REN-007 · Hidden memory across switching renewal processes](../../REN-renewal-dynamics/REN-007-switching-renewal/) provides a controlled comparison for state changes. The astronomical transitions here occur spontaneously.
- [GTT-APP-007 · Testing for memory across neutron star bursts, earthquakes and solar flares](../APP-007-incomplete-renewal/) studies what survives a discrete release. This project follows the continuous approach to an uncertain transition.

## Source passages

- [Grand Tensor monograph, history equivalence and predictive states](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L6480-L6515). Agreement over a few forecast horizons establishes only a restricted form of equivalence.
- [Alabarta et al. on failed transitions](https://arxiv.org/abs/2107.10035) and [Lucchini et al. on the evolution of variability before softening](https://arxiv.org/abs/2310.07462) motivate the matched comparison.
- [Yu and Yan on luminosity changes and state transitions](https://arxiv.org/abs/0907.3515) motivates the rate-of-rise control.
- NASA's [RXTE observation archive](https://heasarc.gsfc.nasa.gov/docs/xte/archive.html) and [NICER data archive](https://heasarc.gsfc.nasa.gov/docs/nicer/nicer_archive.html).
