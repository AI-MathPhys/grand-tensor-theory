# Low-Lying Wilson Transfer Spectra on Slowly Growing Spatial Tori

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-003** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L480-L485) · [Programme PDF, p. 21](../../../draft_notes/Publication_Programme.pdf#page=21)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* | 33 of 33 · Original programme | 24–52+ person-weeks |

## Scope

Compare the low spectrum of the compact Wilson transfer with the matrix Hamiltonian for fixed sector and level index. Track the growing spatial size separately from any continuum interpretation.

## Proposed abstract

Weak coupling on a spatial torus suggests that a matrix Hamiltonian describes the low spectrum of the compact Wilson transfer. We ask whether this description remains accurate as the volume grows. For each fixed sector and spectral index, the target is convergence of logarithmic eigenvalue ratios relative to the leading eigenvalue, divided by $h=\gamma^{-1/3}/L$, to matrix-Hamiltonian energy differences. The proposed regime permits even side lengths $L=O(\gamma^c)$ with $c<1/6$. The decisive estimate must control every near-leading state, including excursions through high-frequency modes.

## Research plan

The Yang–Mills manuscript states both a fixed-volume comparison and a growing-volume result on a specified critical branch. The first task is to verify both spectral inequalities for the original compact transfer, including the return through discarded modes.

- [ ] At fixed volume construct trial states and control all near-leading states outside the localization region. Check both eigenvalue inequalities before increasing the volume.
- [ ] Track the sector, energy window and side length in the normalized remainder. Verify that the return through high-frequency modes is $o(h)$ relative to the actual Perron normalization.
- [ ] Test the full estimate on even tori with $L=O(\gamma^c)$ for $0\le c<1/6$. Restrict the paper to fixed volume if only that comparison survives and is independently substantial.

### Error budget for expanding tori

Track the three candidate contributions $L^2\gamma^{-1/3}$, $L^4\gamma^{-2/3}$ and $L^3\gamma^{-1}$. All three vanish in the proposed range. The remaining question is whether they bound the error in the actual normalized spectral problem, including excursions out of the retained space. A positive limiting coefficient on this lattice scale leaves physical time calibration and a continuum mass gap open.

## Related papers

[GTT-LGT-002](../../LGT-lattice-gauge-theory/LGT-002-wilson-plaquette-concentration/), [GTT-SPC-004](../SPC-004-su3-cube/), [GTT-SPC-005](../SPC-005-certified-transfer-spectra/) and [GTT-LGT-003](../../LGT-lattice-gauge-theory/LGT-003-gauge-block-averages/) supply potential tests of different estimates. Each comparison must be justified for the original transfer. The observable theorem in [GTT-SPC-002](../SPC-002-energy-density-threshold/) has separate assumptions.

The reserve project [GTT-SPC-008](../SPC-008-critical-network-locality/) studies a growing random network and tests whether slow modes contribute to a fourth cumulant after exact gradient cancellations.

## Source passages

### [Renewal Yang–Mills Theory · V19](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex)

- [Ordered native spectrum at fixed spatial regulator](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L15539-L15558) · `thm:native-critical-spectrum`
- [Ordered critical spectrum on a growing regulator](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L15681-L15699) · `thm:native-joint-spectrum`
- [Schur reduction with the stationary metric](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L16305-L16349) · `thm:v18-transport-stationary-Schur`
- [A native but insufficient Perron-ratio bound](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L16533-L16543) · `prop:native-crude-Harnack`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Proposition 21.171 · Physical-time calibration of cutoff contraction](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L200803-L200818) (p. 2444) · `prop:YM-time-calibrated-cutoff-gap`
