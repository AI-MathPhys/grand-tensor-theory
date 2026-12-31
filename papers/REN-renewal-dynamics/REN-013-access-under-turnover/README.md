# Protecting Individual Access under Endogenous Population Turnover

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-013** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Operations Research* |

**First objective.** Determine when an extra match today can be offered without taking away any later participant's only chance of a reciprocal match.

## Scope

Consider a rolling network with finite attention, deadlines and arrivals from successive cohorts. A successful match can cause someone to leave, reduce their capacity or delay their return. A policy that preserves all earlier opportunities may therefore change which partners are available to future entrants.

Compare a baseline schedule and an augmented schedule on the same underlying arrivals, willingness and response shocks. Each schedule generates its own subsequent population. For a participant $i$ in the common set of potential entrants, let $Y_i^\pi$ indicate at least one reciprocal match by their deadline under policy $\pi$. The strongest protection requires $Y_i^\pi\ge Y_i^0$ simultaneously for every participant on every admissible path. When entry itself responds to the policy, specify whose access is being compared and how a foregone entry is counted.

## Proposed abstract

An extra introduction can benefit two participants while removing the only compatible partner of someone who arrives later. We study how departures and returns after successful matches constrain individual access in a changing population. A two-cohort model separates the frequency of replacement from the timing of replacement. With the same departure, return and backup probabilities, the risk to a later entrant can range from zero to a substantial loss. A second example shows how a schedule that protects everyone with advance knowledge can fail when decisions must be made as people arrive. We seek sharp conditions on reserve capacity, compatibility and advance information that allow additional matches while protecting future access.

## An early gain and a later loss

A regular partner is certain to serve a later entrant under the baseline. An extra early match occurs with probability $\alpha$. Conditional on that match, the partner leaves with probability $p$ and, given departure, returns by the later deadline with probability $r$. Given an early match, the probability of absence at the later deadline is $d=p(1-r)$ and the probability that a willing replacement is available then is $b$. If there is no early match, the baseline proceeds unchanged.

Let $L$ be the later entrant's probability of losing access. With no restriction on how absence and replacement coincide, the sharp bounds are

$$
\alpha\max(0,d-b)\le L\le\alpha\min(d,1-b).
$$

For $\alpha=1/2$, $p=3/4$, $r=1/3$ and $b=1/2$, all three arrangements increase the expected number of matches.

| When the replacement is available | Later access loss | Change in expected matches |
| --- | ---: | ---: |
| Exactly when the partner is absent | 0% | +0.500 |
| Independently of absence | 12.5% | +0.375 |
| Only when the partner is present | 25% | +0.250 |

The minimum is achievable if the replacement can be coordinated with absence. A guarantee against every possible coupling requires the upper bound to vanish. These statements concern a single protected opportunity. A replacement in a larger network may itself have commitments to other participants.

## Research plan

- [ ] Specify post-match departure, delayed return, repeated participation and the information available at each decision. Couple the two policies through common external shocks while retaining their distinct active populations.
- [ ] Derive a feasibility criterion when all arrivals are known in advance. Include individual deadlines, two-sided willingness, service times and capacity already promised to other cohorts.
- [ ] Identify when a single policy using only past observations can realize that protection across all continuations. Bound the extra capacity or advance information required when it cannot.
- [ ] Characterize the maximum additional access subject to a cap on each participant's loss. Track the probability that anyone loses access separately from the largest individual loss probability.
- [ ] Compare isolated cohorts with overlapping cohorts, matched departures with independent exits, and temporary absence with permanent departure. Keep the initial population, attention budget and arrival stream fixed.
- [ ] Validate on held-out arrival streams with return times and eligibility records. Report the sensitivity to unobserved willingness, strategic waiting and participants who never return.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The first check evaluates both extremal couplings and the independent case at 100 parameter combinations. The second enumerates all deterministic decisions for two substitutes and verifies the minimax loss with a noisy advance signal. Both use exact rational arithmetic.

## What would justify a separate paper?

Establish a sharp boundary between protection with advance knowledge and protection by a policy that must act online. A useful result should identify how much extra capacity or information closes the gap under endogenous turnover. The two-cohort probability bound alone is a benchmark.

## Related papers and prior work

Compare [dynamic matching market design](https://arxiv.org/abs/1402.3643), [online bipartite matching with reusable resources](https://arxiv.org/abs/2110.07084) and [stochastic allocation with random periods of unavailability](https://arxiv.org/abs/2308.00281). Here the protected outcome is each person's access relative to a specified baseline. [GTT-REN-004](../REN-004-tagged-pair-recurrence/) distinguishes eventual return from a positive exchange rate. This study further requires return before a particular deadline.

## Cross-project validation

Evaluate the same schedules using [GTT-OPR-010](../../OPR-operational-reconstruction/OPR-010-intervention-rankings/). Compare the schedule preferred by a collective objective with the schedules that maintain each person's baseline access. First freeze availability and then let a successful contact change the future roster.

## Source passages

A. Pélissier, *Protecting Individual Reciprocal Access in Temporal Matching Networks*, sections on sharp focal access bounds, prefix-preserving stochastic coverage, cohort-isolated rolling markets and endogenous re-entry. The baseline guarantee uses an unchanged initial schedule with separate resources for additional offers. This project asks what can still be protected when the consequences of an additional offer reach a later cohort.
