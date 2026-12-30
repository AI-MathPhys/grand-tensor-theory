# Frobenius Rigidity and the Choice of a Common Marking in a Genus-Two Family

[All papers](../../README.md) · [Symplectic Dynamics and Arithmetic Reconstruction](../README.md) · **GTT-ARI-003** · [Formerly GTT-023](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L350-L355) · [Programme PDF, p. 12](../../../draft_notes/Publication_Programme.pdf#page=12)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *International Journal of Number Theory* | 16 of 33 · Original programme | 12–26+ person-weeks |

## Scope

Determine which choices are needed to compare Frobenius operators at two primes in one marked genus-two family. Separate normalization within a fibre from alignment between fibres.

## Proposed abstract

Knowing Frobenius data at two primes leaves a relative choice of basis when the data are compared in a single fibre. We study this ambiguity in a genus-two family with marked Gauss–Manin connection. The first question is whether all horizontal endomorphisms over the global $3$-adic overconvergent ring are scalar, so that trace normalization can select a Frobenius structure. The second is what further marking is required to compare the rows at $3$ and $5$. A finite-precision mixed return calculation would measure the consequences of that choice.

## Research plan

The arithmetic manuscript gives a scalar endomorphism claim over the global overconvergent ring at 3 and selects a Frobenius matrix by trace. V158 treats the remaining relative change of basis once a common fibre has been supplied.

- [ ] Verify geometric monodromy, scalar descent and the trace condition at 3. Explain why the algebraic calculation alone does not settle the overconvergent case.
- [ ] Specify a common marking for the data at 3 and 5. Vary the permitted basis choices to determine which mixed quantities are intrinsic.
- [ ] Produce a reproducible mixed return with certified precision. If established comparison theory settles every step, retain the example in [GTT-ARI-001](../ARI-001-symplectic-returns/).

## Related papers

Use [GTT-ARI-001](../ARI-001-symplectic-returns/) for identification within each fibre. Even a solution of the sign problem in [GTT-ARI-002](../ARI-002-symplectic-lifting/) leaves the relative position of those fibres to be specified independently.

## Source passages

### [Finite Recognition and Obstructions for Arithmetic–Wilson Correspondences](../../../draft_notes/Arithmetic_Wilson_Monograph.tex)

- [Exact interior coordinate for the cross-prime source gauge](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L4301-L4331) · `thm:mixed-prime-coordinate`
- [Global overconvergent rigidity and Frobenius selection](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L4810-L4834) · `thm:am-dagger-rigidity`
- [Compatible finite markings determine one marked operator](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L5861-L5875) · `prop:am-operator-orbit-limit`
- [Homogeneous finite-precision comparison](../../../draft_notes/Arithmetic_Wilson_Monograph.tex#L5944-L5974) · `thm:am-homogeneous-comparison`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 17.96 · Algebraic horizontal rigidity of the marked family](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L190371-L190385) (p. 2326) · `thm:ar088-horizontal-rigidity`
- [Proposition 17.98 · An anchored Frobenius graph and a precision bound](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L190490-L190510) (p. 2328) · `prop:GT84-anchored-return`
- [Theorem 29.53 · The interior cross-prime Gram removes the relative gauge](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L209772-L209804) (p. 2548) · `thm:ar-cross-prime-interior`
