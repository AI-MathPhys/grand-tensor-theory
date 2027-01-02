# Predicting the recovery of memory after rejuvenation in spin glasses

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-014** · [Collective Memory](../../MEM-collective-memory/) · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Find cooling histories that yield indistinguishable magnetic responses at low temperature and determine which measurements taken before reheating can predict how strongly the glass will recall its earlier state.

## Scope

A spin glass can resume an earlier relaxation process after cooling has made it appear young again. Existing work relates this behaviour to correlations on several spatial scales. We will test which features of that structure are needed to predict the response to an unseen temperature cycle. The main comparison concerns magnetic spin glasses. Extending the conclusion to other disordered materials would require a separate test with a comparable preparation and readout.

## Proposed abstract

Cooling a spin glass can restart its magnetic relaxation even though reheating reveals a memory of its earlier age. Several growing length scales help explain how these effects coexist, yet it remains unclear how much of the eventual recovery can be predicted while the glass still appears young. We propose to prepare simulated glasses along different thermal paths that leave them with nearly identical magnetic responses at the same low temperature. By returning them to a common temperature, we will test whether the spatial pattern of rearrangements during cooling predicts which histories remain distinguishable. We will then use published magnetic measurements to assess whether a weak probe could reveal the same distinction without appreciably changing the memory. A successful prediction would connect the microscopic changes that preserve a memory with an experimental way to detect it before reheating reveals its presence.

## Core pillars

1. **Two preparations, one test.** Vary the duration and order of intermediate cooling stops. Match the final temperature and a specified window of magnetic relaxation within a tolerance fixed from repeatability. Reheat both preparations identically and measure the difference between their recovery curves.
2. **A hierarchy of predictors.** Compare effective age, a model based on changes in correlated volume and a model that tracks which regions rearrange across temperatures. Estimate these quantities before the return. Hold out entire temperature schedules to test whether a predictor transfers beyond the protocol used to fit it.
3. **A practical readout.** In simulation, branch identical saved configurations into a weak magnetic probe and an unperturbed return. Test whether an additional response measurement can recover the predictive gain of spatial information and quantify how much the probe itself changes subsequent memory.

## Research and writing plan

- [ ] Reconstruct the published isothermal, cooling and return curves from the Janus figure archive. Record which points are experimental, which are simulated and where only averages are available. Treat published curves as benchmarks and reserve independent simulations for new protocol tests.
- [ ] Simulate the three-dimensional Edwards–Anderson Ising model with independent disorder samples and thermal replicas. Establish a range of system sizes and waiting times where both rejuvenation and recovery are measurable and the correlation lengths remain small relative to the box.
- [ ] Define a primary recovery measure from the time of the peak in the magnetic relaxation rate after return, relative to an isothermal control. Set rules for unresolved peaks. Choose matched histories using training runs alone and repeat them on new disorder samples.
- [ ] Compare the measured return with the strongest established volume and multiscale predictions. Quantify uncertainty across disorder samples and repeat the analysis under changes in probe strength, cooling rate, size and observation window.
- [ ] If the same histories cannot be matched on a bulk response, report the attainable precision. If existing predictors explain recovery at that precision, bound the gain from spatial detail. Avoid attributing a residual to a unique microscopic mechanism.
- [ ] Build the narrative around overlapping low-temperature responses followed by the common return. Show the corresponding spatial rearrangements, the predictions for unseen cycles and the limits of the comparison with magnetic measurements. Archive thermal schedules, simulation code and analysis scripts.

## Related papers

- [GTT-MEM-003 · When reading a memory renews it](../../MEM-collective-memory/MEM-003-renewal-by-reading/)
- [GTT-MEM-008 · Historical Information, Collective Order and Memory Lifetimes](../../MEM-collective-memory/MEM-008-historical-information/)
- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/)

## Source passages

- [Grand Tensor monograph, predictive information and first loss of a memory](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L128705-L128729). The distinction motivates measuring how a memory returns after heating separately from how long it stayed detectable during cooling.
- [*Memory and rejuvenation effects in spin glasses are governed by more than one length scale*](https://doi.org/10.1038/s41567-023-02014-6) and the [Janus figure data and plotting scripts](https://github.com/janusII/Rejuvenation_memory) provide the reference thermal protocols and length scales.
- [*Memory and rejuvenation in glassy systems*](https://doi.org/10.1103/PhysRevB.110.L060411) tests a correlated-volume model against copper–manganese susceptibility measurements.
- [*Quantifying Memory in Spin Glasses*](https://arxiv.org/abs/2307.02224) compares definitions of memory across experiments and simulations.
