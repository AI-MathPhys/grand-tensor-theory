# The cost of positive spectral interpolation

[All papers](../../README.md) · [Analytic Number Theory and Spectral Methods](../README.md) · **GTT-ANT-004** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Approximation Theory* | *Constructive Approximation* | 10–20 person-weeks |

**Research programme** · Constrained approximation and conditioning

## Scope

How expensive is it to cancel specified Laplace moments while keeping an exponential sum positive? Compare a condition at the logarithms of prime powers with the stronger requirement of nonnegativity on an entire half-line.

## Proposed abstract

Finite interpolation can satisfy exact cancellation conditions and positivity beyond a prescribed point. It gives little information about the sizes of the coefficients or sensitivity to perturbations. We seek optimal bounds for the cost of a normalized response as the moment order grows. In particular, we will investigate whether imposing positivity between arithmetic samples changes the asymptotic cost.

## Normalized problem

Let $W(u)=\sum_{j=0}^J b_j e^{-a_j u}$ with distinct $a_j\ge0$ and real coefficients. Set

$$
F_k(y)=\sum_j\frac{b_j}{(y+a_j)^k}
=\frac1{(k-1)!}\int_0^\infty u^{k-1}e^{-yu}W(u)\,du .
$$

Fix $0<d<x$, $k\ge1$, $F_k(d)=0$ and $F_k(x)=T>0$. Minimize $\sum_j|b_j|/T$ at fixed order, shift budget and node constraints. Where the completed formula requires it, impose $W(0)=0$ at order one.

### First derivation to audit

If $W\ge0$ on $[L,\infty)$, subtract $e^{-(x-d)L}F_k(d)$ from the target. The tail contributes a nonpositive term. On $[0,L]$ bound the exponential difference by $(x-d)(L-u)$ and $e^{-du}$ by one. Integration gives

$$
\sum_j|b_j|\ge\sup_{0\le u\le L}|W(u)|
\ge \frac{T}{L^k}\max\left\{k!,\frac{(k+1)!}{(x-d)L}\right\}.
$$

The second term is a proposed refinement of the draft's estimate. Determine its sharpness. The sign argument requires control throughout the tail.

## Research plan

1. **Reconstruct feasibility.** Prescribe a conjugation-compatible finite set of Laplace moments. Prove surjectivity using continuous functions supported in $(0,L)$. Approximate after $q=e^{-u}$, then correct all moment errors within a fixed basis while preserving a strictly positive tail. Track the norm of the correction.
2. **Obtain a dual bound.** Retain the full exponential difference in the integral. Optimize over the multiplier of the vanishing moment. Compare the optimal early-interval supremum with the global coefficient norm. Derive a finite-dimensional dual certificate for a fixed shift grid.
3. **Separate the two positivity conditions.** For modulus $f$ require only $W(\ell\log p)\ge0$ for $p\nmid f$ and $\ell\ge1$. Use $L=\log 2$ for a common comparison. Test moment corrections supported strictly in a gap between successive sample points beyond $L$. After polynomial approximation, bound the error at every sample, including the accumulating endpoint $q=0$. Vanishing early-interval amplitude could still require growing coefficients.
4. **Quantify conditioning.** Repeat with $a_j$ integral, uniformly bounded, and growing with $k$. Search for matching upper bounds using exact polynomials on $[0,e^{-L}]$. For discrete tests certify all remaining samples by a sign argument close to zero. Record degree, largest shift, negative intervals and sensitivity to node perturbations.
5. **Check the arithmetic application.** Reinsert actual gamma and zero contributions with multiplicities. Report the signed residual relative to $T$. Interpolating any finite list leaves an uncontrolled remainder unless a uniform estimate is proved.

## Checks and publication decision

At $k=2,d=1,x=2$, take $W(u)=4e^{-u}-1$ as a control. It cancels the first constraint and gives $T=7/36$, yet fails tail positivity. Include feasible examples and independent dual bounds at equal normalization. Compare against standard moment duality, Chebyshev systems and shape-preserving approximation.

A sharp cost law, matching constructions, or a quantitative separation between the continuous and arithmetic constraints would justify a paper. Pure finite interpolation is a preliminary lemma. ANT-006 supplies a possible test family. OPR-008 addresses how calibration error affects a prediction once the coefficients are chosen.

## Reproducible first check

Check exact moment normalization, signs and both coefficient bounds on a feasible filter and an inadmissible control. See [check_filters.py](verification/check_filters.py). Run from this directory with Python 3 and SymPy, with assertions enabled.

```sh
python3 verification/check_filters.py
```

## Related papers

- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/)
- [GTT-ANT-005 · Gaussian evolution and positivity thresholds of Weil forms](../../ANT-analytic-number-theory/ANT-005-gaussian-weil-evolution/)
- [GTT-ANT-006 · Logarithmic displacement of critical points in growing Hermite blocks](../../ANT-analytic-number-theory/ANT-006-hermite-critical-points/)

## Source passages

Working draft `GRH_affine_integrated_V2.tex`, lines 9531–10297. Search by LaTeX label if line numbers change.

- `thm:filter-tail-interpolation`
- `prop:filter-normalization-cost`
- `thm:filter-compensation`
- `thm:filter-root-product`

## Release history

Research plan only. No manuscript or reviewed version has been released.
