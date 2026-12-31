# Robust Certification of Predictive Dynamics from Finite Calibration Data

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-008** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Electronic Journal of Statistics* | 03 of 07 · Temporal studies | 12–24+ person-weeks |

**Research programme** · Finite experiments and controlled prediction

## Scope

Determine when a finite panel of experimental records can certify a calculation that substitutes a fresh preparation for an unread physical reset. Allow the subsequent choice of actions to depend on all recorded outcomes.

## Proposed abstract

Calibration gives noisy probabilities for a finite list of action and outcome sequences. The intended prediction can involve much longer feedback experiments. We will derive a confidence bound on the error of a signed reconstruction of the fresh experiment and characterize its dependence on the conditioning of the measured panel. We will also quantify the cost of relaxing the assumed upper bound on observable dimension.

## Research plan

For a finite alphabet of allowed actions and outcomes, measure prefix–suffix probabilities $H_{ij}=\Pr(u_i v_j)$ and inserted-symbol panels $(H_s)_{ij}=\Pr(u_i s v_j)$ under the corresponding action sequences. Include the empty suffix. Charge the probability of reaching each prefix. Specify the preparation, unread reset, composite actions and admissible feedback policies before collecting data.

- [ ] Separate two assumptions. An invertible $d\times d$ panel witnesses at least $d$ dimensions. A bound of at most $d$ on the full controlled probability matrix needs an independent justification. Give one physical example where that bound is available.
- [ ] Reproduce the exact reconstruction on a two-state reset model. With simultaneous entrywise confidence intervals, propagate errors through both inversions in the reset calculation. Return an inconclusive result if either inverse margin vanishes. Account for selection of the panel with a held-out sample or a simultaneous bound.
- [ ] For every policy and bounded continuation query $|f|\leq1$, bound the absolute error between the desired expectation and its signed estimate. Track the cost of negative coefficients and rare prefixes. State when a single substitution has a horizon-independent bound and derive a separate bound for repeated substitutions.
- [ ] Add a hidden branch entered with probability at most $\epsilon$ per opportunity. Couple $N$ adaptive opportunities up to first entry to bound observed separation by $1-(1-\epsilon)^N$. Construct a delayed query that can amplify the discrepancy. Compare with the rate obtained under a uniform bound on residual prediction error after each reachable history.
- [ ] Test the dimension assumption with held-out augmented minors and Schur residuals. Report rejections, inconclusive cases and coverage separately. Release simulated word tables, interval arithmetic checks and an adversarial policy search.

## Scope and non-overlap

[GTT-REN-007](../../REN-renewal-dynamics/REN-007-switching-renewal/) asks which switches reveal memory. Keep that design fixed here. [GTT-REN-001](../../REN-renewal-dynamics/REN-001-two-gap-renewal/) treats consecutive passive gaps. [GTT-OPR-001](../OPR-001-minimal-history-representations/) identifies exact representations for specified responses. This paper must convert finite measurement uncertainty into a guarantee on unmeasured controlled predictions. A small empirical singular value alone provides no upper bound on hidden capacity.

## What would justify a separate paper?

Require a finite-sample guarantee with explicit failure probability, a usable confidence radius on a nontrivial model and a lower bound showing why one scope or conditioning assumption matters. Compare with spectral learning of controlled processes and robust system identification. If the guarantee covers only the original switch statistic, contribute it to [GTT-REN-007](../../REN-renewal-dynamics/REN-007-switching-renewal/).

## Calibration stress test with signed interpolation

Choose calibration nodes and a target response before fitting a linear predictor. For coefficients $b_j$ and independent bounded errors $|e_j|\le\epsilon$, record the worst aligned error $\epsilon\sum_j|b_j|$. Compare predictors with the same exact calibration fit and different coefficient norms. For physical experiments, optimize again under the joint constraints on admissible records. The rectangular error bound can be conservative.

Use [ANT-004](../../ANT-analytic-number-theory/ANT-004-positive-spectral-interpolation/) for normalized moment costs and [ANT-005](../../ANT-analytic-number-theory/ANT-005-gaussian-weil-evolution/) for a finite-jet counterexample. The arithmetic draft's `prop:filter-normalization-cost` and `obs:pick-hidden-pole` supply the controls. A rational perturbation becomes a physical counterexample only after verifying admissibility in the experimental model.

## Related papers

[GTT-OPR-006](../OPR-006-predictive-state-limits/) tests sensitivity to growing horizons. [GTT-QIN-005](../../QIN-quantum-information/QIN-005-sequential-quantum-memory/) concerns physical sequential memory cost. [GTT-MEM-005](../../MEM-collective-memory/MEM-005-autonomous-self-calibration/) studies how a device calibrates itself during operation.

[GTT-OPR-009](../OPR-009-record-orientation/) propagates channel uncertainty to the sign of a loop of record transports. The reserve project [GTT-QIN-007](../../QIN-quantum-information/QIN-007-predictive-screens/) asks when restricted calibration also guarantees recovery of a quantum code.

## Cross-project validation

Use the same declared preparation and intervention when comparing the observation model in [GTT-OPR-007](../OPR-007-observation-renormalization/) with the physical intensity in [GTT-REN-010](../../REN-renewal-dynamics/REN-010-post-event-survival/). Propagate calibration errors to the future controlled prediction, with the observation window, censoring, missing labels and failure probability recorded separately.

## Source passages

- `Temporal_Grand_Tensor_Predictive_State_Bridge_Programme_V41.tex`, lines 29244–29308, `ass:b41capacity`, and 29435–29454, `thm:b41robust`, for the observable panels and the two margins.
- Same note, lines 29566–29763, `thm:b41ranktest` and the limits of held-out tests for the rank assumption.
