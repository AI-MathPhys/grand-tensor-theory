# Quantitative Renewal Limits under Fast Environmental Mixing

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-008** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Stochastic Processes and their Applications* | 04 of 07 · Temporal studies | 10–20 person-weeks |

**Research programme** · Stochastic averaging and event histories

## Scope

Give a uniform error bound for replacing a marked event process by independent renewal gaps when the environment mixes between events. Determine how many consecutive gaps can be trusted at a prescribed error tolerance.

## Proposed abstract

An event may reset its environment in a way that depends on the entire preceding record. Fast relaxation can nevertheless make subsequent marked gaps nearly independent. We will bound the error using the distribution of the environment conditional on survival, then determine when the accumulation of error is sharp. The calculation will distinguish censoring at a deadline from eventual arrival.

## Research plan

Between events let a finite environment evolve with generator $Q/\varepsilon$, stationary law $\rho$ and total variation mixing bound $M e^{-\gamma t/\varepsilon}$ on zero-mass differences. Let $b_m(a,x)$ be the age-dependent rate for mark $m$, with total rate bounded by $B$. Each event restarts age at zero. The reset may change the law of $x$ according to history while keeping $Q$ and all rates fixed. Average each rate against $\rho$ to define the renewal law $\nu$.

- [ ] Derive the normalized forward equation conditional on no arrival. Isolate the transient from the reset and the bias caused by survival. Check both terms for a two-state chain by matrix exponentiation.
- [ ] Write $\tau=\varepsilon/\gamma$. Couple competing marked hazards to recover the one-gap bound $\delta_T=\min\{1,2MB\tau(1+BT)\}$ through deadline $T$. Include the no-arrival atom. Test a hazard that vanishes throughout a refractory interval.
- [ ] If the total hazard is at least $b_*>0$, verify $\delta=\min\{1,2MB\tau(1+B/b_*)\}$ for the complete gap. Couple conditionally after every matched event to compare $k$ gaps with $\nu^{\otimes k}$ in total variation by $1-(1-\delta)^k$. Invert this bound to give a certified block length.
- [ ] Seek a matching lower bound using early arrivals after extreme resets. Compare a mark that reveals the transient with an uninformative mark and with a delayed hazard. Determine whether a common integrable survival envelope can replace the positive hazard floor.
- [ ] Test a hidden persistent change to the generator as a violation of the hypotheses. Separate fixed-gap, fixed-time and stopped-record comparisons. Release exact joint densities on small cases, reproducible couplings and a table of sharp and conservative regimes.

## Scope and non-overlap

[GTT-REN-006](../REN-006-closed-system-renewal/) asks how renewal arises from a closed physical system. This project assumes a specified classical mixing law. [GTT-OPR-006](../../OPR-operational-reconstruction/OPR-006-predictive-state-limits/) studies the predictive distinctions left at large horizons. Its four-state example can test the bound here. The contribution here is a quantitative approximation of the entire marked block, uniform in the permitted reset history.

## What would justify a separate paper?

Establish an optimal dependence on block length and mixing time in a specified class, or a materially weaker sufficient mixing or tail condition with a failure example. Check what follows directly from existing stochastic averaging and point-process coupling. Retain a loose one-gap estimate as a supporting lemma if it admits no substantive extension.

## Related papers

[GTT-REN-007](../REN-007-switching-renewal/) supplies a test for changing environments. [GTT-REN-010](../REN-010-post-event-survival/) measures survival corrections in a specified post-event ensemble. Compare temporal mixing with the many-partner approximation in the second source below.

## Cross-project validation

For comparison with [GTT-OPR-006](../../OPR-operational-reconstruction/OPR-006-predictive-state-limits/), use the same reset model and report the marked-gap block length, observation horizon and environmental mixing time together. Distinguish a fixed-block approximation from the horizon at which latent preparations become statistically distinguishable.

## Source passages

- `Temporal_Network_Post_Event_State_and_Universality_Programme_V43.tex`, lines 263–395, `ass:fast`, `thm:fast` and `eq:fastjoint`.
- `renewal_preservation.tex`, lines 1483–1522, `thm:main-cavity`. Record which bounds depend on degree and which depend on mixing time.
