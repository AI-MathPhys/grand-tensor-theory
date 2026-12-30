# Logarithmic displacement of critical points in growing Hermite blocks

[All papers](../../README.md) · [Analytic Number Theory and Spectral Methods](../README.md) · **GTT-ANT-006** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Mathematical Analysis and Applications* | *Asymptotic Analysis* | 10–22 person-weeks |

**Research programme** · Asymptotic analysis of gamma products

## Scope

Where is the rightmost real critical point of a Gaussian times a heat-evolved polynomial as the number of equispaced conjugate pairs grows? Determine whether a logarithmic translation captures the extreme point as well as the local shape.

## Proposed abstract

For a product of conjugate quadratic factors on an arithmetic progression, a gamma quotient suggests a moving coordinate in which a normalized Gaussian symbol has a nonzero entire limit. A local limit gives a lower bound on the position of the last critical point but may miss additional critical points farther to the right. We will look for a uniform exclusion region, identify the limiting displacement and test the stability of this law when the Gaussian kernel is replaced by a finite beta kernel.

## Scaling and proposed theorem

Fix $s,t,c_0>0$. With $\mathcal H_1=\exp(-\partial_z^2/2)$ define

$$
\Pi_M(z)=\prod_{j=0}^{M-1}((z+c_0+2sj)^2+t),\qquad
F_M(z)=e^{-z^2/2}\mathcal H_1\Pi_M(z).
$$

The derivative satisfies $F'_M(z)=-e^{-z^2/2}\mathcal H_1[z\Pi_M(z)]$. Let $\xi_M^*$ be its largest real zero. Put $A_M=(\log M)/s$, $C_M=(2s)^{2M}\Gamma(M)^2 M^{c_0/s}$ and

$$
h(w)=\frac{1}{\Gamma((w+c_0+i\sqrt t)/(2s))\,\Gamma((w+c_0-i\sqrt t)/(2s))}.
$$

For standard normal $Z$, audit the locally uniform limit $F_M(A_M+\eta)/C_M\to B(\eta)=e^{-\eta^2/2}\mathbb E h(\eta+iZ)$. The draft proposes $\xi_M^*\ge A_M-O(1)$. Seek a matching upper bound and, under explicit simple-root and tail conditions, $\xi_M^*=A_M+\eta_*+o(1)$ where $\eta_*$ is the last real critical point of $B$.

## Research plan

1. **Prove the moving limit.** Write the product as a quotient of four gamma factors. Verify the Gaussian exponential tilt and the normalization exactly. Obtain a vertical-line majorant, uniform on parameter compact sets, and quantify the first error term for the symbol and its derivative.
2. **Recover a real critical point.** Prove $B$ is real, nonzero and decays at both real ends. Use an interior extremum on a fixed interval to produce a nearby real critical point. For simple critical points, bound their displacements from a derivative error and a curvature lower bound.
3. **Control the far tail.** Split the right half-line into a translated compact interval, a growing intermediate interval and an exterior region. Compare saddle-point estimates with direct signs of the heat-evolved polynomial. Prove that $B'$ has a last real zero and exclude every additional finite-$M$ zero beyond the putative edge, or exhibit an escaping sequence.
4. **Stress the hypotheses.** Vary spacing, conjugate height and initial center separately. Search for multiple critical points with exact resultants at small degrees. Determine whether the displacement remains bounded under summable perturbations of the centers.
5. **Attempt the arithmetic transfer.** Write the exact finite beta kernel from the filter problem and bound its error after the full differential product of growing order. State which parameter ranges give a signed conclusion. Convergence of each fixed derivative cannot justify this step.

## Checks and publication decision

Start with $s=t=c_0=1$ and $M=1,2,4,8,16$. Build $\mathcal H_1[z\Pi_M]$ independently by Hermite recurrence and the terminating differential sum. Isolate its largest real root with Sturm counts. Record $\xi_M^*-A_M$, the next gap where defined and the root count to the right of the predicted edge. Then repeat at rational perturbed parameters.

Compare with fixed-degree Hermite limits and asymptotic theory for varying polynomials. Require a uniform upper bound, a limiting displacement theorem, a counterexample to the proposed scaling, or a justified growing-order transfer. If the result stops at a compact limit, fold it into ANT-001. ANT-004 studies feasibility and cost even for families outside this product class.

## Reproducible first check

Compare two exact heat expansions and isolate the last critical point. The reported displacements are finite examples. See [check_edge.py](verification/check_edge.py). Run from this directory with Python 3 and SymPy, with assertions enabled.

```sh
python3 verification/check_edge.py
```

## Related papers

- [GTT-ANT-001 · Sharp real-rootedness thresholds under polynomial heat flow](../../ANT-analytic-number-theory/ANT-001-polynomial-heat-flow/)
- [GTT-ANT-004 · The cost of positive spectral interpolation](../../ANT-analytic-number-theory/ANT-004-positive-spectral-interpolation/)
- [GTT-OPR-006 · Noncommuting Limits in Predictive State Reduction](../../OPR-operational-reconstruction/OPR-006-predictive-state-limits/)

## Source passages

Working draft `GRH_affine_integrated_V2.tex`, lines 7754–8047 and 10140–10297. Search by LaTeX label if line numbers change.

- `prop:heatblock-critical-zero`
- `eq:heatblock-growing-normalization`
- `thm:heatblock-growing-symbol`
- `subsec:filter-beta-transfer`

## Release history

Research plan only. No manuscript or reviewed version has been released.
