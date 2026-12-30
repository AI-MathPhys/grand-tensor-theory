# Recovering Symplectic Intertwiners from Six Adjoint Return Matrices

[All papers](../../README.md) · [Symplectic Dynamics and Arithmetic Reconstruction](../README.md) · **GTT-ARI-001** · [Formerly GTT-006](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L273-L278) · [Programme PDF, p. 7](../../../draft_notes/Publication_Programme.pdf#page=7)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Linear Algebra and its Applications* | 06 of 33 · Original programme | 5–10 person-weeks |

## Scope

Recover a rank-four symplectic intertwiner from labelled two-source data for two specified semisimple spectral patterns. The transfer acts on a ten-dimensional adjoint space.

## Proposed abstract

Can six small matrices identify a symplectic transformation up to an intertwiner? We use two labelled source squares in a ten-dimensional adjoint representation and their $2\times2$ return matrices at lags zero through five. When the iterates through depth four span the space, a shifted Gram construction determines an isometry. We investigate when the source constraints force that isometry to be $\pm\operatorname{Ad}(h)$ for a symplectic intertwiner $h$. Two semisimple spectral patterns in characteristic zero allow the repeated-eigenvalue and support exceptions to be examined explicitly.

## Research plan

The arithmetic manuscript distinguishes the six-lag identification of a saturated transfer from the additional lift to a symplectic map. Its sharpness example concerns universal consecutive-lag tests. Minimality within the restricted symplectic family needs its own argument.

- [ ] Write down both spectral polynomials. Reconstruct the ordinary and shifted Gram matrices from lags zero through five, checking the bilinear and Hermitian conventions.
- [ ] Rebuild the repeated-weight proof and isolate the role of isotropy in the second pattern. Compare full orbit cyclicity with depth-four saturation.
- [ ] Give an explicit counterexample without cyclicity. Limit the minimality statement to the class covered by a counterexample.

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
