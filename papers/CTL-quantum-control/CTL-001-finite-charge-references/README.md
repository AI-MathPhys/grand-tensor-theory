# Optimal Recovery with a Finite Quantum Charge Reference

[All papers](../../README.md) · [Quantum Control, Symmetry and Reference Frames](../README.md) · **GTT-CTL-001** · [Formerly GTT-029](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L380-L385) · [Programme PDF, p. 14](../../../draft_notes/Publication_Programme.pdf#page=14)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review A* | 20 of 33 · Original programme | 6–12 person-weeks |

## Scope

Optimize a single charge-invariant decoder for a code containing several charge gaps. The reference state is finite and shared by all sectors of the code.

## Proposed abstract

A finite reference permits partial recovery of coherence between sectors of a conserved charge. For a single unit gap, the optimal half-diamond error equals half the deficit of the total trace-norm coherence between adjacent sectors. We ask whether one charge-invariant decoder can attain the separate optima for several gaps simultaneously. The proposed analysis compares the sectorwise choices of partial isometries and seeks a consistency condition or an explicit family of incompatible choices. The resulting joint error would quantify the operational cost of a finite reference.

## Research plan

V158 solves the unit-gap problem in half-diamond error and gives an optimal sine-profile reference on a full ladder. The joint problem couples choices of partial isometries that can be made independently for one gap.

- [ ] Reproduce the adjacent-sector trace-norm formula and compare it with existing bounded-reference and coherence-mode results.
- [ ] Choose a code with at least two distinct gaps and determine when their optimizing partial isometries fit one charge-invariant decoder.
- [ ] Prove a joint optimum or a quantified incompatibility with an explicit reference. Use the single-gap sine profile as a calibration check.

## Related papers

[Preprint P](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) supplies realization language. [GTT-QIN-004](../../QIN-quantum-information/QIN-004-work-resolution/) studies coherence lost to a measurement, whereas here the resource is the state supplied to a decoder. A joint paper makes sense if the two bounds share a proof.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 6.62 · Exact recovery capacity of a finite charge reference](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L16798-L16829) (p. 235) · `thm:gt113-reference-capacity`
- [Theorem 6.63 · Energy-constrained reference capacity](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L16873-L16920) (p. 236) · `thm:v114acq-energy-capacity`
