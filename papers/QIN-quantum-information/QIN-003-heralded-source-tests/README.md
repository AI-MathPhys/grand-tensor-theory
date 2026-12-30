# Finite Preparation Tests for Heralded Coherent Quantum Sources

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-003** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L365-L370) · [Programme PDF, p. 13](../../../draft_notes/Publication_Programme.pdf#page=13)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum Information and Computation* | 18 of 33 · Original programme | 7–14 person-weeks |

## Scope

Certify a four-dimensional successful operation from finitely many preparations while allowing an unobserved record. Distinguish recovery of output rays, relative amplitudes and entanglement with a reference.

## Proposed abstract

A device announces success and returns a quantum state. How many input preparations certify that its successful operation acts coherently on a four-dimensional space? Starting from four basis preparations and a full-support superposition, we distinguish agreement of pure output rays from preservation of superpositions and of correlations with a retained reference. We examine what side records can reveal about the input even on successful trials. The objective is a minimal preparation theorem or an explicit stability bound showing how errors grow as the success probability decreases.

## Research plan

The arithmetic manuscript shows how the rank of the output on one full-support superposition identifies the Choi rank under ideal basis tests. Equal basis success probabilities are needed for a scaled unitary in this setting.

- [ ] Verify the five preparations for one trace-nonincreasing branch, including a test in which the success probabilities differ.
- [ ] Construct two maps that agree on a smaller panel or derive a stability bound with explicit dependence on the minimum success probability.
- [ ] Compare the error guarantee with process tomography and track information retained in side records. If only a reset test survives, assess whether it changes the monitoring model of [GTT-QIN-001](../QIN-001-causal-quantum-stopping/).

## Related papers

[GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) and [GTT-GEO-009](../../GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) already contain recognition tests. The new issue is conditioning on success. A special case could strengthen [GTT-QIN-001](../QIN-001-causal-quantum-stopping/), while [GTT-QIN-005](../QIN-005-sequential-quantum-memory/) concerns repeated operations.

[GTT-QIN-006](../QIN-006-hidden-renewal-instruments/) asks which branches can be identified when the announcement itself is incomplete. [GTT-QIN-007](../QIN-007-predictive-screens/), held in reserve, asks when a common recovery map preserves an entire code.

## Source passages

### [Finite Recognition and Obstructions for Arithmetic–Wilson Correspondences](../../../draft_notes/Arithmetic_Wilson_Monograph.tex)

- [Five-preparation coherent carrier recognition](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L7244-L7270) · `thm:five-preparation-carrier`
- [Coherent-extension rigidity and quantitative composition](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L7323-L7352) · `thm:lc-extension-rigidity`
- [Correlation-matrix classification of coherent records](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L8822-L8850) · `ss-thm-record-completions`
- [Minimal pairwise phase tests and complete error control](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L8893-L8925) · `ss-thm-record-fringes`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 29.37 · Five preparations certify a heralded unitary bridge](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L208709-L208728) (p. 2535) · `thm:GT90-five-preparation-bridge`
