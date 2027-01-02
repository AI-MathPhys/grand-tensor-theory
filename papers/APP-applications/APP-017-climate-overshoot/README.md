# The memory of climate overshoot

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-017** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature* | *Nature Climate Change* |

**First objective.** Identify which measurements of the ocean, taken when a period of warming ends, can replace knowledge of the earlier temperature overshoot in forecasts of North Atlantic recovery.

## Scope

Two simulations can reach similar surface temperatures after following different paths through a warming episode. Their oceans may still differ in where they store heat and fresh water. The primary outcome is the subsequent evolution of Atlantic overturning circulation. Regional sea level provides a second test of whether a summary chosen for one outcome transfers to another. Comparisons will distinguish experiments prescribing atmospheric carbon dioxide from those prescribing emissions, since equal emissions can leave different concentrations.

## Proposed abstract

Removing carbon dioxide from the atmosphere after a period of excess warming can bring surface temperatures back towards an earlier level while the ocean continues to adjust. For projections of regional recovery, the challenge is to know which traces of past warming still matter once the present climate has been measured. We propose to compare simulated climates that reach similar surface conditions after overshoots of different duration and magnitude. Under common future forcing, we will test how well the distribution of heat and salt with depth predicts the recovery of Atlantic circulation and whether knowing the earlier warming trajectory adds useful information. We will then examine how well the same measurements anticipate regional changes in sea level. Identifying where these predictions agree across climate models could guide ocean monitoring and clarify which consequences of a temporary overshoot remain predictable after surface temperatures fall.

## Core pillars

1. **A common future.** Compare recovery distributions over a fixed interval following the return to a specified forcing level. Require agreement of future forcing trajectories to a declared tolerance. Rising and falling branches at the same carbon dioxide concentration illustrate hysteresis but do not meet this test by themselves.
2. **The ocean as a record.** Begin with atmospheric concentration, global surface temperature, their recent trends and current overturning strength. Compare the additional value of peak warming and time above a threshold with that of upper and deep ocean heat content and subpolar salinity. Use a low-dimensional ocean model to construct pairs with equal bulk heat content and different vertical profiles.
3. **A test of sufficiency.** Choose a small set of measurements on training simulations. Estimate the remaining forecast gain from the overshoot history on independent trajectories. Declare practical equivalence only if the uncertainty interval excludes a prespecified meaningful gain at the chosen horizon.

## Research and writing plan

- [ ] Inventory the NorESM2 overshoot runs, carbon removal experiments and corresponding control simulations. Record model families, forcing schedules, branch dates, ensemble sizes, available ocean fields and the length of the common recovery period.
- [ ] Fix a latitude, depth range and averaging window for the overturning index. Correct model drift against controls. State the sea level reference and keep dynamic and global thermal expansion contributions separate.
- [ ] Check overlap in present conditions within each model. If suitable pairs are scarce, use controlled simulations of coupled ocean layers for the matched experiment and reserve the climate archives for testing its observable predictions.
- [ ] Compare persistence, a surface-only energy balance model, a model with ocean layers and a predictor using the full observed history. Hold out entire pathways and then model families. Estimate internal variability from control segments and ensemble spread.
- [ ] Test whether the ranking of measurements survives changes in matching tolerance and horizon. If no summary transfers, report which models disagree and test whether different mixing or freshwater responses explain the disagreement.
- [ ] Show the matched surface trajectories above the corresponding ocean profiles, then compare circulation and sea level forecasts. Archive variable identifiers, forcing histories, masks, matching diagnostics and the cases excluded for insufficient overlap.

## Related papers

- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) supplies the criterion for comparing histories through their future responses.
- [GTT-APP-013 · Predictive geometry of accretion state transitions in black hole binaries](../APP-013-accretion-state-transitions/) studies spontaneous changes in accretion. Here the recovery experiment requires a specified future forcing.
- [GTT-APP-024 · Predictive memory and the limits of flood forecasting](../APP-024-flood-forecasting/) tests how much catchment storage measurements can replace past weather records over much shorter horizons.

## Source passages

- [Grand Tensor monograph, finite-horizon response](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L139501-L139537). Extend the deterministic comparison to ensembles with explicitly matched forcing.
- [Schwinger and colleagues on overshoot magnitude and duration](https://esd.copernicus.org/articles/13/1641/2022/) and the [NorESM2 simulation archive](https://doi.org/10.11582/2022.00012) provide the first comparison across pathways.
- [CanESM5 carbon dioxide removal experiment](https://catalogue.ceda.ac.uk/uuid/7e86c0e96b094eaaa3893c7cf0e283ff/) documents a concentration-driven trajectory. Check the available stabilisation period before selecting horizons.
- [Atlantic overturning and the cooling hiatus during carbon removal](https://doi.org/10.1029/2021EF002165) motivates the circulation target.
