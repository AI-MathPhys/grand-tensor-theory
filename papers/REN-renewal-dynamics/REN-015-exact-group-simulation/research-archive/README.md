# Research archive for GTT-REN-015

[Project](../README.md) · [Initial research assessment](research-brief.md) · [Manuscript](../paper/main.pdf) · [Experiments](../verification/README.md) · [File digests](../provenance.json)

This record covers the initial investigation, its four experiments, the development of v0.1.0 and the reproducibility checks. The assessment preserves the reasoning behind the original choices, including potential follow-ups. The manuscript states the claims under review. No independent referee report exists for this version.

## Source map

Aurélien Pélissier proposed combining four approaches to stochastic simulation. The [literature assessment](research-brief.md) compares them with alternative sampling and scheduling methods. The following dependencies delimit the contribution.

| Source | Use in this version |
| --- | --- |
| [GTT-REN-014, v0.1.0](https://github.com/AI-MathPhys/grand-tensor-theory/blob/bf3a785a3c9b78f8c7fbd88f37585542f117632b/papers/REN-renewal-dynamics/REN-014-individual-rhythms/paper/main.tex) | Its product kernels (`eq:kernels`) specialize to the normalized complete pool in section 2. Its section 3 suppressed process (`prop:cavity`, `eq:identity`) supplies the survival identity in section 5. Keep the original denominator on surviving groups. |
| [Predictive equivalence](../../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) and [maximal leakage](https://arxiv.org/abs/1807.07878) | Section 2 compares histories that the proposal cannot distinguish. The pointwise lower bound applies to a common envelope for each mark. A simulator that reveals more history before proposing a mark can escape this restriction. |
| [MOSAIC](https://www.nature.com/articles/s41467-026-69817-y) and [higher-order Gillespie sampling](https://www.nature.com/articles/s41467-026-75402-0) | Section 3 uses lazy evaluation and null events. The test uses the advanced time and upper bounds valid through the window, including after intervening resets. |
| [Internal-time scheduling](https://www.sciencedirect.com/science/article/pii/S0021999125006011) | A candidate for several classes with common multipliers. One queue entry per potential meeting would reintroduce enumeration. Section 4 instead orders individual reset times in a single pool. |
| [Poisson estimators](https://doi.org/10.1111/j.1467-9868.2006.00552.x) | Section 5 applies the product identity to sampled partner marks, retaining variance from the random environment. |
| [Steele and Warne](https://doi.org/10.1371/journal.pcbi.1014687) | Approximate simulation coupled to exact corrections is the starting point of [GTT-OPR-012](../../../OPR-operational-reconstruction/OPR-012-multifidelity-inference/). The exact simulator needs no discretization. |

## Decisions and contrary evidence

1. **Count accepted meetings.** A constant cost per attempt can hide poor acceptance. The scalar bound deteriorates with group size in the pilot. Even with perfect individual weights, drawing with replacement incurs collisions. With eight equally weighted eligible participants and eight places, a proposal has distinct labels with probability $8!/8^8$. The distinct-set dynamic program avoids that loss but takes more memory.
2. **Charge refreshes.** A smaller error budget reduces rejections and can increase total time. Section 4 splits the budget between grouping error, time drift and stale weights after resets. The proof requires enough activity and a bound on collisions. The timed implementation uses cumulative sums. The additional alias implementation checks the proposed data structures separately.
3. **Separate exact simulation from rhythm fidelity.** Section 6 tests times and group identities before reporting speed. The survival experiment starts from a specified triple. It leaves the stationary distribution of typical meetings open.
4. **Keep statistical inference separate.** Predictive information alone does not identify coupled correction variance. The [second project's finite example](../../../OPR-operational-reconstruction/OPR-012-multifidelity-inference/research-archive/README.md) fixes the marginal laws and varies the coupling.

## Experiment record

The [reproduction guide](../verification/README.md) records inputs, seeds, commands and limitations. The scalar comparison, width sweep, cohort comparison and survival experiment were completed and replayed. All 16,527 rows matched outside the elapsed-time column. No distinct-set timing was collected at population 65,536. The first-event and path checks and the additional alias checks were executed separately. These checks do not constitute scientific review.

Open tests include a compiled implementation, independent simulators on matching laws, overlapping pools, sparse eligibility and observed interaction data. The [assessment](research-brief.md) describes those designs and journal choices. No external benchmark, empirical fit, stationary survival study or submission has been performed.
