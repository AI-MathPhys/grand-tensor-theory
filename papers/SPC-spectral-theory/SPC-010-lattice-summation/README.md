# Finite Renormalization Shifts from the Order of Lattice Summation

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-010** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Mathematical Physics, Analysis and Geometry* | Priority 5 of 5 · [Archive studies](../../README.md#archive-studies) | 8–16 person-weeks |

**First objective.** Classify summation shifts beyond a scalar coordinate split and test which survive physical normalization.

## Scope

When a four-dimensional momentum sum has zero spherical residue, how much can a change in the order of summation alter its finite part? Classify the discrepancy for traceless quadratic numerators before passing to matrix-valued symbols and comparing physical normalization conditions.

## Proposed abstract

Symmetry cancels a traceless tensor on every spherical shell of the cubic lattice. A cylindrical exhaustion can retain a finite shift even when the logarithmic coefficient is zero. We will derive the shift for every coordinate split, quantify convergence for finite cutoffs and determine which anisotropic terms can enter a measured determinant response. The decisive test is whether the same local subtraction works for an entire family of sources.

## A benchmark with a computable finite shift

Let $A$ be real, symmetric and traceless, $m>0$, and $P$ a coordinate projection of rank $1\le r\le3$. Sum unrestricted coordinates first. For each finite outer radius this inner sum converges absolutely. The proposed benchmark is

$$
\lim_{L\to\infty}\sum_{p\in\mathbb Z^4,\ \lVert Pp\rVert\le L}
\frac{p^TAp}{(\lVert p\rVert^2+m^2)^3}=-\frac{\pi^2}{2r}\mathrm{tr}(PA).
$$

Subtract the spherical sum at radius $L$, which vanishes by sign changes and permutations. Rescale $p=Lx$ on the remainder. A dyadic annulus beyond $B>2$ contributes at most a constant times $(2^jB)^{-r}$, uniformly for $L\ge1$. The Riemann limit thus reduces to the angular integral $-\int_{S^3}(\omega^TA\omega)\log\lVert P\omega\rVert\,d\omega$. For a uniform direction $X=\lVert P\omega\rVert^2$ has law $\mathrm{Beta}(r/2,(4-r)/2)$. Condition on $X$ and use $\mathrm{Cov}(X,\log X)=(4-r)/8$. The case $r=1$, $P$ onto the first axis, $A=\mathrm{diag}(1,-1,0,0)$ recovers $-\pi^2/2$. If both distinguished axes are retained together the shift vanishes.

## Research plan

- [ ] Prove the tail estimate and justify the angular integral at the null directions. Give a finite-$L$ error bound uniform over compact mass intervals with a positive lower endpoint. Treat the zero mode explicitly if the mass tends to zero.
- [ ] Check coordinate permutations, reflection-odd numerators, the complementary split and a smooth cutoff. Compare a common Schwinger time, nested finite parts and hard truncations with the same origin and measure.
- [ ] Extend the difference relative to the spherical prescription to oblique cylinders or other lattices. Include the covolume and the possible nonzero reference sum. Identify where coordinate-fibre summation ceases to have its original interpretation.
- [ ] Derive a matrix-symbol version for a fixed finite set of source derivatives, with a uniformly summable remainder. Examine the effect of taking the fibre trace before summation and the effect of source-dependent cutoffs.
- [ ] Compare the two orders on an actual mixed determinant term. Identify which polynomial shifts are removed by a common normalization and which would change a normalized observable. Keep the finite ambiguity distinct from a physical anomaly.
- [ ] Supply a converged finite calculation with an independently bounded inner tail. Plot the discrepancy against the inner and outer cutoffs separately to expose paths where a joint limit gives a different value.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

High-precision quadrature checks the normalized angular density and coefficients for unit projected trace in ranks one through three. It tests the integral evaluation only. Convergence of the lattice exhaustion and the matrix extension require separate arguments.

## What would justify a separate paper?

Require a theorem for a larger class of cutoffs or symbols and a useful finite remainder or normalization consequence. If the result reduces to the scalar illustration of known regularized summation formulas, incorporate it into [GTT-GEO-001](../../GEO-emergent-geometry/GEO-001-mixed-determinant-response/).

## Related papers and prior work

Compare [Romik and Scherer on summation shape](https://arxiv.org/abs/1811.01523) and [Lesch and Vertman on regularized sums](https://arxiv.org/abs/1306.0780). [GTT-GEO-014](../../GEO-emergent-geometry/GEO-014-ward-truncation/) treats projection of a source-dependent operator. This project keeps the symbol fixed while changing the summation prescription.

## Source passages

A. Pélissier, `esm_perturbative_program.tex`, lines 7481–7548 (`thm:finitepart-Fubini-anomaly`) and 7608–7662 (`thm:rectangle-Laurent-evaluator`). The coordinate-rank extension appears on p. 5 of the archive review.

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
