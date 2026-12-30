# Ward Identities after Spectral Truncation

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-014** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Letters in Mathematical Physics* | Priority 4 of 5 · [Archive studies](../../README.md#archive-studies) | 10–20 person-weeks |

**First objective.** Bound the missing mixed variation and determine which source terms restore gauge covariance.

## Scope

Which mixed source derivatives survive removal of high-energy modes? Work first with an invertible finite Hermitian matrix $D$, a spectral projection $E$, its complement $Q$ and an infinitesimal unitary generator $R$. Distinguish holding $E$ fixed, transporting its range and integrating out the discarded block.

## Proposed abstract

A full determinant is invariant under conjugation, yet a determinant on a frozen spectral subspace can acquire a spurious mixed response. We will express this discrepancy in terms of matrix elements between retained and eliminated states, characterize its disappearance on prescribed source spaces, and determine when a large spectral gap controls it. A second test will track the same identity under successive eliminations with moving frames.

## Two ways of varying the cutoff

Choose a local logarithm of $W=-\log\det D$. For $D(t,u)=e^{tR}(D+uN)e^{-tR}$ the mixed derivative is $D^2W[N,[R,D]]+DW[[R,N]]=0$. Compress both variations to the fixed range of $E$. With $C_E=(D|_{E\mathcal H})^{-1}$ the residual becomes

$$
\mathcal D_E(R,N)=-\mathrm{tr}_{E\mathcal H}\big(C_E(ERQNE-ENQRE)\big).
$$

For disjoint retained and discarded spectra at distance $g>0$, estimate each off-diagonal entry of $R$ by its commutator divided by the corresponding eigenvalue difference. Trace Cauchy–Schwarz gives the conservative bound

$$
|\mathcal D_E|\le 2\lVert C_E\rVert_{\rm op}\lVert [R,D]\rVert_F\lVert N\rVert_F/g .
$$

Take $D=\mathrm{diag}(a,a+g)$, $a>0$, retain the first coordinate, set $R_{12}=-R_{21}=1$ and $N_{12}=N_{21}=1$, with zero diagonals. The frozen defect is $-2/a$. The commutator grows with $g$. Replacing $R$ by $R/g$ gives $-2/(ag)$. Transporting the retained basis by $e^{tR}$ makes the mixed derivative zero for this family.

## Research plan

- [ ] Prove the residual identity on a fixed logarithm chart. Characterize its kernel as a bilinear form on the allowed variations. Compare cancellation for a single pair with vanishing for all Hermitian $N$.
- [ ] Optimize the bound using the two complementary blocks together. Find extremizers in Frobenius norm and examine operator-norm bounds with dimension factors. Repeat for an interior spectral cluster and identify the failure at a crossing.
- [ ] Differentiate a transported frame through mixed order. Check invariance under changes of basis within each subspace. Distinguish the exactly conjugated path above from a projector varying in both physical source directions.
- [ ] For block matrix $D$ with hard block $A$, keep both $\det A$ and the Schur complement. Differentiate the inverse, both coupling blocks and the frame. Compare direct elimination with nested elimination using one ordering, and test whether a soft zero invalidates the logarithm while leaving the determinant identity intact.
- [ ] Implement a small gauge-covariant lattice example. Vary the cutoff and volume separately with the same normalized sources. Report the full, frozen, transported and eliminated responses including the contact term. Exhibit a failure when locality or a uniform gap is lost.
- [ ] Specify additional locality, inverse and normalization estimates needed for regulator removal. Keep anomaly cancellation and the full interacting continuum problem separate from the finite determinant calculation.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Symbolic differentiation of the two-level family checks the full Ward cancellation, fixed projection, moving basis and fixed-commutator scaling. It leaves the general sharp bound and uniform lattice estimates open.

## What would justify a separate paper?

Deliver a sharp stability or necessity theorem for the allowed source space and show its consequences on a nontrivial regulated family. The determinant product rule and a two-level counterexample alone are supporting material for the existing determinant project.

## Related papers and prior work

Compare [gauge dependence under material truncation](https://arxiv.org/abs/2005.06499) while keeping the determinant observable explicit. [GTT-GEO-001](../GEO-001-mixed-determinant-response/) compares regularizations of one mixed determinant, [GTT-GEO-004](../GEO-004-bilinear-matching/) treats bilinear matching and [GTT-GEO-010](../GEO-010-variational-closure-einstein-sm/) addresses finite variational closure. [GTT-SPC-010](../../SPC-spectral-theory/SPC-010-lattice-summation/) tests finite shifts from summation order.

## Source passages

A. Pélissier, `5_cmp_esm_perturbative.tex`, lines 420–475 (`prop:compression-defect`) and 1327–1375 (`thm:berezin`). See `esm_perturbative_program.tex`, lines 4464–4498 and 4793–4832, on the transported source space. The gap estimate is a starting bound for review.

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
