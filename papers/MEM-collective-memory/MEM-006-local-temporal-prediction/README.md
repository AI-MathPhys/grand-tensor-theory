# Local Prediction in Partially Observed Temporal Networks

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-006** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *The Annals of Applied Probability* | 07 of 07 · Temporal studies | 14–28+ person-weeks |

**Research programme** · Local inference and memory in temporal networks

## Scope

Determine how much recent, nearby information suffices to predict a specified future event when some participant interactions are hidden. Give an error bound that can be checked from the available record and a procedure for reporting when it fails.

## Proposed abstract

An unobserved event can reset several clocks at once. As a result, the predictive effect of a remote observation may persist even when the immediate neighbors of the target are fully monitored. We will separate the error of inferring past hidden events from the error of omitting possible future interactions outside a finite neighborhood. The resulting predictor should have a stated accuracy and a cost independent of the length of discarded history in a verifiable regime.

## Research plan

Use a finite hypergraph with observed and hidden event labels. Event $f$ has rate $C_f\prod_{v\in f}h_v(a_v)$ and resets the ages of all participants. Fix a future query $U$ over horizon $T$. Retain nearby observed labels, exact event times and intervals with no events. Register which sensors were actually online. Use full-record Bayesian prediction as the reference.

- [ ] Derive the posterior density for lists of hidden events in space and time cells. Enumerate which observed labels enter every retained factor. Include the no-event likelihood and explain how observed resets restrict dependence on unknown starting ages.
- [ ] Bound the change in each conditional law when one exterior cell changes. Form a nonnegative influence matrix $D$ and verify a contraction such as $\|D\|_\infty<1$. Use $(I-D)^{-1}$ applied to boundary errors to obtain bounds $r_j$. Give a computable upper bound using only the supplied observations and model bounds.
- [ ] For a neighborhood of radius $d$, let $K$ contain the final hidden cells needed for its terminal ages. On records with certified resets, compare the full prediction with local posterior sampling followed by dynamics confined to the neighborhood. Target total variation at most $\min\{1,\sum_{j\in K} r_j+\beta(T,d)\}$, where $\beta=L_O B_{\rm loc}T^2 e^{aT}(aT)^d/(d+2)!$. Derive all propagation constants from local rates and incidence sizes.
- [ ] Compare the two exact Bayes predictors separately, allowing $2\beta$ for the two future truncations. Quantify the probability of failing the reset test. Use a rate floor only where it holds. Give a separate guard interval or abstain for refractory sites. Include failures in the unconditional error.
- [ ] Implement an exact small-graph reference and a local conditional sampler. Bound burn-in and sampling error separately from model truncation. Report operations and storage as functions of retained radius, time depth and tolerance while varying the discarded history.
- [ ] Test chain and branching graphs, long silent periods, unavailable sensors and a common hidden reset. Construct a pair of records that agree locally and yield different full predictions when screening fails. Release records, seeds, bounds and timings, including abstentions.

## Scope and non-overlap

[GTT-MEM-002](../MEM-002-decision-memory/) optimizes a memory budget for a later decision. [GTT-MEM-005](../MEM-005-autonomous-self-calibration/) studies a system adapting to changes in its own hardware. Here an observer knows the model and must approximate an entire conditional law using a restricted record. [GTT-OPR-007](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/) works with adjacent retained pairs. The local predictor needs timed observations including silence.

## What would justify a separate paper?

Require a nonvacuous bound for a connected hidden network, a local implementation whose cost is independent of discarded history, and a failure example outside the stated regime. Compare with spatial mixing, filtering stability and local particle filters. If the result requires full hidden labels or access to the exterior record, restrict it to a diagnostic for the full-data model.

## Related papers

[GTT-REN-008](../../REN-renewal-dynamics/REN-008-fast-environment-renewal/) asks when temporal mixing alone permits independent renewal gaps. [GTT-REN-009](../../REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) provides a correlated reset test. [GTT-OPR-008](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) would be needed to add calibrated model uncertainty.

## Cross-project validation

Use the fixed-graph shared-reset model of [GTT-REN-009](../../REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) as a controlled test. Retain its full event trace as the reference and state precisely which observations each local predictor discards. Separate loss due to incomplete logs from spatial or temporal truncation and report the failure probability.

## Source passages

- `Temporal_Network_Post_Event_State_and_Universality_Programme_V43.tex`, lines 12130–12160, `thm:v14boundary`, and 12629–12687, `thm:v15insertion`.
- Same note, lines 12966–13055, `cor:v15forecast`, `cor:v15sampling` and `prop:v15goodprob`, including the qualification for refractory hazards.
