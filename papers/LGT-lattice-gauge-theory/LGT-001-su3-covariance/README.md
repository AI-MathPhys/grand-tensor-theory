# Uniform Low-Temperature Covariance Asymptotics for the Three-Dimensional SU(3) Principal Chiral Model

[All papers](../../README.md) · [Lattice Gauge Theory and Renormalization](../README.md) · **GTT-LGT-001** · [Formerly GTT-002](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L243-L248) · [Programme PDF, p. 5](../../../draft_notes/Publication_Programme.pdf#page=5)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* | 02 of 33 · Original programme | 10–20 person-weeks |

## Scope

Control the aligned spin covariance in the three-dimensional principal chiral model as the temperature decreases. The test of uniformity is the slowest nonconstant mode on an expanding torus.

## Proposed abstract

Spin waves predict an inverse-Laplacian covariance at low temperature. The longest wavelengths are the most sensitive test of this prediction. We consider the nearest-neighbour $\mathrm{SU}(3)$ principal chiral model on even three-dimensional tori, aligning colour fluctuations in a collective frame. For inverse temperature $b$ and mean-zero Green operator $G$, the target is a two-sided form bound of order $b^{-2}G$ on the difference between the aligned covariance and $(6/b)G$ for $L\geq\max(4,b)$. We also seek an upper error of order $b^{-3/2}G$ on all even tori with $L\geq4$.

## Research plan

The Yang–Mills manuscript gives two estimates with different volume hypotheses. The sharper upper error uses $L\geq b$. The argument for the wider range of tori has a weaker upper error.

- [ ] Recompute the factor $6/b$ using one normalization of generators and the mean-zero Laplacian throughout.
- [ ] Remove the auxiliary pinning and track each constant as the volume grows. Identify the step that uses compact group geometry.
- [ ] Evaluate both bounds at the smallest nonzero wave number. If a constant depends on volume, isolate the first failing estimate and narrow the claimed regime.

## Related papers

This covariance problem is independent of [preprint P](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) and [preprint D](../../GEO-emergent-geometry/GEO-009-action-multiplicity-duality/). The spin measure differs from the Wilson measure in [GTT-LGT-002](../LGT-002-wilson-plaquette-concentration/), so [GTT-SPC-003](../../SPC-spectral-theory/SPC-003-growing-torus-spectra/) would need a separate transfer argument.

## Source passages

### [Renewal Yang–Mills Theory · V19](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex)

- [An exact symmetry-preserving collective frame](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L8960-L8979) · `thm:collective-frame-law`
- [Exact Haar-score regression](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L9300-L9345) · `prop:collective-score-regression`
- [Uniform leading coefficient of the compact covariance](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L9416-L9434) · `thm:collective-covariance-asymptotic`
- [Sharp native covariance on expanding tori](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L9785-L9796) · `thm:compact-cofinal-covariance`
