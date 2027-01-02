# Testing for memory across neutron star bursts, earthquakes and solar flares

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-007** · [Renewal Theory and Stochastic Dynamics](../../REN-renewal-dynamics/) · [Operational Reconstruction and Response Theory](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature* | *Nature Physics* |

**First objective.** Determine whether the history preceding a thermonuclear burst helps predict the next burst once the latest release and the measured accretion conditions are known.

## Scope

A short interval between two bursts can reflect fuel left behind by the first, a change in the supply of fuel, or a gap in the observing record that distorts the comparison with longer intervals. Start with neutron stars, where a proposed mechanism makes predictions about both recurrence and energy release. Then use earthquakes and solar flares to test which features of the inference survive a change of physical mechanism. Compare the systems through the information their histories retain, allowing their physical clocks and energy scales to differ.

## Proposed abstract

An abrupt release of energy can leave a system with enough stored energy to trigger another event soon afterwards. Yet a cluster of events can also arise when the external driving rate changes. Distinguishing these explanations requires a test of what the system retains across a release. We propose to compare neutron star bursts with similar fluence and accretion conditions but different histories of prior burning. By following both the timing and the strength of the next burst, we will test predictions of incomplete fuel consumption against models in which the fuel supply alone varies. Earthquake and solar flare catalogues offer independent tests of how much apparent memory can be explained by triggering, changing activity and missing events. Establishing where earlier history improves prediction would help identify which physical variables a model must carry from one release to the next.

## Core pillars

1. **A measurable reset criterion.** At the end of each event, compare forecasts from the most recent event and measured conditions with forecasts that also use earlier events. Score the next waiting time and event size jointly. The ideal gain in expected log score equals conditional mutual information. A fitted gain measures the difference between the tested forecasting models and can reflect their approximation errors.
2. **A physical test on neutron stars.** Simulate complete and partial burning under matched accretion histories. Before looking at test data, identify the combinations of previous waiting time and fluence for which the models predict different distributions of the next burst's delay and fluence. Propagate bolometric corrections and uncertainty in the accretion proxy.
3. **Independent tests of the explanation.** Compare Southern California earthquakes with a spatial aftershock model and solar flares with a model that allows active periods to vary in intensity. Estimate the effect of older history within each system. A common mechanism would require a separate quantitative prediction that transfers between systems.

## Research and writing plan

- [ ] Pair MINBAR bursts with observation windows, identify duplicate detections and count usable sequences by source. Estimate power from contiguous coverage before choosing a history length. Treat interruptions as censoring and simulate undetected intervening bursts.
- [ ] Fix a joint score, horizons and a practically meaningful gain. Use time-ordered test blocks and reserve entire sources for transfer. Compare renewal, variable-rate, latent-state and incomplete-burning models with comparable tuning budgets and information available at the forecast time.
- [ ] Replay each model through the observing schedule. Measure false positives and detection power under changing sensitivity, heterogeneous sources and correlated outages. Estimate uncertainty by resampling independent sources or sufficiently long time blocks.
- [ ] Freeze seismic regions and magnitude thresholds, vary catalogue completeness after large shocks and compare with earthquake triggering forecasts. Reconstruct flare lists from irradiance using multiple background and event-merging rules. Test whether a mixture of active regions can reproduce the apparent effect.
- [ ] If the history gain disappears under credible controls, bound its detectable size. If only neutron stars pass, narrow the physical claim to burst recurrence. Consider repeating fast radio bursts only if exposure and detection efficiency permit the same test.
- [ ] Build figures around matched burst histories, the predicted joint delay and fluence distributions, recovery under missing data and the independent archive comparisons. Archive catalogue versions, selection rules, simulation seeds and failed tests before writing.

## Related papers

- [GTT-REN-001 · Detecting marked renewal from consecutive waiting times](../../REN-renewal-dynamics/REN-001-two-gap-renewal/) provides a benchmark under explicit rank and hidden-state assumptions.
- [GTT-REN-010 · Quantitative Universality of Post-Event Survival Laws](../../REN-renewal-dynamics/REN-010-post-event-survival/) studies how a fluctuating rate changes survival after a release.
- [GTT-OPR-007 · Observation Renormalization and the Identifiability of Temporal Memory](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/) isolates the effects of missed events.

## Source passages

- [Grand Tensor monograph, passive test for marked renewal](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L99123-L99136). Check its assumptions separately for each observation model.
- [MINBAR burst and observation archive](https://burst.sci.monash.edu/) and [Keek and Heger's model of short recurrence through fuel mixing](https://arxiv.org/abs/1706.00786).
- [Southern California Seismic Network catalogue](https://service.scedc.caltech.edu/eq-catalogs/date_mag_loc.php) and [Ogata's point-process models and residual diagnostics](https://doi.org/10.1080/01621459.1988.10478560).
- [NOAA science-quality GOES X-ray irradiance records](https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ncei.swx%3Agoes_sem-xrs-sci).
