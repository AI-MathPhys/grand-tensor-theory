# Predictive complexity, decision memory and behavioral utility

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-002** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *IEEE Transactions on Information Theory* | 02 of 12 · Response and memory studies | 10–20 person-weeks |

**Research programme** · Program M · Private memory and decision theory

## Scope

Determine how much memory a reader can discard at a prescribed loss of decision accuracy when the correspondence between records and addresses becomes uncertain.

## Proposed abstract

A small chance that an address survives replacement can make almost every balanced word demand its own exact decision. Yet the accuracy advantage over one majority bit can vanish with word length. We seek the full memory-versus-regret tradeoff for a late random query, including the scale where the reader first benefits from retaining private details. The comparison will distinguish exact prediction, exact decisions and approximate use.

## Research plan

Let $X$ be a uniform sign word of length $K$. With probability $p$ the address map survives and otherwise it is uniformly permuted. The reader compresses $X$ before an independent uniform query $i$ arrives. In the unit-reliability T146 decision problem the conditional advantage score is $g_i=pX_i+(1-p)\bar X$ and the full-information accuracy is $1/2+\mathbb E\sum_i |g_i|/(4K)$. Count all persistent side information and state the tie convention.

**Test case.** For even $K$ and $0<p<2/(K+2)$, only balanced words require mixed answer patterns. Check $D_K=2+\binom K{K/2}$ exact classical decision states and a majority regret of $p\binom K{K/2}/(4\,2^K)$. At $K=16,p=0.01$ the target is 12,872 states for a gain of about 0.049 percentage points.

- [ ] Reconstruct the posterior from the source experiment. Enumerate words, group by signed decision vectors and prove the minimal count including ties. Compare predictive rows, linear rank and worst-case fixed-length storage.
- [ ] Define the smallest message alphabet achieving excess Bayes risk at most $\delta$. Derive an exact finite optimization using the weights $|g_i|$ on mistaken coordinates. Solve small instances independently by exhaustive search.
- [ ] Analyze $p=1/K$, $p=c/\sqrt K$ and fixed positive $p$. Condition on Hamming weight. Bound the cost of encoding the rare words that account for most regret and prove a converse with the same error scaling.
- [ ] Distinguish an average-length code from a fixed-length one. Compare balanced inputs with natural inputs and repeated independent handovers with a permanently unknown permutation.
- [ ] Allow one quantum message with a query-dependent measurement. State whether shared randomness or entanglement is free. Compare random-access coding bounds to achievable encoders at the same prior and loss.

## What would justify a separate paper?

Obtain a tight tradeoff over a nonzero range of regret, or prove a separation between two explicitly budgeted memory models. Audit prior work on decisional states and predictive rate–distortion. The exact jump at zero retention serves as the calibration test.

## Related papers

[GTT-QIN-005](../../QIN-quantum-information/QIN-005-sequential-quantum-memory/) concerns compatible sequential realizations of a fixed process. [GTT-OPR-001](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) compares prediction families. [GTT-MEM-005](../MEM-005-autonomous-self-calibration/) changes the budget allocation when the reader itself drifts.

[GTT-MEM-006](../MEM-006-local-temporal-prediction/) restricts the accessible history by distance and age and estimates the full predictive law. [GTT-OPR-006](../../OPR-operational-reconstruction/OPR-006-predictive-state-limits/) asks when small predictive differences become observable.

## Source passages

- [Collective memory · T146 / E462 · One-query model and handovers](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L16161-L16189)
- [Research Note 42 · Reference implementation · Exact word checks](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L53198-L53286)
- [Random-access codes with shared randomness](https://arxiv.org/abs/0810.2937)
- [Decisional states](https://doi.org/10.1142/S0219525911003347)
