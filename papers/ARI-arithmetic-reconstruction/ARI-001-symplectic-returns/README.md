# Recovering Symplectic Intertwiners from Six Adjoint Return Matrices

[All papers](../../README.md) · [Symplectic Dynamics and Arithmetic Reconstruction](../README.md) · **GTT-ARI-001** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L273-L278) · [Programme PDF, p. 7](../../../draft_notes/Publication_Programme.pdf#page=7)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Linear Algebra and its Applications* | 06 of 33 · Original programme | 5–10 person-weeks |

## Scope

Recover a rank-four symplectic intertwiner from labelled two-source data for two specified semisimple spectral patterns. The transfer acts on a ten-dimensional adjoint space.

## Proposed abstract

Can six small matrices identify a symplectic transformation up to an intertwiner? We use two labelled source squares in a ten-dimensional adjoint representation and their $2\times2$ return matrices at lags zero through five. When the iterates through depth four span the space, a shifted Gram construction determines an isometry. We investigate when the source constraints force that isometry to be $\pm\operatorname{Ad}(h)$ for a symplectic intertwiner $h$. Two semisimple spectral patterns in characteristic zero allow the repeated-eigenvalue and support exceptions to be examined explicitly.

## A cubic test for the remaining sign

Fix characteristic zero and the bilinear trace form on the symplectic Lie algebra. Once the source-fixing isometry has been proved to satisfy $U=\epsilon\,\mathrm{Ad}(h)$, with $\epsilon=\pm1$, define

$$
\mathcal T(X,Y,Z)=\mathrm{tr}([X,Y]Z),\qquad
\frac{\mathcal T(UX,UY,UZ)}{\mathcal T(X,Y,Z)}=\epsilon .
$$

Use one previously specified triple with nonzero denominator. For the standard symplectic form pairing coordinates 1 with 3 and 2 with 4, take $X=E_{13}$, $Y=E_{31}$ and $Z=E_{11}-E_{33}$. The denominator is two. Simultaneously negating the three vectors preserves the bilinear data and reverses the cubic. The ratio diagnoses bracket compatibility after the lift has been narrowed to two signs. It cannot force an arbitrary orthogonal isometry into that class.

## Research plan

The arithmetic manuscript distinguishes the six-lag identification of a saturated transfer from the additional lift to a symplectic map. Its sharpness example concerns universal consecutive-lag tests. Minimality within the restricted symplectic family needs its own argument.

- [ ] Write down both spectral polynomials. Reconstruct the ordinary and shifted Gram matrices from lags zero through five, checking the bilinear and Hermitian conventions.
- [ ] Rebuild the repeated-weight proof and isolate the role of isotropy in the second pattern. Compare full orbit cyclicity with depth-four saturation.
- [ ] Give an explicit counterexample without cyclicity. Limit the minimality statement to the class covered by a counterexample.

- [ ] Prove the sign identity from trace cyclicity and test it under simultaneous change of symplectic frame. Specify whether the cubic tensor is already part of the model or requires an additional measured quantity.
- [ ] Over the complex numbers multiply both fundamental source vectors by $i$ and track the induced minus sign on their pure squares. Check exactly which bilinear source lags remain unchanged. State the available sign freedom separately over the reals.
- [ ] Estimate the sign margin from perturbations of the triple and of the reconstructed map. Include a zero-denominator example and a case with a small singular value in the shifted Gram reconstruction. Identify whether the sign is resolved, indeterminate or inconsistent with both lifts.

## Reproducible check

[Instructions and output](verification/README.md) · [Python calculation](verification/check.py)

An exact matrix example checks symplectic membership, invariance of trace pairings and the two cubic signs. It assumes the comparison class and provides no test of depth-four saturation.

## Related papers

[GTT-ARI-002](../ARI-002-symplectic-lifting/) asks what obstructs the lift in higher rank. [GTT-ARI-003](../ARI-003-frobenius-markings/) asks how the two sources acquire a common marking in arithmetic examples. Neither extension is needed for the finite theorem.

## Source passages

### [Finite Recognition and Obstructions for Arithmetic–Wilson Correspondences](../../../draft_notes/Arithmetic_Wilson_Monograph.tex)

- [Two-source depth-four saturation](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L2695-L2712) · `prop:depth4-new`
- [Six-lag source-fixing orthogonal transfer theorem](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L2778-L2793) · `thm:six-lag-new`
- [Sharpness of the six-lag window](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L2799-L2802) · `prop:six-lag-sharp`
- [Source-forced symplectic lifting](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L3570-L3608) · `thm:source-forced-lift`
- [Sharp structural hypotheses](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L13842-L13848) · `prop:lift-countermodels`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 29.49 · Six nonnegative lags identify a saturated two-source transfer](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L209477-L209493) (p. 2545) · `thm:ar-six-lag-recognition`
- [Theorem 29.51 · Cyclic source squares force a symplectic lift](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L209607-L209632) (p. 2546) · `thm:ar088-source-forced-lift`

A. Pélissier, `6_cmp_arithmetic_duality.tex`, lines 2602–2660 (`thm:cubic-sign` and `prop:cubic-countermodel`). The tensor comparison requires the source identification fixed in advance.

## Release history

Research proposal with a preliminary calculation. No standalone manuscript or independent review has been released for this project.
