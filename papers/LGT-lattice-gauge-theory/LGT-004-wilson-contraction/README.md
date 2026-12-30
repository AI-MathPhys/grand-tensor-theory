# A Volume-Uniform Contraction Bound for the Strong-Coupling Wilson Transfer

[All papers](../../README.md) · [Lattice Gauge Theory and Renormalization](../README.md) · **GTT-LGT-004** · [Formerly GTT-017](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L419-L424) · [Programme PDF, p. 17](../../../draft_notes/Publication_Programme.pdf#page=17)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Letters in Mathematical Physics* | 25 of 33 · Original programme | 6–12 person-weeks |

## Scope

Control the Perron-normalized Wilson transfer on every centre-neutral state orthogonal to the vacuum in the strong-coupling regime. The conclusion concerns lattice time.

## Proposed abstract

In the strong-coupling regime, decay of correlations for a chosen observable can be weaker evidence than contraction on a complete sector. We study the Wilson transfer normalized by its leading eigenvalue, restricted to centre-neutral states orthogonal to the vacuum. The candidate estimate gives a norm strictly below one uniformly in spatial sizes $L\geq6$ for $0<\beta<1/18$. We ask how the resulting covariance bounds compare with strong-coupling expansions and whether the argument can control an entire boundary channel or reach a wider interval.

## Research plan

The Yang–Mills manuscript treats the bare Wilson law. V158 also gives a heat-kernel/Wilson slab estimate with different parameters. A numerical comparison requires the same transfer, sector and observable class.

- [ ] Rebuild the contraction for $L\geq6$ and $0<\beta<1/18$. Track the vacuum subtraction and the volume dependence of every constant.
- [ ] Compare covariance decay with strong-coupling expansions under the same normalization. Check which step limits the admissible interval.
- [ ] Extend the interval or prove a boundary-channel estimate. If the contribution remains a benchmark, include it with [GTT-SPC-005](../../SPC-spectral-theory/SPC-005-certified-transfer-spectra/).

## Related papers

Use this as an analytic benchmark for the certificate in [GTT-SPC-005](../../SPC-spectral-theory/SPC-005-certified-transfer-spectra/). The weak-coupling scaling problem in [GTT-SPC-003](../../SPC-spectral-theory/SPC-003-growing-torus-spectra/) lies in a different regime. A lattice contraction alone leaves the physical excitation scale open.

## Source passages

### [Renewal Yang–Mills Theory · V19](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex)

- [Volume-independent bare Wilson transfer contraction](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L26779-L26798) · `thm:bare-Wilson-neutral-gap`
- [A complete gap test using three finite partition integrals](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L27074-L27098) · `v18-native:finite-partition-gap`
- [Weak-coupling obstruction](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L27982-L27989) · `thm:exchange-obstruction`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 21.119 · Volume-uniform strong-electric $SU(3)$ slab gap](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L198603-L198629) (p. 2419) · `thm:YM-strong-electric-gap`
- [Proposition 21.171 · Physical-time calibration of cutoff contraction](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L200803-L200818) (p. 2444) · `prop:YM-time-calibrated-cutoff-gap`
