# Maximal reciprocal Möbius sums and shifted prime correlations

[All papers](../../README.md) · [Analytic Number Theory and Spectral Methods](../README.md) · **GTT-ANT-002** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *International Mathematics Research Notices* | *Mathematika* | 16–32+ person-weeks |

**Research programme** · Cancellation in shifted prime sums

## Scope

Can averaging over prime moduli control reciprocal phases when each prime chooses its own frequency and cutoff? Test the gain on the original shifted integer equation $pq+2=ab$, where $q$ ranges over integers.

## Proposed abstract

We investigate maximal exponential sums with Möbius weights by counting rational reciprocal collisions before reducing them modulo primes. A combination of second, fourth and sixth moment estimates may give a uniform bound across the transition where the summation length exceeds the modulus. We will track this bound through Poisson summation and the zero frequency to isolate the long divisors in a shifted von Mangoldt sum. The residual term is itself an explicit arithmetic problem.

## Candidate estimate

Let $\mathcal P$ be any set of primes in $[M,2M)$, $0<\theta<1/8$, and $M\le L\le M^{1+\theta}$. Write $e_p(x)=\exp(2\pi i x/p)$ and use $\bar n$ for the inverse of a unit mod $p$. Audit

$$
\sum_{p\in\mathcal P}\max_{k\in\mathbb F_p^\times}
\max_{0\le N\le L}
\left|\sum_{\substack{n\le N\\p\nmid n}}\mu(n)e_p(k\bar n)\right|
\ll_{\theta,\varepsilon} M^{11/10+\varepsilon}L^{4/5}.
$$

At $L=M$ the proposed exponent is $19/10$. The absolute bound is uniform in the subset. For sparse subsets compare it with the trivial bound $|\mathcal P|L$ before claiming a saving.

## Research plan

1. **Audit the closest estimates.** Make a table for [Irving](https://arxiv.org/abs/1301.6372), [Bourgain–Garaev](https://arxiv.org/abs/1211.4184) and [trace functions with arithmetic weights](https://arxiv.org/abs/1804.01337). Track which variable is prime, the allowed coefficients, the position of each maximum and the length range. Derive the strongest immediate Möbius analogue from existing bilinear estimates.
2. **Count collisions.** For $j=2,3$, separate equal rational sums of $j$ reciprocals from nonzero cleared numerators divisible by a bank prime. Prove the bound $MR^{j+\varepsilon}+R^{2j}$ up to constants for the summed energies on $[1,2R]$, $R\le\sqrt L$. Check weights and supports varying with the modulus.
3. **Retain both maxima.** Decompose $\mu$ with $U=\lfloor M^{-1/5}L^{2/5}\rfloor$. Check every dyadic rectangle against Cauchy–Weil, sixth and fourth moments, with switches at $M^{-3/10}L^{3/5}$ and $M^{3/5}L^{-1/5}$. Bound the Perron error for the sharp cut $rs\le N_p$ uniformly, including empty rectangles.
4. **Transfer to the shifted sum.** Set $M=X^{17/33}(\log X)^{O(1)}$, $MQ\asymp X$. For $q\in[Q,2Q]$, $X<pq+2\le2X$, test $\log q\, W(p,q)[\Lambda(pq+2)-p/(p-1)]$. Require $Q^j|\partial_q^j W|\ll(\log X)^C$ for $0\le j\le3$ on the enlarged row interval $[Q/2,5Q/2]$. Isolate the zero mode, complete the full nonzero series and remove the smooth boundary layers.
5. **Identify the residual.** For fixed $17/33<y<13/24$ check the removal of $a\le X^y$ in $\Lambda=\mu*\log$. Keep the centered weight $\mathbf1_{ab\equiv2\bmod p}-\mathbf1_{p\nmid ab}/(p-1)$ and the real argument $(ab-2)/p$ in the subtraction. Specify the restriction to the balanced squarefree box before applying dispersion. Compare [Maynard's convenient-divisor hypotheses](https://arxiv.org/abs/2006.06572) separately for composite moduli.

## Checks and publication decision

Enumerate small prime sets with independent maximizing choices. Verify the convolution and unit correction exactly before measuring cancellation. Recompute $y=27/50$ and check the proposed exponent $749/750$ for the upper nonzero shell separately from the total error. Test the endpoint $13/24$ for loss of the saving.

Proceed if the maximal estimate or its shifted application improves the matched literature baseline. If the maximal estimate follows directly from prior work, cite that input and concentrate on the shifted application. Keep the four-factor analysis here until it handles a broader class of residuals. A bound on one box leaves the global tail open. The longer-term objective is a power saving there with composite moduli included. This would still require a separate argument for twin primes.

## Reproducible first check

Compare independent maxima with a common choice and check the centered residue weight. The numerical maxima illustrate the quantifiers only. See [check_reciprocals.py](verification/check_reciprocals.py). Run from this directory with Python 3 and SymPy, with assertions enabled.

```sh
python3 verification/check_reciprocals.py
```

## Related papers

- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/)
- [GTT-OPR-003 · Noncommutative response geometry](../../OPR-operational-reconstruction/OPR-003-noncommutative-response/)
- [GTT-ANT-004 · The cost of positive spectral interpolation](../../ANT-analytic-number-theory/ANT-004-positive-spectral-interpolation/)

## Source passages

Working draft `GRH_affine_integrated_V2.tex`, lines 13803–15613. Search by LaTeX label if line numbers change.

- `thm:hard-Maynard-input`
- `prop:affbank-bilinear`
- `thm:affbank-mobius`
- `thm:affbank-source`
- `affstruct:thm:reduction`

## Release history

Research plan only. No manuscript or reviewed version has been released.
