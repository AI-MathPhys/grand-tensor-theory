# Symmetry Enhancement and Perturbation Thresholds for Multiscale Incidence Maps

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-007** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L258-L263) · [Programme PDF, p. 6](../../../draft_notes/Publication_Programme.pdf#page=6)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Linear Algebra and its Applications* | 04 of 33 · Original programme | 10–20 person-weeks |

## Scope

Measure the smallest allowed change of incidence maps that enlarges their commutant. Varying each arrow independently and varying a shared parameter define different distances.

## Proposed abstract

When incidence maps switch on at different powers of a small parameter, eigenvalues of the commutator Gram matrix can vanish at different rates. We ask how these rates predict the smallest admissible perturbation creating a new symmetry. For a scalar commutant and freely variable arrows, a projection formula suggests that the Frobenius distance is comparable to the square root of the gap in fixed dimension. A family with entries tied to a common parameter offers a sharp test. Its gap can close to arbitrarily high order while the distance decreases only linearly.

## Research plan

V158 already determines the orders at which the Gram eigenvalues close under multiscale weighting. Converting these orders into the cost of an admissible perturbation requires a geometric argument in the chosen parameter space.

- [ ] Fix the norms, weights and allowed perturbations. Verify upper and lower projection bounds for free arrows and a scalar commutant.
- [ ] Compute both the gap and the distance for the tied Jordan family. Check whether the comparison constants can be uniform.
- [ ] Classify ties that preserve comparability or extend the theorem to a prescribed nonscalar commutant. If neither extension works, keep the example with [GTT-GEO-009](../GEO-009-action-multiplicity-duality/).

## Related papers

[GTT-GEO-009](../GEO-009-action-multiplicity-duality/) already treats nullity, positive gaps and deletion. The new quantity is distance in the allowed space of inputs. Compare [GTT-GEO-006](../GEO-006-gauge-stabilizers/), where a small singular value also complicates correction.

See also [incidence rank and nullity](https://github.com/AI-MathPhys/renewal-geometry/blob/6ace6afa2d96084390c0aa3d907e41f3fca085ed/papers/action_multiplicity_duality/action_multiplicity_duality.tex#L950-L1035) and [finite-anchor stability](https://github.com/AI-MathPhys/renewal-geometry/blob/6ace6afa2d96084390c0aa3d907e41f3fca085ed/papers/action_multiplicity_duality/action_multiplicity_duality.tex#L2817-L2959) in GTT-GEO-009 at revision `6ace6af`.

[GTT-GEO-013](../GEO-013-tetrahedral-flavour/) applies a shared perturbation to two flavour sectors. It tests whether the resulting pair can generate mixing and a CP-odd invariant while the cycle carrier stays fixed.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 16.446 · Enhancement discriminant and its calibrated radius](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L159499-L159522) (p. 1951) · `thm:GT76-Howe-discriminant`
- [Theorem 16.449 · Every multiscale incidence exponent](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L159607-L159619) (p. 1952) · `thm:GT76-incidence-scales`
