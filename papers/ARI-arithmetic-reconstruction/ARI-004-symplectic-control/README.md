# Dense Symplectic Control with Exact Arithmetic Obstructions

[All papers](../../README.md) · [Symplectic Dynamics and Arithmetic Reconstruction](../README.md) · **GTT-ARI-004** · [Formerly GTT-024](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L358-L363) · [Programme PDF, p. 13](../../../draft_notes/Publication_Programme.pdf#page=13)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *SIAM Journal on Control and Optimization* | 17 of 33 · Original programme | 10–20 person-weeks |

## Scope

Quantify the length of words that approximate symplectic targets and their calibration derivatives using a fixed signed alphabet. Count every primitive operation and each inverse in the same cost model.

## Proposed abstract

A finite alphabet of signed operations may approximate a continuum of symplectic targets while excluding particular spectra from every exact word. We study a rational realization for which the real closure, the invariant forms and the coefficient ring impose different restrictions. The proposed quantitative problem is to synthesize a target together with a fixed number of derivatives with respect to calibration errors. We seek constructive word-length estimates at a given accuracy and matching obstructions in the same cost model. This would quantify the distinction between exact realization and robust approximation.

## Research plan

The arithmetic manuscript supplies a fixed-order approximation bound and a test for the accuracy of a given word on a calibration box. Constructing a uniformly accurate family over a fixed box is a stronger task.

- [ ] Verify the real closure, the lift to the symplectic cover and the restrictions on exact spectra imposed by the coefficient ring.
- [ ] Construct a sequence of words for a specified target and calibration order. Track how the valid radius depends on word length.
- [ ] Compare upper and lower bounds for the same accuracy, radius and operation count. Test whether a dynamical obstruction adds information beyond denominators.

## Related papers

[GTT-ARI-001](../ARI-001-symplectic-returns/) identifies an intertwiner from data. This paper asks which operations a prescribed alphabet can implement. Its control problem can be stated without the geometric marking of [GTT-ARI-003](../ARI-003-frobenius-markings/).

## Source passages

### [Finite Recognition and Obstructions for Arithmetic–Wilson Correspondences](../../../draft_notes/Arithmetic_Wilson_Monograph.tex)

- [Ordinary density with exact arithmetic nonattainment](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L10883-L10891) · `thm:cartan-dense-nonattainment-new`
- [Constructive length bound for a fixed calibration order](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L11115-L11148) · `thm:calibration-polylog-new`
- [Primitive-word robustness and its necessary length scale](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L11246-L11274) · `thm:cartan-word-robustness-new`
- [Complete verification of strict fixed-box accuracy](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L11507-L11521) · `prop:calibration-strict-box-verification`
- [Inverse-consistent calibration need not be uniform in length](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L11543-L11557) · `prop:cartan-static-nonuniform-new`
