# Predictive memory and the limits of flood forecasting

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-024** · [Collective Memory](../../MEM-collective-memory/) · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Water* | *Nature Communications* |

**First objective.** Establish when an observation of groundwater or snow storage can replace weeks of weather history in forecasts of river peaks, and how that trade-off changes between catchments.

## Scope

Similar river flows can precede very different responses to rainfall. A rapidly draining hillside and a catchment fed by deep groundwater offer distinct reasons for this dependence on the past. The main experiment will compare storms within the same catchment, then test whether the inferred memory requirements transfer to other regions. The analysis separates retrospective experiments with known rainfall from genuine forecasts issued before the rain falls.

## Proposed abstract

Rivers carrying the same amount of water before a storm can respond very differently to the rain that follows. Some of this variation reflects water stored in the catchment over previous weeks or seasons, yet the length of record needed to anticipate a flood remains uncertain. We propose to compare storms that begin at similar flows and deliver similar rainfall after different spells of wet or dry weather. Across catchments in Britain and the United States, we will test when a measurement of stored water can replace a longer history of precipitation and temperature. We will then examine whether the same information improves estimates of peak flow when future rainfall is uncertain. Identifying where records and measurements can substitute for one another could help explain why forecasting methods transfer poorly between river basins and where additional observations would be most valuable.

## Core pillars

1. **A comparison at equal forcing.** Match storms on current discharge, recent flow trend, season and storm characteristics. Use the realised rainfall sequence only in the retrospective comparison. Compare peak discharge and lag to peak over a fixed horizon, accounting for uncertainty in areal rainfall.
2. **The history needed for a forecast.** Extend the input window from recent hours to prior seasons. Estimate the shortest window whose peak-flow forecasts remain within a prespecified score tolerance of the longest supported record. Test whether adding groundwater levels or snow observations shortens that window. Distinguish direct measurements from storage estimated using earlier weather.
3. **Transfer between basins.** Predict how the value of longer records varies with geology, drainage and snow regime. Test this prediction in unseen regions. Compare it with a catchment model that stores water in fast and slow reservoirs and with a flexible model that learns from past observations.

## Research and writing plan

- [ ] Inventory observed flow, precipitation, temperature and groundwater coverage in CAMELS-GB v2 and CAMELSH. Verify units, time zones, reporting delays, gauge changes and high-flow quality flags. Keep simulated flows separate from observations.
- [ ] Define storm boundaries, high-flow thresholds and forecast horizons using training years. Group overlapping storms and nested catchments so the same event cannot appear on both sides of a split. Stratify regulated and snow-dominated basins.
- [ ] Compare persistence, an antecedent precipitation index, a conceptual rainfall–runoff model and a recurrent predictor. Match training data and tuning effort across windows. Reset or document all hidden states so a short-window model cannot inherit an unreported longer history.
- [ ] Hold out later wet seasons, entire river networks and a second country. Report peak errors, reliability of exceedance probabilities and the uncertainty in the shortest adequate window. Resample storms and basins, including years with few large events.
- [ ] Replay forecasts using only inputs available at issue time. Where archived weather forecasts are unavailable, label the comparison as conditional on observed forcing. Compare archived stage forecasts only against observations in matching units and at matching gauges.
- [ ] Test whether the apparent benefit of storage persists after controlling for rainfall uncertainty and missing observations. If it disappears, identify the monitoring conditions that produced it. Limit any recommendation to the regimes represented in the data.
- [ ] Show matched storm hydrographs, the change in error with record length and a map of where the added measurement helps. Archive event identifiers, gauge exclusions, issue times and the regional splits.

## Related papers

- [GTT-MEM-002 · Predictive complexity, decision memory and behavioral utility](../../MEM-collective-memory/MEM-002-decision-memory/) motivates specifying the cost of a forecast error before measuring the value of a longer record.
- [GTT-OPR-007 · Observation Renormalization and the Identifiability of Temporal Memory](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/) concerns the effects of missing observations and motivates the gauge coverage checks.
- [GTT-APP-017 · The memory of climate overshoot](../APP-017-climate-overshoot/) studies long-term ocean recovery. The catchment comparison uses repeated storms and short forecast horizons.
- [GTT-APP-007 · Testing for memory across neutron star bursts, earthquakes and solar flares](../APP-007-incomplete-renewal/) tests dependence across energy releases. Here rainfall supplies a measured external input that must be controlled.

## Source passages

- [Grand Tensor monograph, predictive information lost with a shorter record](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L14221-L14235). Adapt the comparison to seasonal, externally driven forecasts and evaluate the chosen loss out of sample.
- [Antecedent conditions and runoff during European floods](https://www.sciencedirect.com/science/article/pii/S002216942300954X) provides the comparison among storage proxies.
- [CAMELS-GB v2 data](https://doi.org/10.5285/9a46d428-958f-4ac1-86eb-94eee70c0955) and [dataset description](https://essd.copernicus.org/articles/18/4345/2026/essd-18-4345-2026.html) document river flows, groundwater wells and landscape attributes across Britain.
- [CAMELSH US archive](https://zenodo.org/records/16763144) distinguishes observed discharge, modelled flow and archived water-stage forecasts. Check their overlap by site before scoring.
