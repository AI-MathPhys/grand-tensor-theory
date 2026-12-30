# The Energy-Density Threshold and the Mass Gap in Relativistic Quantum Field Theory

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-002** · [Formerly GTT-008](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L450-L455) · [Programme PDF, p. 19](../../../draft_notes/Publication_Programme.pdf#page=19)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* | 29 of 33 · Original programme | 12–26+ person-weeks |

## Scope

Compare the vacuum gap with the first energy visible to the centred energy density in a specified relativistic theory. The stress tensor must generate time translations on the entire field algebra.

## Proposed abstract

Can a single local observable detect the vacuum gap of a relativistic field theory? Let $g$ be the gap and $m_T$ the lower spectral threshold seen by the centred energy density. Under locality, the spectrum condition and a conserved covariant stress tensor generating time translations on the whole field algebra, we investigate the inequality $g\leq m_T\leq2g$. The key issue is whether the local Ward identity and spectral support exclude a lighter sector invisible to energy-density measurements. A free massive field tests sharpness at the two-particle threshold.

## Research plan

The Yang–Mills manuscript derives the proposed inequality through a zero-transfer exclusion lemma. The gap comparison is only as strong as the support argument used in that lemma.

- [ ] Check that the distributional support hypothesis follows from locality and the spectrum condition without assuming the desired exclusion. Stop the argument at any circular implication.
- [ ] Audit smearing, common operator domains and removal of the charge cutoff. Test a decoupled lighter sector against the full translation hypothesis.
- [ ] Use the free massive field to check sharpness at the two-particle threshold. Distinguish a conditional spectral comparison from existence of a gapped theory.

## Related papers

This is a conditional theorem about a given relativistic theory. It can proceed independently of [GTT-SPC-003](../SPC-003-growing-torus-spectra/). Neither the classical stress analysis of [preprint V](../../GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/) nor the compactness result sought in [GTT-GEO-002](../../GEO-emergent-geometry/GEO-002-curvature-compactness/) supplies its quantum hypotheses.

## Source passages

### [Renewal Yang–Mills Theory · V19](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex)

- [Exclusion of zero momentum transfer](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L20306-L20311) · `lem:stress-transfer`
- [Detection by the energy density](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L20350-L20357) · `thm:stress-charge-gap`
- [A common invariant mass measure](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L20442-L20452) · `lem:stress-mass-measure`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 16.913 · Energy-density/Hamiltonian incidence](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L183373-L183386) (p. 2242) · `thm:SMOS-energy-Hamiltonian-incidence`
- [Theorem 16.914 · Commutator Ward data determine energy only after a vacuum anchor](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L183394-L183418) (p. 2242) · `thm:SMOS-energy-commutator-anchor`
