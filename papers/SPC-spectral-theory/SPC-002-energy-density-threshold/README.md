# The Energy-Density Threshold and the Mass Gap in Relativistic Quantum Field Theory

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-002**

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* |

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

This is a conditional theorem about a given relativistic theory. It can proceed independently of [GTT-SPC-003](../SPC-003-growing-torus-spectra/). Neither the classical stress analysis of [GTT-GEO-010](../../GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/) nor the compactness result sought in [GTT-GEO-002](../../GEO-emergent-geometry/GEO-002-curvature-compactness/) supplies its quantum hypotheses.

## Source passages

### [Renewal Yang–Mills Theory](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex)

- [Exclusion of zero momentum transfer](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L20306-L20311) · `lem:stress-transfer`
- [Detection by the energy density](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L20350-L20357) · `thm:stress-charge-gap`
- [A common invariant mass measure](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L20442-L20452) · `lem:stress-mass-measure`

### [The Renewal Grand Tensor](../../../draft_notes/Grand_Tensor_Monograph_V163.tex)

- [Theorem 16.950 · Energy-density/Hamiltonian incidence](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L191414-L191427) (p. 2341) · `thm:SMOS-energy-Hamiltonian-incidence`
- [Theorem 16.951 · Commutator Ward data determine energy only after a vacuum anchor](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L191435-L191459) (p. 2341) · `thm:SMOS-energy-commutator-anchor`
