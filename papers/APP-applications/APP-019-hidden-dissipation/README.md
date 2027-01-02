# The thermodynamic cost of hidden memory

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-019** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Renewal Theory and Stochastic Dynamics](../../REN-renewal-dynamics/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Determine how much entropy production a partial record can certify and which additional measurement most improves that bound for a fixed observation budget.

## Scope

Consider a driven system observed through a detector that merges several physical states. A visible trajectory can be statistically reversible even when the underlying dynamics carry a current. The study will distinguish the dissipation required by a measured record from the additional dissipation of a particular microscopic model. Its central comparison is between observing the same variable for longer and occasionally resolving another variable. Any energy interpretation will state the reservoirs, driving protocol and time-reversal convention.

## Proposed abstract

Small physical systems often dissipate energy through motions that are inaccessible to the observer. Watching a particle for longer can reveal subtle departures from equilibrium, but some currents may remain invisible for as long as the same coordinate is measured. We propose to determine when this ambiguity persists and how to design an observation that resolves it. Starting with stochastic networks whose visible trajectories agree despite different internal currents, we will compare the least dissipation compatible with a record before and after a second measurement becomes available. We will then use optical trapping experiments to assess when occasional measurements of force reveal more about the drive than a longer record of position alone. Connecting the physical origin of hidden currents to the information supplied by each measurement could guide the design of experiments that have limited access to the mechanisms consuming energy.

## Core pillars

1. **An exact ambiguity.** On a four-state ring, give clockwise and anticlockwise jumps positive rates with a fixed sum. A detector reporting only site parity sees an alternating process with the same exponential holding times at every bias. At stationarity, equal rates give equilibrium while unequal rates drive a current. Verify that two suitably timed observations of the full site can reveal its direction.
2. **A lower bound with stated assumptions.** Minimise stationary entropy production over generators consistent with measured word probabilities, sampling times and uncertainty. Vary the allowed number of hidden states and rate bounds. Compare the infimum with the time-reversal asymmetry of the observed paths. An example that fits the data gives an upper bound on this infimum. A positive lower bound requires a separate argument.
3. **The value of a second observable.** Compare longer records, faster sampling and occasional access to a second channel at matched costs. In the switching-trap data, withhold force, reveal it at specified times and compare the resulting estimates with a reference using both channels. Check how force was reconstructed and account for any shared measurement errors.

## Research and writing plan

- [ ] Derive the complete parity law, stationary current and entropy production of the ring. Vary the interval between full readings and identify sampling intervals that obscure direction. Repeat with finite resolution and missed jumps.
- [ ] Extend the comparison to partially observed networks with non-exponential visible waiting times. Benchmark against path reversal, waiting-time statistics and bounds based on measured currents. Check equilibrium models with memory as negative controls.
- [ ] Preselect measurement schedules on simulated or training records. Include a random schedule and charge any adaptive rule for the observations used to trigger it. Evaluate probe responses in simulation when the experimental archive lacks a controlled perturbation.
- [ ] Audit trap calibration, force units, bandwidth, stationarity and the reversal of the external drive. Reproduce the published variance-based estimate before masking channels. Establish separately which bounds extend from jump processes to the measured diffusion.
- [ ] Hold out entire traces and switching frequencies. Quantify uncertainty by independent runs and long blocks. If differences are explained by bandwidth or calibration, report the conditions under which the added channel gives no detectable gain.
- [ ] Show the indistinguishable parity records and their hidden currents, then the bound as a function of observation cost and the experimental comparison. Archive generators, certificates, measurement masks and reference calculations.

## Related papers

- [GTT-OPR-009 · Orientation, Irreversibility and Hidden Memory in Noisy Predictive Dynamics](../../OPR-operational-reconstruction/OPR-009-record-orientation/) studies what the orientation of observed records reveals about hidden dynamics.
- [GTT-REN-012 · Degenerate Currents and Quantitative Response Completeness in Nonreversible Markov Chains](../../REN-renewal-dynamics/REN-012-degenerate-currents/) concerns current fluctuations. Here the objective is a thermodynamic bound over all compatible models.
- [GTT-APP-008 · Predictive memory and the arrow of time in turbulent pair dispersion](../APP-008-turbulent-irreversibility/) asks whether history improves predictions of turbulent dispersion. Predictive gain by itself is insufficient evidence of dissipation.

## Source passages

- [Grand Tensor monograph, coarse and hidden entropy production](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L194546-L194561) gives a decomposition for a Markov projection. Check that assumption before extending the calculation to other detectors.
- [Grand Tensor monograph, prediction and dissipation](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L130617-L130626) explains why missing predictive information needs a separate physical interpretation.
- [Dissipation from stationary trajectories](https://arxiv.org/abs/1004.2831) and [hierarchical bounds from partial information](https://arxiv.org/abs/1708.06769) supply comparison methods.
- [Variance sum rule experiment and data](https://doi.org/10.5061/dryad.h44j0zpsw). Use the switching-trap files with simultaneous position and force records.
