# Frobenius Rigidity and the Choice of a Common Marking in a Genus-Two Family

[All papers](../../README.md) · [Symplectic Dynamics and Arithmetic Reconstruction](../README.md) · **GTT-ARI-003** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L350-L355) · [Programme PDF, p. 12](../../../draft_notes/Publication_Programme.pdf#page=12)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *International Journal of Number Theory* | 16 of 33 · Original programme | 12–26+ person-weeks |

## Scope

Determine which choices are needed to compare Frobenius operators at two primes in one marked genus-two family. Separate normalization within a fibre from alignment between fibres.

## Proposed abstract

Knowing Frobenius data at two primes leaves a relative choice of basis when the data are compared in a single fibre. We study this ambiguity in a genus-two family with marked Gauss–Manin connection. The first question is whether all horizontal endomorphisms over the global $3$-adic overconvergent ring are scalar, so that trace normalization can select a Frobenius structure. The second is what further marking is required to compare the rows at $3$ and $5$. A finite-precision mixed return calculation would measure the consequences of that choice.

## What a second prime can identify

Keep the local conjugacy classes, a chosen identification of fibres and a geometric rule selecting that identification as three separate inputs. Local characteristic polynomials remain unchanged under independent conjugations. For an algebraic comparison over a declared common field, fix a Lagrangian and a complementary normalized frame. Write the first block column of a transverse return as $(A_p,C_p)^T$ with $C_p$ invertible. In this chart set

$$
Z_p=A_p C_p^{-1},\qquad X_{pq}=Z_p-Z_q,\qquad
X_{pq}+X_{qr}=X_{pr}.
$$

The matrices $Z_p$ are symmetric by isotropy. A common shift of origin cancels in the difference. A change of source frame acts by congruence, so entries still require a declared basis. The three values of $u^TX_{pq}u$ at the two basis vectors and their sum recover the symmetric matrix by polarization, given access to the mixed pairing. These values are extra data.

## Research plan

The arithmetic manuscript gives a scalar endomorphism claim over the global overconvergent ring at 3 and selects a Frobenius matrix by trace. V158 treats the remaining relative change of basis once a common fibre has been supplied.

- [ ] Verify geometric monodromy, scalar descent and the trace condition at 3. Explain why the algebraic calculation alone does not settle the overconvergent case.
- [ ] Specify a common marking for the data at 3 and 5. Vary the permitted basis choices to determine which mixed quantities are intrinsic.
- [ ] Produce a reproducible mixed return with certified precision. If established comparison theory settles every step, retain the example in [GTT-ARI-001](../ARI-001-symplectic-returns/).

- [ ] List the comparison field, source vectors, dual frame, normalizations and geometric choices used to put the two rows together. Avoid subtracting a $3$-adic matrix from a $5$-adic matrix without an explicit comparison. Describe the locus where transversality fails.
- [ ] Conjugate the second return alone by an upper symplectic shear. Exhibit identical separate spectral data with distinct mixed coordinates. Repeat for simultaneous changes of frame and identify the invariant statements.
- [ ] For a third marking check the difference identity as a test of consistency. Bound precision loss in the inverses before polarizing. Document possible branch choices and supply a second compatible local realization if claiming nonselection. If claiming arithmetic identification, prove which global assumptions rule out alternatives beyond any finite list of primes.
- [ ] Use the cubic test in [GTT-ARI-001](../ARI-001-symplectic-returns/) to audit the Lie bracket sign after alignment. Explain why this algebraic sign test leaves the original common marking problem open.

## Reproducible check

[Instructions and output](verification/README.md) · [Python calculation](verification/check.py)

A rational shear preserves the characteristic polynomial and changes the return graph. The three probes recover the mixed symmetric entry. This example is linear algebra and does not construct a geometric comparison between primes.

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

A. Pélissier, `6_cmp_arithmetic_duality.tex`, lines 573–634 (limits of finite-prime selection), 2223–2348 (`thm:anchored-return-coordinates` and `cor:three-response-tomography`) and 2567–2660 (branch and sign tests).

## Release history

Research proposal with a preliminary calculation. No standalone manuscript or independent review has been released for this project.
