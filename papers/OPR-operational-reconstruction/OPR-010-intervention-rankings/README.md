# Hidden Temporal Dependence Can Reverse the Ranking of Network Interventions

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-010** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review E* |

**First objective.** Find the least costly observations that determine which of two network interventions gives a higher probability of success by a deadline.

## Scope

Two schedules use the same number of links. Which schedule is more likely to produce at least one successful contact? Compare them under a common law of opportunities. The available records may describe every pair over time without allowing the observer to join different pairs' records by identity and date.

The first model assumes that the schedule leaves the underlying opportunities unchanged. When actions affect later participation, both schedules must instead be evaluated using the same model of how people respond to an action. [GTT-REN-013](../../REN-renewal-dynamics/REN-013-access-under-turnover/) studies that case.

## Proposed abstract

Choosing between two interventions can require less information than predicting the outcome of either one. With one opportunity, an unknown group probability can cancel from the difference between two policies. With repeated opportunities, the same cancellation can fail because the value of a later contact depends on who has already succeeded. We construct two populations with identical distributions for every pair's complete history and opposite rankings of two equal-cost schedules. A continuous-time model gives the largest possible reversal when individual and pair event rates are fixed conditional on the entire past. We then ask which group observations can certify the better schedule at least cost. The proposed design compares additional pair records, targeted follow-up and randomized exposure measurements under a common budget.

## A ranking reversal in two windows

Three participants have binary availability $X_t,Y_t,Z_t$ in window $t$. Policy $X$ opens links $XY$ and $XZ$. Policy $Y$ opens $XY$ and $YZ$. A link succeeds if both endpoints are available. Write $A_t=X_t(Y_t\lor Z_t)$ and $B_t=Y_t(X_t\lor Z_t)$ for the two success indicators.

For one window, $A_t-B_t=Z_t(X_t-Y_t)$, so two pair probabilities determine the ranking. For success by the end of the second window, the [constructed laws](research-archive/README.md) give the following exact probabilities.

| Observation horizon | Policy X | Policy Y | X minus Y |
| --- | ---: | ---: | ---: |
| First window in either population | 38.000% | 37.000% | +1.000 pp |
| Both windows in population 1 | 62.500% | 59.375% | +3.125 pp |
| Both windows in population 2 | 60.000% | 61.875% | −1.875 pp |

The populations agree on every four-bit marginal of the six availability bits. They even agree on the law of each second-window pair conditional on the entire first window. The hidden difference concerns when all three participants become available together. These numbers come from a finite model.

## Optimal observation design

Let $D_1=A_1-B_1$. When every second-window pair consists of two independent fair bits conditional on the first window, the contrast in success probabilities is

$$
\Delta=\tfrac12\mathbb E[D_1]+\mathbb E[D_1 X_2 Y_2 Z_2].
$$

Only first windows in which exactly one policy would succeed contribute to the second term. If the first-window records are available, follow up those cases and record whether all three participants are available together next time. In the example this selects one quarter of the first windows.

Let $n_s$ be the number of independent follow-ups in group $s$. Write $w_s=\Pr(D_1=s)$, $s\in\{-1,1\}$, with known weights and cost $c_s$ per record. Weight each group’s observed frequency of triple availability by $s w_s$ and add the two terms. The worst-case variance of this estimate at fixed sample sizes is $(3/16)\sum_s w_s^2/n_s$. The continuous allocation is proportional to $w_s/\sqrt{c_s}$ under a fixed cost budget. This benchmark assumes that selecting the groups is free. The full design must charge for screening, linking records, missing observations and estimating the weights.

## Research plan

- [ ] Characterize when the interval of the policy difference excludes zero even though the two separate outcome intervals overlap. Construct a common feasible law at each endpoint.
- [ ] Check the sharp continuous-time bound and extend it to unequal rates, overlapping groups and history-dependent waiting times.
- [ ] Derive a lower bound on the cost of certifying the sign at a prescribed error probability. Compare fixed allocations with sequential sampling that can stop or report an unresolved ranking.
- [ ] Compare more pair histories, synchronized group records and randomized exposure probes at equal cost. State which response assumptions allow a probe to inform the original decision.
- [ ] On held-out cohorts, hide higher-order records, choose a policy and then reveal the missing observations. Report errors, abstentions, resource use and losses for individual participants.
- [ ] Test sensitivity to changes in behaviour caused by the policy. Distinguish observed opportunities from links that became visible only because the platform offered them.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The check enumerates all 64 histories, optimizes two integer observation budgets and compares a dynamic recursion with a candidate sharp bound. It also evaluates the two continuous-time event laws that attain the proposed bounds.

## What would justify a separate paper?

A decision criterion with attainable bounds and a measurement design that demonstrably reduces the cost of a reliable choice would justify a separate paper. The central comparison is between two interventions under shared uncertainty. A gap in predictive accuracy alone does not establish a ranking reversal.

## Related papers and prior work

Compare [higher-order correlations in temporal hypergraphs](https://arxiv.org/abs/2303.09316), [bicausal transport by dynamic programming](https://arxiv.org/abs/2010.06831) and [robust baseline regret](https://arxiv.org/abs/1607.03842). [GTT-OPR-002](../OPR-002-temporal-interaction-order/) studies observation order at a collective threshold. [GTT-OPR-005](../OPR-005-optimal-temporal-couplings/) optimizes the onset of instability with fixed marginals.

## Cross-project validation

Compare the cost of ranking policies with the cost of predicting a single event in [GTT-MEM-006](../../MEM-collective-memory/MEM-006-local-temporal-prediction/). Use [GTT-REN-013](../../REN-renewal-dynamics/REN-013-access-under-turnover/) to test whether a higher probability of any success can conceal the loss of a future participant's only opportunity.

## Source passages

A. Pélissier, *The temporal organization of interactions shapes collective order and memory*, [local observations](https://github.com/AI-MathPhys/grand-tensor-theory/blob/deeedeb2d94365d64854b46d4530a2d90f98ceed/draft_notes/Collective_Emergence_and_Memory_V3.tex#L653) and [designing collective behaviour](https://github.com/AI-MathPhys/grand-tensor-theory/blob/deeedeb2d94365d64854b46d4530a2d90f98ceed/draft_notes/Collective_Emergence_and_Memory_V3.tex#L1578).

Three working manuscripts by A. Pélissier motivate the comparison. *Identifying and bounding collective selling waves in decentralized markets* develops marked couplings and horizon-dependent reversals. *Protecting Individual Reciprocal Access in Temporal Matching Networks* gives focal access bounds. *Limits of predicting collective dynamics from individual choice models* separates individual prediction, conditional forecasting and collective rollout. The two-policy constructions and the observation design are developed here.
