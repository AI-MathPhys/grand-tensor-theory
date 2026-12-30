# A Volume-Uniform Contraction Bound for the Strong-Coupling Wilson Transfer

[All papers](../../README.md) · [Lattice Gauge Theory and Renormalization](../README.md) · **GTT-LGT-004** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L419-L424) · [Programme PDF, p. 17](../../../draft_notes/Publication_Programme.pdf#page=17)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Letters in Mathematical Physics* | 25 of 33 · Original programme | 6–12 person-weeks |

## Scope

Control the Perron-normalized Wilson transfer on every centre-neutral state orthogonal to the vacuum in the strong-coupling regime. The conclusion concerns lattice time.

## Proposed abstract

In the strong-coupling regime, decay of correlations for a chosen observable can be weaker evidence than contraction on a complete sector. We study the Wilson transfer normalized by its leading eigenvalue, restricted to centre-neutral states orthogonal to the vacuum. The candidate estimate gives a norm strictly below one uniformly in spatial sizes $L\geq6$ for $0<\beta<1/18$. We ask how the resulting covariance bounds compare with strong-coupling expansions and whether the argument can control an entire boundary channel or reach a wider interval.

## A separate strong-electric comparison

Keep the bare Wilson estimate above as the main question. For a second benchmark let $C_\kappa$ be the product of SU(3) electric heat-kernel convolutions and $W_\eta=\exp[-\eta\sum_Q(1-\mathrm{Re}\,\chi_3(U_Q)/3)/2]$. Divide $W_\eta C_\kappa W_\eta$ by its Perron eigenvalue. In this normalization put $e=\lVert K_\kappa-1\rVert_\infty$ for the one-link heat kernel and $s=12\tanh\eta$. The candidate cylinder comparison for $s+2e<1$ gives the smaller root

$$
r=\frac{2e}{1-s+\sqrt{(1-s)^2-4e^2}},\qquad
\lVert T|_{\Omega^\perp}\rVert\le r.
$$

The archive uses $e\le39/250$ for $\kappa\ge4$ and $s\le2/3$ for $0\le\eta\le1/18$. The resulting endpoint is $9/13$. This range refers to a Wilson **magnetic** weight with heat-kernel electric propagation. The common number $1/18$ gives no identification of $\eta$ with the bare Wilson $\beta$.

## Research plan

The Yang–Mills manuscript treats the bare Wilson law. V158 also gives a heat-kernel/Wilson slab estimate with different parameters. A numerical comparison requires the same transfer, sector and observable class.

- [ ] Rebuild the contraction for $L\geq6$ and $0<\beta<1/18$. Track the vacuum subtraction and the volume dependence of every constant.
- [ ] Compare covariance decay with strong-coupling expansions under the same normalization. Check which step limits the admissible interval.
- [ ] Extend the interval or prove a boundary-channel estimate. If the contribution remains a benchmark, include it with [GTT-SPC-005](../../SPC-spectral-theory/SPC-005-certified-transfer-spectra/).

- [ ] Recompute the SU(3) character tail with the declared Casimir convention. Bound every spatial and temporal one-link influence with normalized conditional densities and account for repeated incidences on small tori.
- [ ] Rebuild the scalar cylinder Green function and the finite-interval domination. Pass to the Perron boundary law, take long powers to remove prefactors and justify the norm estimate on the entire neutral vacuum complement. State where regularity of eigenfunctions enters.
- [ ] Compare the two regulators in a table listing transfer, vacuum, sector, time unit, parameter range and volume restriction. Report lattice decay and calibrated physical decay separately. Use [GTT-LGT-006](../LGT-006-plaquette-memory/) to illustrate why a few measured moments cannot certify the entire complement.

## Reproducible check

[Instructions and output](verification/README.md) · [Python calculation](verification/check.py)

The rational calculation verifies the discriminant, the decaying root and the row bound at the stated worst-case parameters. The heat-kernel tail, the cylinder comparison and any continuum interpretation require independent proof.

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

A. Pélissier, `Yang-Mill/Yang-Mill.tex`, lines 1410–1468, 3431–3489 and 4140–4340. Distinguish the earlier one-step bound $3/4$ at $\eta\le1/25$ from the long-slab estimate.

## Release history

Research proposal with a preliminary calculation. No standalone manuscript or independent review has been released for this project.
