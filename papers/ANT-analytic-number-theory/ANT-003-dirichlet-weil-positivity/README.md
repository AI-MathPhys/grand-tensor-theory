# Certified Weil positivity for Dirichlet L-functions

[All papers](../../README.md) · [Analytic Number Theory and Spectral Methods](../README.md) · **GTT-ANT-003** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Mathematics of Computation* | *Experimental Mathematics* | 14–28+ person-weeks |

**Research programme** · Rigorous spectral computation

## Scope

Can a finite matrix with rigorous error bounds certify the Weil form for **every** test function in a prescribed interval, including for complex primitive Dirichlet characters? Determine the computational cost as the conductor or support grows.

## Proposed abstract

A positive finite projection can conceal a negative direction that passes through omitted modes. We study a Legendre expansion of the localized Guinand–Weil form that separates a diagonal singular integral from a logarithmic endpoint weight, a smooth parity term and finitely many prime translations. We seek computable lower and upper bounds for the exact low-mode Schur complement, followed by independently reproducible certificates for primitive characters of both parities.

## Certificate to reconstruct

Fix a primitive nonprincipal character $\chi$ of conductor $f$ and test functions supported in $(-A,A)$. Rescale to $(-1,1)$. Write the candidate operator as $H=D+cI+V$, where $D$ acts on normalized Legendre polynomials with eigenvalues $H_j=\sum_{k=1}^j1/k$, $H_0=0$. Include the endpoint weight in $V$.

Let $P$ retain degrees $0,\ldots,N-1$, $Q=I-P$. First prove $QHQ\ge d_N Q$ with $d_N>0$ on the complementary form domain. Then with $L_N=PHP$ and $R_N=(QVP)^*(QVP)$, the target enclosure is

$$
L_N-d_N^{-1}R_N\ \preceq\
F_N=L_N-PHQ(QHQ)^{-1}QHP\ \preceq L_N .
$$

A positive semidefinite lower endpoint certifies this support. A strictly negative test on the upper endpoint supplies a witness after approximation in the form domain. Otherwise report **inconclusive**. A positive projected matrix alone cannot resolve the question.

## Research plan

1. **Fix the conventions.** Derive the formula with $\widehat g(t)=\int g(x)e^{-itx}\,dx$ and $C_g(u)=\int g(x+u)\overline{g(x)}\,dx$. Track conjugation against $\bar\chi$ using a nonsymmetric complex test. Treat the principal pole terms in a separate comparison only.
2. **Rebuild the operator.** Resum the digamma resolvents, identify the boundary logarithm and prove the Legendre diagonal on a core. Establish closure and justify the Schur step for an unbounded weight. Bound the projection of that weight on each fixed polynomial in $L^2$.
3. **Enclose the omitted modes.** Start with $d_N=H_N+c-\|S\|-2\sum_{n<e^{2A}}\Lambda(n)/\sqrt n$ for the smooth remainder $S$. Count only unramified terms if justified. Measure when this absolute bound makes the required rank impractical. Test cancellation between shifts while retaining a certified lower bound.
4. **Implement the finite calculation.** Integrate translation entries piecewise, use exact moments for the wall and interval quadrature for the smooth term. Evaluate $R_N$ by the full Gram matrix minus the retained Gram matrix. Track cancellation, quadrature, prime enumeration and factorization errors separately.
5. **Benchmark the family.** Begin with the odd character modulo 3, the even quadratic character modulo 5 and the conjugate order-four characters modulo 5. Sweep $A$ across $\log 2/2$ and $\log 3/2$. Compare ramified and active translations. Repeat the certificates independently at higher precision.

## Checks and publication decision

The comparison must cover [Zhu's compact-window reduction](https://arxiv.org/abs/2608.24827) and [Groskin's finite Guinand–Weil dictionary](https://arxiv.org/abs/2607.02828). Align support of the test versus its autocorrelation, pole terms, basis and which tail each bound controls. Benchmark again with the principal channel only after adding its poles.

Release the character tables, interval inputs, exact rank, precision, certified margin and failed cases. Require a new character-dependent theorem or a demonstrated improvement in certified support or cost. The ambitious goal is a conductor-explicit family of certificates with a controlled rank bound. Every finite list of supports leaves the global positivity criterion open.

SPC-005 treats transfer spectra. ANT-005 evolves the complete form in a smoothing parameter. Here the variable is the support and the error comes from unresolved modes.

## Reproducible first check

Verify the singular difference operator on the first nine Legendre polynomials and test a case where projection misses a negative direction. See [check_legendre.py](verification/check_legendre.py). Run from this directory with Python 3 and SymPy, with assertions enabled.

```sh
python3 verification/check_legendre.py
```

## Related papers

- [GTT-SPC-005 · Certified spectral bounds for non-Abelian transfer operators](../../SPC-spectral-theory/SPC-005-certified-transfer-spectra/)
- [GTT-OPR-006 · Noncommuting Limits in Predictive State Reduction](../../OPR-operational-reconstruction/OPR-006-predictive-state-limits/)
- [GTT-ANT-005 · Gaussian evolution and positivity thresholds of Weil forms](../../ANT-analytic-number-theory/ANT-005-gaussian-weil-evolution/)

## Source passages

Working draft `GRH_affine_integrated_V2.tex`, lines 8048–9037. Search by LaTeX label if line numbers change.

- `thm:weil-explicit-form`
- `thm:weil-renormalization`
- `thm:weil-Legendre-diagonal`
- `thm:weil-high-mode`
- `thm:acq-schur-bracket`

## Release history

Research plan only. No manuscript or reviewed version has been released.
