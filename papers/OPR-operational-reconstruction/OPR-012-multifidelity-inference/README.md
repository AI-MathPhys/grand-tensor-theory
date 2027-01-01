# Predictive Memory and Multifidelity Inference in Non-Markovian Networks

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-012** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *SIAM/ASA Journal on Uncertainty Quantification* |

**First objective.** Given a reduced history and a specific observation, estimate how often the expensive simulator must run to correct the approximation. Determine when computing that estimate costs less than the work it saves.

## Proposed abstract

An inference algorithm can forget old meetings to make a simulation cheaper. Whether this helps depends on which observations those meetings influence and how the cheap and full simulations share randomness. We propose to connect a measurable predictive error to the second moment of a coupled correction and to the cost of estimating a fixed approximate Bayesian computation (ABC) target. A two-state example shows why the coupling belongs in any such claim. We seek bounds that remain useful for local observations as the network grows, including cases where the full paths disagree almost immediately.

## A result that constrains the question

A fair sign is transmitted through $m$ independent noisy relays with correlation $\theta$ per relay. The full predictor sees the source sign $H$. The reduced predictor forgets it. Their probabilities of a positive final sign are $1/2+H\theta^m/2$ and $1/2$. At fixed $\theta$ the omitted information in bits is $1-h_2(1/2+\theta^m/2)$, with $h_2$ the binary entropy. Let $A$ and $B$ denote their binary outputs.

With a shared uniform threshold the mismatch probability is $\theta^m/2$. With independent draws it stays at $1/2$. Both experiments discard exactly the same information. Averaging over a fair source, the correction has mean zero and its variance equals this probability. With a fixed positive source the correction has a nonzero mean, so we use its **second moment** for allocating work.

| Eight relays, common prior | Mean omitted bits | Mismatch | Optimal continuation | Relative efficiency |
| --- | ---: | ---: | ---: | ---: |
| Shared threshold | 0.00363 | 0.0260 | 0.0763 | 3.50 |
| Independent thresholds | 0.00363 | 0.5000 | 1.0000 | 0.95 |

These are enumerated values for a binary evidence estimator and assumed costs. They are illustrative. No network runtime or posterior speedup has been measured. The [derivation](research-archive/README.md) states the cost model and explains why information alone cannot specify inference cost.

## Conditional allocation at a fixed budget

The [mathematical note](research-archive/local-corrections.md) derives a capped continuation rule, prices the benefit of a finer diagnostic and gives a local disagreement bound for coupled reset networks. At eight relays, with an expected 8% of runs continued, the variance falls from 0.54838 with a constant decision to 0.38585 using the cheap output and 0.33548 using both that output and the parameter. The [enumeration](verification/allocation.py) and [results](verification/allocation.csv) use assumed costs. Network performance remains an open question.

## Research plan

- [ ] Fix an observable, summary, ABC tolerance and parameter prior. Start with a focal waiting-time threshold and then a marked recurrence. Measure full and reduced predictive laws on held-out observations.
- [ ] Vary history depth and observation radius separately. Use [GTT-MEM-006](../../MEM-collective-memory/MEM-006-local-temporal-prediction/) to distinguish hidden past resets from future encounters outside the observed neighbourhood.
- [ ] Construct a shared proposal stream for the exact and reduced intensities of [GTT-REN-015](../../REN-renewal-dynamics/REN-015-exact-group-simulation/). Account for computing bounds, storing the random stream and evaluating both models. Avoid enumerating groups.
- [ ] Bound the probability of disagreement reaching the statistic. Give the dependence on population, horizon, memory depth and coupling. Include a family in which global disagreement tends to one and local correction variance tends to zero.
- [ ] Learn continuation probabilities on separate training runs. At matched elapsed time compare exact-only simulation, a coupled time discretization, a reduced-memory method and independent random streams. Check bias, variance, false decisions, denominator stability and mean squared error of posterior summaries against a high-accuracy reference.
- [ ] Test whether the estimated error predicts total cost on unseen networks as persistence, overlap and observation noise vary. Charge the cost of estimating the predictor to the method.

## What would justify a separate paper?

Proceed to a manuscript if an observable-specific bound can guide allocation before the expensive draw and improves on measured baselines at fixed error on several network families. A small analytic example or an optimal allocation formula alone is insufficient. Keep the negative result if the cost of estimating the memory tail eliminates the savings.

## Reproducible check

[Exact enumeration](verification/check.py) · [Instructions](verification/README.md) · [Ten results](verification/results.csv) · [Research record and sources](research-archive/README.md)

## Related papers and prior work

[Steele and Warne](https://doi.org/10.1371/journal.pcbi.1014687) couple a non-Markovian time discretization with exact simulation. [Adaptive multifidelity inference](https://www.sciencedirect.com/science/article/pii/S0021999123006721) already optimizes resource allocation. Here the open question is whether a cheaply measured loss of predictive memory can inform that allocation. [GTT-OPR-006](../OPR-006-predictive-state-limits/) studies limits of predictive reduction. [GTT-REN-014](../../REN-renewal-dynamics/REN-014-individual-rhythms/) supplies a test for individual rhythms after shared resets.
