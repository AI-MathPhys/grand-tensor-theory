# Spectral Memory of SU(3) Plaquette Responses

[All papers](../../README.md) · [Lattice Gauge Theory and Renormalization](../README.md) · **GTT-LGT-006** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Mathematical Physics* | Priority 3 of 5 · Archive study cohort | 12–24 person-weeks |

**First objective.** Locate the loss of a spectral mode and test whether magnetic mixing restores it for the same observable.

## Scope

For a fixed measured observable, how many independent spectral modes determine all its autocorrelations? Start with the centered quadratic response of one adjoint plaquette under the pure-electric SU(3) heat kernel. Keep a separate calculation for the untransformed character.

## Proposed abstract

A channel invisible to one response need not be absent from the transfer spectrum. We will isolate an exceptional coupling at which a representation disappears from a particular plaquette response. We then ask whether a magnetic perturbation restores that overlap or introduces distinct modes with a similar effect on finite observations. Quantitative conditioning should determine how many measurements and what accuracy would distinguish these mechanisms.

## The disappearing mode

For the reversible electric transfer $C_\kappa$, take $F=\chi_8(U_P)$ and center $\Gamma(F)=(C_\kappa(F^2)+F^2-2F C_\kappa F)/2$ in the stationary measure to obtain $g$. With $z=e^{-12\kappa}$, the adjoint character product gives

$$
m_j=\langle g,C_\kappa^jg\rangle=\sum_{a=1}^3 w_a x_a^j,\quad
x=(z,z^2,z^{8/3}),\quad
w=\left((1-z)^2,\tfrac12(1-z)^4,\tfrac14(1+z^{8/3}-2z)^2\right).
$$

The middle coordinate combines conjugate representations. For $H_s=(m_{i+j})_{0\le i,j<s}$, the Vandermonde factorization gives $\det H_3=\prod_a w_a\prod_{a<b}(x_a-x_b)^2$. Strict convexity and the slope at one give exactly one interior zero of $1+z^{8/3}-2z$. At $z_*\simeq0.675975957171$, or $\kappa_*\simeq0.032633147491$, the 27-dimensional character has zero coefficient. The other two nodes remain distinct with positive weights. Thus the exact scalar moment rank falls from three to two while $\det H_2$ stays positive. Loss of overlap says nothing about a degeneracy of the transfer itself.

## Research plan

- [ ] Derive the character product and Casimir exponents with a declared heat-kernel normalization. Check centering and the orthonormal real combination of the two conjugate characters by direct Haar integration.
- [ ] Isolate the root and prove the quadratic order of vanishing of the least eigenvalue of $H_3$ near it. Handle the separate endpoint degeneracies at $z=0,1$. Derive a test for rank two with interval-valued measurements and an explicit indistinguishable three-mode alternative.
- [ ] Introduce the Wilson magnetic multiplier on a fixed finite lattice, normalize by the perturbed vacuum and differentiate both the stationary law and the definition of the response. Compare freezing $g$ with recomputing it under the new transfer.
- [ ] Track the spectral projector of the entire degenerate electric eigenspace before choosing a basis inside it. Separate same-face terms from rectangles and bent two-face loops. Recompute their coefficients for the centered response before using any bare-character calculation.
- [ ] Derive the leading small singular value as a function of detuning and magnetic strength. Test for a displaced zero, a positive minimum or a contribution from new modes. Check perturbative predictions against increasing representation cutoffs with an omitted-tail bound.
- [ ] Compare two volumes with identical local geometry. State whether any error bound is volume independent. Publish the moment tables, error intervals and rank decisions for both observables including failed decisions.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Rational bisection brackets the interior root after the substitution $z=u^3$. Exact arithmetic checks the determinant factorization at two rational samples and the positive two-mode variance. The tiny nonzero determinant at the midpoint is a numerical proximity test. The analytic factorization gives the exact rank change.

## What would justify a separate paper?

Prove a quantitative perturbation law or a sharp finite-accuracy threshold for detecting the lost mode. If all that survives is a character decomposition at zero magnetic coupling, use it as a benchmark for the spectral projects.

## Related papers and prior work

Compare [transfer-matrix Lanczos spectroscopy](https://arxiv.org/abs/2406.20009). [GTT-SPC-004](../../SPC-spectral-theory/SPC-004-su3-cube/) studies the single cube, [GTT-SPC-005](../../SPC-spectral-theory/SPC-005-certified-transfer-spectra/) encloses spectral values and [GTT-LGT-004](../LGT-004-wilson-contraction/) bounds a whole sector. [GTT-OPR-001](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) supplies a different notion of minimality for arbitrary intervention histories.

## Cross-project validation

Compare the loss of a mode from the specified plaquette response with the full-sector contraction question in [GTT-LGT-004](../LGT-004-wilson-contraction/), using the same transfer normalization and observable where possible. A missing mode in a scalar response does not establish a full-sector gap.

## Source passages

A. Pélissier, `YangMill.txt` in the nested Yang–Mills archive, V89, lines 92389–92576 (`thm:V89-adjoint-Gamma`). See also `Yang-Mill/Yang-Mill.tex`, pure-electric moments near line 1634 and magnetic recoupling near lines 2375–2815. The exceptional root is a consequence of the V89 weights derived in the archive review.

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
