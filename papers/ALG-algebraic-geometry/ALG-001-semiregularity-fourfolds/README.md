# Semiregularity Obstructions on Abelian Fourfolds

[All papers](../../README.md) · [Algebraic Geometry and Deformation Theory](../README.md) · **GTT-ALG-001** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Algebraic Geometry* | **In reserve** · [Archive studies](../../README.md#archive-studies) | 18–36+ person-weeks |

> **In reserve.** Compute the obstruction directions realized in one geometric family and test semiregularity on them.

## Scope

For a simple object on a complex abelian fourfold, when does a nontrivial kernel of the degree-two semiregularity map contain obstruction classes that actually arise? Start with a rank-one coherent sheaf of trivial determinant and finite translation stabilizer. State the base family and deformation problem explicitly.

## Proposed abstract

A dimension count excludes injectivity on the entire second self-extension space in some proposed constructions. It leaves open whether semiregularity detects all obstruction classes along a specified deformation. We will compare the actual deformation problem with a computable subspace containing its obstructions, and test whether the restricted map can be injective when the full map cannot.

## From dimensions to realized obstructions

Write $e_i=\dim_\mathbb C\mathrm{Ext}^i(E,E)$ and $q=\chi(E,E)$. Work with a simple sheaf or require explicitly that self-extensions outside degrees zero through four vanish. Simplicity alone for a general perfect complex does not supply that vanishing. Translation and degree-zero line-bundle twist give four tangent directions each. Check independence using the finite translation stabilizer and the determinant differential. With trivial canonical bundle, Serre duality then gives

$$
e_1\ge8,\qquad e_2=q-2+2e_1\ge q+14,\qquad
\dim HH_{-2}(A)=\sum_{p=0}^{2}\binom4p\binom4{p+2}=28 .
$$

For the stipulated map $\sigma_E:\mathrm{Ext}^2(E,E)\to HH_{-2}(A)$ this forces kernel dimension at least $\max(0,q-14)$. Under the conditional quotient formula $q=16d(d+1)/(d+9)$, the examples $d=3,9$ give lower bounds 2 and 66. Verify existence and descent of any geometric example independently of these formal numbers.

Let $B$ map a finite parameter space to $\mathrm{Ext}^2$ with image containing the obstruction directions under consideration. Then $\dim(\ker\sigma_E\cap\mathrm{im}B)=\mathrm{rank}B-\mathrm{rank}(\sigma_E B)$. The mathematical task is to construct and justify $B$. A calculation limited to second order cannot certify higher lifts.

## Research plan

- [ ] Fix one explicit sheaf and abelian fourfold, coefficient field, polarization and local deformation germ. Verify simplicity, determinant, rank and stabilizer. Audit the proposed finite quotient including freeness, integrality and descent, or choose a documented alternative.
- [ ] Construct a resolution and compute the translation and twist maps. Check the trace splitting and self-extension dimensions by two methods. State the Hochschild indexing and the comparison with the particular semiregularity map used.
- [ ] Evaluate the first obstruction products on a basis of admissible tangent directions. Compare their span with the full kernel and compute the restricted ranks with exact coefficients. Include a family with a known unobstructed orbit as control.
- [ ] Identify a specific small extension and lift for a claimed invisible obstruction. Conversely, for a positive result bound all possible obstruction images over the specified germ, including changes in intermediate lifts. State explicitly how far in order the calculation applies.
- [ ] Compare trace-free deformations and deformations with fixed characteristic class. Verify the assumptions connecting obstruction images to variation of Hodge type before inferring any lift.
- [ ] Separate formal compatibility, effectivity, algebraization and a global cycle construction. Record precisely which of these implications has independent geometric support.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

The script computes the target dimension and the two conditional lower bounds. Two toy maps with redundant source columns illustrate the difference between full and restricted injectivity. They are linear algebra examples without an asserted sheaf realization.

## What would justify a separate paper?

Keep in reserve until an actual geometric family yields an invisible obstruction or an injectivity theorem on a justified space of possible obstructions. Failure of a sufficient test for one construction has no implication for the Hodge conjecture or for other constructions of Weil classes.

## Related papers and prior work

Compare the hypotheses on the object and its deformation with [Markman's work on secant sheaves](https://arxiv.org/abs/2509.23403). For a methodological comparison, [GTT-GEO-006](../../GEO-emergent-geometry/GEO-006-gauge-stabilizers/) also separates a full linearized problem from the directions that require correction. The deformation complexes are different.

## Source passages

A. Pélissier, `Millenium-notes/Hodge.tex`, V12, lines 12740–12958 (orbit tangents, Euler count and correction of the V11 test) and 12976–13147 (the restricted criterion and its conditional use).

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
