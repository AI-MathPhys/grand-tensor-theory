# Certified Spectral Bounds for Truncated Non-Abelian Transfer Operators

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-005** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L426-L431) · [Programme PDF, p. 17](../../../draft_notes/Publication_Programme.pdf#page=17)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Computational Physics* | 26 of 33 · Original programme | 14–28+ person-weeks |

## Scope

Enclose a nontrivial spectral ratio of an infinite-dimensional compact transfer using a computation on a finite representation space. Include trajectories that leave the retained subspace and return.

## Proposed abstract

A spectral calculation on a truncated representation space can miss a slowly decaying mode of the full transfer operator. We propose a certificate combining a finite-dimensional computation with an operator bound on the omitted component, including excursions that return to the retained space. The calculation should enclose a nontrivial spectral ratio or contraction factor using rigorous rounding. We ask how the enclosure and computational cost depend on the representation cutoff, volume and sector. A complete reproducible example is essential to establish when the method is useful.

## Research plan

The Yang–Mills manuscript converts a relative omitted-component estimate into a norm bound and specifies a sufficient tail budget for the cube. A numerical enclosure depends on verifying those premises for the operator being computed.

- [ ] Choose a sector and cutoff, assemble the actual retained operator and compute rigorous intervals for its spectral data.
- [ ] Bound the omitted part and the return term in the same normalization. Combine both errors with rounding to certify a nontrivial enclosure.
- [ ] Publish reproducible inputs, execution costs and sensitivity to truncation and volume. If only the cube gives a substantive example, combine the computation with [GTT-SPC-004](../SPC-004-su3-cube/).

## Cross-check with a localized Weil form

Compare the transfer enclosure with the [Legendre–Schur calculation in ANT-003](../../ANT-analytic-number-theory/ANT-003-dirichlet-weil-positivity/). In each case record the retained block, the coupling into discarded modes, and the bound on the inverse there. Test a two-dimensional compression with diagonal entries 1 and 3 and off-diagonal entries 2. The first diagonal entry is positive while its Schur complement is $-1/3$.

The arithmetic draft's `thm:acq-schur-bracket` uses lower coercivity for an unbounded form. For a compact transfer derive the appropriate spectral-parameter separation before using a resolvent estimate. Report which terms require a new argument. The target here remains an enclosure of a non-Abelian transfer ratio.

## Related papers

Select a benchmark from [GTT-SPC-004](../SPC-004-su3-cube/) or [GTT-LGT-004](../../LGT-lattice-gauge-theory/LGT-004-wilson-contraction/). The operator certificate complements the correlation-based errors in [GTT-SPC-001](../SPC-001-transfer-multiplet-curvature/). A finite enclosure can test an estimate in [GTT-SPC-003](../SPC-003-growing-torus-spectra/) without establishing its asymptotic uniformity.

## Source passages

### [Renewal Yang–Mills Theory · V19](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex)

- [Uniform native finite transfer approximation](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L23585-L23600) · `thm:native-uniform-finite-transfer`
- [Retained contraction with a relative omitted-component bound](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L23765-L23791) · `thm:deficit-weighted-head`
- [Relative transfer tail and complete-head ratio](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L28135-L28158) · `prop:native-SU3-complete-head-ratio`
- [A sufficient higher-tail budget for the full cube](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L28820-L28832) · `crit:cube-higher-tail`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 21.168 · Dense centre-neutral Wilson core and exact full-gap Gram compiler](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L200626-L200670) (p. 2442) · `thm:YM-full-network-compiler`
