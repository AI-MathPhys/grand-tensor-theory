# Work Resolution versus Preservation of a Quantum Instrument

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-004** · [Formerly GTT-030](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L388-L393) · [Programme PDF, p. 15](../../../draft_notes/Publication_Programme.pdf#page=15)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* | 21 of 33 · Original programme | 8–16 person-weeks |

## Scope

Measure the price of recording work while preserving the complete history instrument, including its quantum output and any external reference. Overlap of the work distributions is the main variable.

## Proposed abstract

A measurement of work can alter the history it is meant to describe. We study joint instruments that report work while retaining both a history record and its quantum output. For perfectly distinguishable work sectors, compatibility requires the history instrument to factor through dephasing of the input into those sectors. We ask how much disturbance is unavoidable when the work distributions overlap. The target is a tight trade-off between resolution and preservation, including an optimal joint instrument and examples attaining the bound at intermediate resolutions.

## Research plan

V158 gives the exact dephasing criterion for distinguishable work sectors and a disturbance inequality when event labels are forgotten. A sharp bound for the labelled instrument requires its own optimization.

- [ ] Specify an operational error for the combined classical and quantum output. Check the sharp work limit against the dephasing criterion.
- [ ] Optimize compatible joint instruments for a family of overlapping work laws. Identify the step at which retaining the quantum output constrains the construction.
- [ ] Give an attaining instrument and matching lower bound at an intermediate resolution. Compare the result with ordinary joint measurability.

## Related papers

[GTT-CTL-001](../../CTL-quantum-control/CTL-001-finite-charge-references/) quantifies recovery with a constrained reference. Here the information extracted by a second measurement limits the preserved channel. Both problems can use the operational framework of [preprint P](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/).

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 11.314 · Exact compatibility of spectral work and complete histories](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L55217-L55231) (p. 692) · `v137:history-work-compatibility`
- [Theorem 11.316 · Work calibration versus retained quantum disturbance](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L55337-L55357) (p. 694) · `v136:work-accuracy-disturbance`
