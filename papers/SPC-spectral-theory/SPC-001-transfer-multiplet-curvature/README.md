# Curvature of Isolated Transfer Multiplets from Two-Time Correlation Determinants

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-001** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L312-L317) · [Programme PDF, p. 10](../../../draft_notes/Publication_Programme.pdf#page=10)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Mathematical Physics* | 11 of 33 · Original programme | 6–12 person-weeks |

## Scope

Estimate the mean curvature of an isolated cluster of energies from measurements at two times, without resolving the individual levels. Treat the gap and endpoint overlap as inputs.

## Proposed abstract

Correlation matrices often resolve a cluster of transfer energies more reliably than its individual members. We seek the mean second derivative of the energies in an isolated leading multiplet of a positive self-adjoint analytic transfer family. With invertible endpoint overlaps and $PT'(0)P=0$ for the spectral projection $P$, subtracting the second log-determinant derivatives at two times cancels the endpoint factor. We aim to bound the remaining finite-time error and identify which information about the unobserved spectral tail must come from a source norm beyond the measured derivatives.

## Research plan

The Standard Model–Einstein manuscript derives cancellation of the endpoint determinant and a finite-time error bound. It also gives examples where measured derivatives leave the unobserved spectral contribution unresolved.

- [ ] Reconstruct the estimator with rotating source vectors and record where invertibility and the compressed first-derivative assumption enter.
- [ ] Vary the overlap down to near singularity and compare with a generalized eigenvalue estimator on the same correlation matrices.
- [ ] Separate finite-time bias from sampling error. Give a regime with a measurable advantage and specify the extra norm needed to bound the tail.

## Related papers

The cube in [GTT-SPC-004](../SPC-004-su3-cube/) offers a possible benchmark if its sector and gap meet the hypotheses. [GTT-SPC-005](../SPC-005-certified-transfer-spectra/) estimates truncation errors in the operator itself. This paper starts with measured correlations.

[GTT-SPC-007](../SPC-007-perron-response/) studies an oriented change in a Perron eigenspace that can persist at constant eigenvalue. Its two-parameter response requires a separate measurement protocol.

## Source passages

### [Renewal Standard Model–Einstein Continuum Emergence · V17](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex)

- [Exact overlap cancellation for an isolated multiplet](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L13247-L13270) · `esm16:thm:multiplet`
- [Quantitative finite-time Hessian enclosure](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L13334-L13354) · `esm16:thm:multiplet-error`
- [Finite correlator jets do not determine a static-response bound](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L13499-L13507) · `esm16:thm:finite-record-obstruction`
- [Source-norm control without a lower transfer floor](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L13583-L13597) · `esm16:thm:source-tail`
