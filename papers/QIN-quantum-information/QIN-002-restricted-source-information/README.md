# How Much Fisher Information Survives a Restricted Source Family?

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-002** · [Formerly GTT-019](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L395-L400) · [Programme PDF, p. 15](../../../draft_notes/Publication_Programme.pdf#page=15)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Electronic Journal of Statistics* | 22 of 33 · Original programme | 7–14 person-weeks |

## Scope

Determine the range of visible Fisher information when a restricted set of perturbations is known exactly. Specify whether the observations include a covariance panel, marginal laws or the full generator on the retained variables.

## Proposed abstract

A restricted family of source perturbations gives access to only part of a statistical score. Projection onto the observed span yields a lower bound for the Fisher information visible in the field. A positive binary model illustrates how knowledge of an entire retained generator can leave additional information undetermined. We ask for the range of visible information over all laws compatible with the observations. Sharp endpoints, with models attaining them, would distinguish a genuine loss of identifiability from the limitations of a particular estimator.

## Research plan

V158 gives a sharp interval under Gram and cross-moment constraints. The Standard Model–Einstein manuscript gives a positive binary example preserving the entire restricted generator. These observation models impose different constraints on extremizers.

- [ ] Fix the admissible family of laws, positivity assumptions and measured statistics. Reconstruct both the projection bound and the binary example.
- [ ] Construct compatible extremizers for that observation model or establish a sharp minimax bound. Specify whether an endpoint is attained or only approached.
- [ ] Compare the result with existing renewal studies of incomplete observations. If only the projection argument remains, integrate it into a broader measurement paper.

## Related papers

[Preprint P](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) and [preprint D](../../GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) consider exact recovery under specified tests. Here the experiment is incomplete by design. The conditioning problems in [GTT-REN-001](../../REN-renewal-dynamics/REN-001-two-gap-renewal/) and [GTT-QIN-003](../QIN-003-heralded-source-tests/) give possible applications.

[Collective emergence and memory, V3](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2436-L2448) provides a comparison. The pooled-path example gives identical observations for distinct mechanisms. Compare its decision problem with identification of the score under a restricted family.

## Source passages

### [Renewal Standard Model–Einstein Continuum Emergence · V17](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex)

- [Finite certificate for field-visible information](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L10644-L10668) · `thm:common-cause-finite-certificate`
- [All retained-source orders do not determine visible information](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L10748-L10771) · `thm:retained-source-nonidentification`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 16.862 · Sharp non-identifiability of the visible Fisher scalar](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L180967-L180984) (p. 2213) · `thm:GT86-sharp-visible-information`
