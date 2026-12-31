# Noncommuting Limits in Predictive State Reduction

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-006** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *The Annals of Applied Probability* | 01 of 07 · Temporal studies | 12–24+ person-weeks |

**Research programme** · Predictive equivalence across time scales

## Scope

Determine when averaging fast microscopic coordinates preserves the number and separation of observable predictive states. Hold the observation language fixed while both the observation horizon and the mixing speed vary.

## Proposed abstract

Two preparations can converge to the same Poisson experiment on every fixed window while their infinite records remain mutually singular. We will quantify the duration needed to separate them and determine when this effect survives imperfect timing and slow changes of the hidden label. The goal is a criterion for passing from finite-window approximation to uniform predictive equivalence.

## Research plan

**Starting model.** In the four-state construction a persistent bit $s$ resets a fast bit $x$ to $s$ after each event. The fast bit flips at rate $1/\varepsilon$ and emits at rates 1 and 3. Observe only event times. Define $D_\varepsilon(T)$ as total variation between records from the two post-event preparations up to $T$, including the terminal censored interval.

- [ ] Recompute both killed generators and verify the gap-mean difference $2\varepsilon/(4+3\varepsilon)$. Check the Poisson limit, the bound $D_\varepsilon(T)\leq\min(1,\varepsilon(1+3T))$ and the infinite-record separation by the empirical rate.
- [ ] For an unobserved mixture, prove that the posterior after one gap ranges over an interval and that distinct posterior values predict different future laws. Distinguish the number of predictive classes from the dimension of their linear span.
- [ ] For $0<\eta<1$ bound the first $T$ with $D_\varepsilon(T)\geq\eta$. Compare a full gap likelihood with a count-only statistic. Examine gaps of order $\varepsilon$ separately because rare short gaps can dominate the information. Include overshoot and censoring in the converse.
- [ ] Allow the slow label to flip with probability $q_\varepsilon$ per reset. Find a regime where observations separate the initial labels before mixing and another where their full future distance vanishes. Test the boundary with an independent hidden-state recursion.
- [ ] Replace exact event times by rounded gaps and repeat with the label directly observed as a positive control. Report which limits depend on resolution. Release exact toy-model values, parameter grids and error enclosures.

## Scope and non-overlap

[GTT-OPR-001](../OPR-001-minimal-history-representations/) minimizes summaries for a fixed detector family. [GTT-MEM-002](../../MEM-collective-memory/MEM-002-decision-memory/) optimizes decision cost. This paper varies the observation horizon in a family of physical laws. Use the finite-block averaging estimate from [GTT-REN-008](../../REN-renewal-dynamics/REN-008-fast-environment-renewal/) as an input with its hypotheses stated explicitly. The new result must concern the order of limits.

## What would justify a separate paper?

Require matching detection-time bounds or a general interchange criterion with a sharp failure example. Compare with established results on hidden Markov filtering, contiguity and singular perturbations. If only the fixed-window example survives, include it as a limitation of [GTT-REN-008](../../REN-renewal-dynamics/REN-008-fast-environment-renewal/).

## Fixed projections and growing windows

On $L^2(-1,1)$ translate by $0<\delta<2$ with zero extension. As $\delta$ approaches 2, each fixed test sees the operator converge strongly to zero. A normalized input supported on the shrinking surviving interval still gives operator norm one. Reproduce both calculations, then compare the full norm with a fixed Legendre projection. Determine which uniform regularity assumption on the tested inputs rules out concentration.

This example comes from `prop:acq-support-wall` in the arithmetic draft. Use it to distinguish convergence for each detector from a bound uniform over an expanding detector family. [ANT-003](../../ANT-analytic-number-theory/ANT-003-dirichlet-weil-positivity/) handles certified support windows and [ANT-006](../../ANT-analytic-number-theory/ANT-006-hermite-critical-points/) tests derivative orders that grow with the system size.

## Related papers

[GTT-OPR-008](../OPR-008-predictive-calibration/) addresses statistical calibration at a fixed model scope. [GTT-REN-007](../../REN-renewal-dynamics/REN-007-switching-renewal/) probes memory by changing settings. Neither intervention is needed for the passive two-preparation benchmark.

## Cross-project validation

Use the same two-preparation reset model as a comparison with [GTT-REN-008](../../REN-renewal-dynamics/REN-008-fast-environment-renewal/). Report event count, observation horizon and environmental mixing time together. The renewal error for a fixed number of gaps is a benchmark, not a bound on indistinguishability over an arbitrarily long record.

## Source passages

- `Temporal_Grand_Tensor_Predictive_State_Bridge_Programme_V41.tex`, lines 521–674, `thm:singular` and `cor:limits`. Reconstruct the four states and the posterior argument first.
- `Temporal_Network_Post_Event_State_and_Universality_Programme_V43.tex`, lines 263–395, `thm:fast`. Check the uniformity of every averaging constant before allowing the horizon to grow.
