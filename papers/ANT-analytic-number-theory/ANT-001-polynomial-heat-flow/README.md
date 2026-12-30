# Sharp real-rootedness thresholds under polynomial heat flow

[All papers](../../README.md) · [Analytic Number Theory and Spectral Methods](../README.md) · **GTT-ANT-001** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Constructive Approximation* | *Journal of Approximation Theory* | 8–16 person-weeks |

**Research programme** · Finite polynomial heat flow

## Scope

How far from the real axis can a conjugate pair start if a prescribed time of backward heat flow makes the whole polynomial real-rooted? The other roots can move freely on the real line. Their number is fixed.

## Proposed abstract

A quadratic with zeros at imaginary height $y$ needs heat time $y^2$ to become real-rooted in our normalization. Adding one real zero can reduce that time by a factor of three. We investigate the largest reduction possible in each degree. The proposed proof combines a collision condition, a half-plane stability argument for Hermite polynomials and exact elimination in degree four. We also ask which bounds survive when several pairs approach the real line together.

## Extremal problem

For $K>0$, write

$$
\mathcal H_K=e^{-K\partial_z^2/2},\qquad
P(z)=((z-a)^2+y^2)\prod_{j=1}^p(z-r_j).
$$

Take $a,r_j$ real, $y>0$, and allow repeated roots. Define $C_p$ as the supremum of $y^2/K$ over inputs for which $\mathcal H_KP$ has only real zeros. Translation and dilation reduce the calculation to $K=1$. These are the candidate statements to check independently.

| Case | Candidate result | Decisive check |
| --- | --- | --- |
| $p=0$ | $C_0=1$ | Expand the quadratic directly. |
| Odd $p$ | $C_p=p+2$ | Factor the image of $z^p(z^2+p+2)$ using Laguerre polynomials. |
| Even $p\ge2$ | Every admissible ratio is strictly below $p+2$ | Decide whether a sequence can approach the bound at infinity. |
| $p=2$ | $C_2$ is the root in $(3,4)$ of $4C^3-21C^2+24C-8=0$ | Verify both the discriminant bound and attainment at a triple collision. |

## Research plan

1. **Establish the first collision.** Track simple roots up to contact. Justify the reduction to a double real zero of the heat image even in the presence of repeated real input roots. Treat simultaneous collisions by continuity with explicit hypotheses.
2. **Prove the degree bound.** At the translated collision polarize the value minus $i$ times the derivative in the real factors. Check the closed half-plane hypotheses of Grace–Walsh–Szegő. Derive the Hermite logarithmic-derivative inequality and classify equality on the boundary. Keep the conjugate pair intact throughout.
3. **Solve the quartic independently.** Eliminate the two real-factor coefficients from the collision equations. Certify their discriminant sign over the whole remaining parameter region. Reconstruct equality configurations up to translation, reflection and scaling.
4. **Attack even degrees.** First bound how many roots can escape in a maximizing sequence. Normalize diverging factors and test convergence of heat images on compact sets. If an extremizer exists, derive its multiplicity conditions and try exact elimination for $p=4$.
5. **Test several pairs.** For $m$ conjugate pairs test the proposed bound $\sum_j y_j^2\le m(2m+2p-1)K$. Compare it with the least height and the time of the last collision. Exhibit a case where treating pairs independently gives a wrong prediction.

## Checks and publication decision

Run the exact quartic check below and reproduce it with a second method using rational root isolation. Include close perturbations on both sides of the collision. Floating-point root plots illustrate sensitivity but cannot settle a multiple root.

Compare the inverse question with de Bruijn's strip contraction and [recent work on polynomial heat flow](https://doi.org/10.1007/s11005-025-01946-9). Record the sign and time normalization of each comparison. A separate article should establish a sharp inverse theorem with extremizers beyond known strip bounds. The ambitious target is a classification of $C_p$ in every degree and at least one sharp multi-pair extension.

ANT-006 studies a growing number of factors. No uniform claim about an entire Dirichlet function follows from the fixed-degree extremal problem.

## Reproducible first check

Check the cubic and the triple root at equality by exact polynomial reduction. This verifies attainment only. See [check_quartic.py](verification/check_quartic.py). Run from this directory with Python 3 and SymPy, with assertions enabled.

```sh
python3 verification/check_quartic.py
```

## Related papers

- [GTT-ANT-006 · Logarithmic displacement of critical points in growing Hermite blocks](../../ANT-analytic-number-theory/ANT-006-hermite-critical-points/)
- [GTT-ANT-004 · The cost of positive spectral interpolation](../../ANT-analytic-number-theory/ANT-004-positive-spectral-interpolation/)

## Source passages

Working draft `GRH_affine_integrated_V2.tex`, lines 6989–7753. Search by LaTeX label if line numbers change.

- `thm:heatblock-jensen-limit`
- `thm:heatblock-total-height`
- `thm:heatblock-onepair`
- `thm:heatblock-quartic`
- `thm:heatblock-real-axis`

## Release history

Research plan only. No manuscript or reviewed version has been released.
