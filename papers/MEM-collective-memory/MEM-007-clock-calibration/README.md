# Clock Calibration and the Identifiability of Memory Lifetimes

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-007** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Applied Probability* | **In reserve** · [Archive studies](../../README.md#archive-studies) | 10–20 person-weeks |

> **In reserve.** Establish which timing and reset measurements identify first loss under correlated renewal.

## Scope

Suppose a clock records every attempt to refresh a physical memory, but only some attempts erase its previous content. Which observations identify the time of the first erasure, conditional on starting with an intact record? Compare the number of attempts with elapsed physical time.

## Proposed abstract

In a model with independent reset marks a calibrated pressure and relative activity determine a geometric survival curve. We will test how much of this prediction survives when marks form a hidden chain and durations carry information about transitions. The target is a measurement criterion for the entire first-loss distribution, with sharp uncertainty intervals when the observations fail to identify it.

## What the clock identifies

In the two-sector model write $m_c,m_n$ for multiplicities of retaining and erasing records, $\lambda$ for relative activity, $\delta$ for additional depth and $\beta$ for the pressure root. The independent mark probability is

$$
q=\frac{\lambda m_n e^{-\beta\delta}}{m_c+\lambda m_n e^{-\beta\delta}} .
$$

At fixed $\beta$ and $\delta$, arbitrary $q\in(0,1)$ can be realized if the relative activity and overall base normalization are both free. Under independent sampling the mean number of attempts through the first loss is $1/q$.

For correlated attempts start in the retaining state. Use rates per step $a=\epsilon q$ into loss and $b=\epsilon(1-q)$ back to retention, $0<\epsilon\le1$. These chains have identical stationary loss fraction and stationary odds. Equip them with the same deterministic attempt clock. The surviving fraction after $n$ attempts is $(1-\epsilon q)^n$, so the mean is $1/(\epsilon q)$. Re-entry after a loss never restores the original record. These examples match the clock and occupation data only. A measurement of transitions would distinguish them.

## Research plan

- [ ] Specify the observed data in nested experiments. Start with the clock alone, then occupation samples, successive marked attempts, and finally controlled preparations of the intact states. Keep the age of the record fixed when comparing protocols.
- [ ] Prove the two-state ambiguity and determine the least additional measurement needed to recover $a$ when misclassification rates are known. Bound inversion error when either state is rare.
- [ ] For several intact states define the substochastic survival matrix $S$. Starting from row law $\alpha$, derive $\alpha S^n\mathbf1$ and its resolvent. Find the observable subspace under allowed preparations. Test for indistinguishable finite records with different infinite tails.
- [ ] Replace $S$ by a matrix of holding-time measures. In Laplace variables include the duration of the final erasing transition. Prove bounds under a uniform chance of loss per block and finite duration moments. Include a non-erasing component and right-censored observations as controls.
- [ ] Compare correlated elementary attempts with an instrument that samples only after the bath equilibrates. Track the cost of waiting and the hazard per physical time. State when the pressure calculation legitimately uses independent samples.
- [ ] Provide a finite observation design and matched alternative chains. Give intervals for a chosen survival quantile under timing uncertainty and prove whether those intervals contract with the observation budget.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Two exact rational chains have the same stationary erasure mass and different first-loss times at identical attempt intervals. This calculation cannot establish identifiability for hidden states or a physical bath.

## What would justify a separate paper?

Keep in reserve until a criterion for correlated or partially observed resets comes with a quantitative reconstruction bound or a sharp ambiguity theorem. A two-state stationary counterexample alone belongs with the renewal studies.

## Related papers and prior work

Compare finite-state first-passage formulas and identifiability for Markov arrival processes. [GTT-MEM-001](../MEM-001-correlated-renewal/) concerns dependence across carriers. [GTT-REN-007](../../REN-renewal-dynamics/REN-007-switching-renewal/) tests switches between settings, [GTT-REN-009](../../REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) measures synchronization and [GTT-SPC-007](../../SPC-spectral-theory/SPC-007-perron-response/) studies information absent from pressure.

## Source passages

A. Pélissier, `0-Upstream-ATMP/notes.tex`, lines 12939–13013 (relative activity), 14220–14263 (reset odds) and 14698–14766 (environment refresh). Keep the distinction between stationary sampling and stopping at first entry explicit.

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
