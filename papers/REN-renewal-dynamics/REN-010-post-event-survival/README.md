# Quantitative Universality of Post-Event Survival Laws

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-010** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Statistical Physics* | 06 of 07 · Temporal studies | 12–24+ person-weeks |

**Research programme** · Survival laws and fluctuation estimates

## Scope

Characterize when fluctuations of the total hazard after an event give a predictable correction to survival. Determine how much of that correction an observer can identify from recorded events and controlled changes of intensity.

## Proposed abstract

At a fixed horizon the probability of no further event is a Laplace transform of the exposure accumulated with the focal event suppressed. Its first two moments alone need not fix that transform. We will derive a quantitative variance correction in a class of small independent contributions, test how dependence changes the result and construct observable uncertainty intervals under controlled attenuation. The paper will report separately the errors from preparation, fluctuations, incomplete observation and sampling.

## Research plan

Fix a post-event preparation and horizon $t$. Let $X$ be the integrated focal hazard on the suppressed-event path, $m=\mathbb E X$, $v=\operatorname{Var}X$ and $S=\mathbb E e^{-X}$. Define the reference survival and the distribution seen at event times before comparing systems. Show when this path representation is valid.

- [ ] Reproduce two obstructions. Construct exposures with identical means and variances but different survival. Then match an entire mixed-rate survival curve by a deterministic age-dependent hazard and compare the latent variances.
- [ ] For $X=d+\sum_j X_j$ with independent nonnegative contributions of support diameter at most $\rho$, derive upper and lower bounds on $(\log S+m)/v$ tending uniformly to $1/2$ as $\rho\to0$ for $v>0$. Handle $v=0$ by continuity of the unnormalized statement. Find extremal examples.
- [ ] Allow bounded clusters of dependent terms and seek a remainder in terms of cluster size or joint cumulants. Use a common random reset as a stress test. Check independence under the post-event law even when it holds at a random clock time.
- [ ] With $X\le L$, attenuate the focal hazard after preparation by $c$ and $2c$ while preserving the environment and observation law. From survival probabilities $p,q$ verify $(q-p^2)/c^2\le v\le e^{2cL}(q-p^2)/c^2$. Propagate joint confidence intervals and choose $c$ to balance bias against noise. Test a control that also disturbs the environment.
- [ ] Derive simultaneous event-conditioned intervals from a dependent trajectory under explicit mixing or regeneration conditions. Require independent evidence that the measured reset and fluctuation proxies bound the latent terms. Evaluate coverage, width and ranking on held-out domains.
- [ ] Reproduce the working note's reported proxy failures on earthquake and quantum records if the frozen data are available. Keep the reported 94.3% coverage and rank correlation of $-0.034$ as diagnostics to audit. Release scripts and a failure table, labeling simulations and external observations separately.

## Scope and non-overlap

[GTT-REN-005](../REN-005-renewal-interchange/) studies collective count fluctuations. [GTT-OPR-005](../../OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/) optimizes a collective instability threshold. Here the target is the survival curve of a focal event under a specified preparation. [GTT-OPR-007](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/) treats missed observations. Deleting an event from a record leaves physical hazards unchanged and cannot substitute for the attenuation experiment.

## What would justify a separate paper?

Require a uniform error estimate beyond a pointwise Taylor expansion and either a sharp dependence boundary or a usable identification interval with demonstrated coverage. Compare with frailty models, cumulant inequalities and point-process inference. A fitted proxy with good average coverage cannot establish a universal physical bound.

## Related papers

[GTT-REN-008](../REN-008-fast-environment-renewal/) supplies a temporal mixing comparison. [GTT-OPR-004](../../OPR-operational-reconstruction/OPR-004-shared-event-identification/) tests how interventions identify shared physical events. [GTT-MEM-006](../../MEM-collective-memory/MEM-006-local-temporal-prediction/) estimates conditional forecasts from partial records.

[GTT-REN-011](../REN-011-fractional-extinction/) treats a singular nonlinear memory equation. Its endpoint is the first zero of a trajectory, a different observable from survival after a marked event.

## Cross-project validation

Use [GTT-OPR-007](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/) as a matched observation-only control: changing detected events is different from changing the physical intensity after preparation. Feed the declared observation error budget into [GTT-OPR-008](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) if making a calibrated prediction claim.

## Source passages

- `Temporal_Atlas_Quantitative_Universality_Programme_V10.tex`, lines 228–272 and 480–522, `thm:twomoment` and `thm:tube`. See lines 628–740 for `thm:nonident`, `ass:attenuation` and `thm:twolevels`, and lines 8663–8680 for `thm:a10main`.
- `Combined_Reset_Fluctuation_Observation_Bound.tex`, lines 81–117, `eq:identification` and `thm:combined`, and 121–157 for the empirical checks and failed proxy substitutions.
