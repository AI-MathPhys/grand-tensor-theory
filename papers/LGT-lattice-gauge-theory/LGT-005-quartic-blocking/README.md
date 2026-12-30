# Exact Quartic Response under Compact SU(2) Lattice Blocking

[All papers](../../README.md) · [Lattice Gauge Theory and Renormalization](../README.md) · **GTT-LGT-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Annales Henri Poincaré* | Priority 2 of 5 · [Archive studies](../../README.md#archive-studies) | 14–28 person-weeks |

**First objective.** Derive the cell resolvent for periodic sources and measure the depth dependence of the first quantum correction.

## Scope

Determine the quartic cost of a small constant noncommuting coarse field under one specified compact block transformation. Separate the exact classical constrained minimum from the large-coupling expansion of the integrated law. Keep the geometry of the block fixed while varying the depth.

## Proposed abstract

A local perturbation can break lattice symmetries even when the underlying action is isotropic. We will compute the relaxed quartic form for periodically repeated loop weights and compare the resulting stiffnesses with the first correction from integrating over the unresolved links. The objective is an exact depth-independent formula for the classical response and a quantitative test of how far the integrated response inherits that property.

## Model and finite checks

Take a four-dimensional torus of side $L=2^n$ with Wilson cost $1-\mathrm{Tr}(U_p)/2$ per plaquette. Fix the ascending-coordinate rooted tree in each binary cell and the cutoff logarithmic mean of the 16 dressed two-link paths. Count the repeated pivot path twice. The choice of reference path can break symmetry. Insert real weights $z_i$ on the 17 internal non-tree loop costs, with action equal to the untilted action minus the weighted sum.

The filling matrix $R$ has 17 rows and 24 internal plaquette columns. Collapse columns of equal orientation to obtain $T$. On the side-two torus extend $R$ by zero to the crossing plaquettes and write $C_*=R\mathsf P_2 R^T$ for the compression of the projection onto exact curls. The proposed stiffness on the six commutator components is

$$
K(z)=\tfrac12 I_6-\tfrac1{32}T^TD_z(I-C_*D_z)^{-1}T,\qquad D_z=\mathrm{diag}(z),\quad \lVert z\rVert_\infty<1/6.
$$

At $z=t\mathbf1$ the derivative at zero is $-T^TT/32$. The 21 symmetric commutator pairings have one relation. With reflections only six diagonal coefficients remain. Permuting three spatial axes leaves electric and magnetic coefficients. Full hypercubic invariance leaves one. Check flat-field vanishing before applying this classification.

## Research plan

- [ ] Reproduce the tree gauge fixing, global inversion of each pivot and finite change of variables. Keep the pivot determinant, local Haar density and boundary conventions in the integral. Check the zero-action fibre over trivial final holonomies.
- [ ] Derive the second-order source constraint and minimize over exact curls. Establish strict coercivity from $6I-RR^T\succ0$ and justify reduction by translations through two sites. Recover the normalization $N_c/(2L^4)=1/32$, with $N_c=(L/2)^4$.
- [ ] Compare a direct constrained quadratic solve on sides two and four with the cell resolvent, including a sign-changing periodic vector. Differentiate once at a specified cell and repeatedly in periodic directions. Prove the $1/N_c$ factor in this setting and test two localized insertions separately.
- [ ] Compute the null relation from the minors of the vector Gram matrix. Audit the ordered block at cubic order, compare a symmetric local mean and averaging over frames, and test which action, density or free energy is being averaged. Verify any reflection positivity claim for the chosen map.
- [ ] At each fixed depth differentiate the Laplace expansion through order four including the moving minimizer. Bound the remainder on a specified real source ball. Tabulate dependence on the smallest Hessian eigenvalue and on depth.
- [ ] Attempt a depth-uniform anisotropy bound or exhibit a growing correction. Record the step where a simultaneous weak-coupling and large-volume limit needs a new estimate. No continuum gap follows from the cell identity.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

The script reconstructs the filling, proves the squared-norm bound below six by exact leading minors, computes the multiplicities of the eigenvalues of the source Gram matrix, and checks the rank of the formal pairings. It does not verify the compact integration or propagation through depth.

## What would justify a separate paper?

Give an independent derivation of the all-depth periodic formula together with a controlled comparison to the integrated response or an explicit obstruction to uniformity. The symmetry count by itself would serve as a lemma.

## Related papers and prior work

Compare the construction and the class of configurations with [classically perfect gauge actions](https://arxiv.org/abs/hep-lat/9506030). [GTT-LGT-003](../LGT-003-gauge-block-averages/) concerns uniform response bounds across nested averages. [GTT-GEO-014](../../GEO-emergent-geometry/GEO-014-ward-truncation/) studies gauge variations lost during truncation. [GTT-LGT-004](../LGT-004-wilson-contraction/) concerns contraction in another regime.

## Source passages

A. Pélissier, `cmp_YM_rg.tex`, lines 175–297 (block and filling), 428–621 (`thm:resolvent`, `thm:periodic`, `prop:local-bulk` and `thm:attachment`) and 684–879 (quartic rigidity and frame dependence). Review the hypotheses near line 969 separately before using any limiting statement.

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
