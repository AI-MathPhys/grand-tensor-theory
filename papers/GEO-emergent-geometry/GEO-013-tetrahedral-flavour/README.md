# Tetrahedral Cycle Geometry and the Limits of Flavour Reconstruction

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-013** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Mathematical Physics* | Priority 3 of 7 · [Renewal studies](../../README.md#renewal-studies) | 14–28 person-weeks |

**First objective.** Identify which deformations can produce relative mixing and a CP-odd invariant.

## Scope

Starting with a specified tetrahedral cycle carrier, determine which local changes can split a spectrum, rotate two sector eigenbases relative to one another, or produce a physical CP-odd invariant. Treat the assignment of a cycle space to matter as an input requiring independent justification.

## Proposed abstract

The tetrahedron has three independent cycles. Its six edge weights supply six independent first derivatives of a real cycle metric. We will classify the pairs of positive Hermitian forms attainable from shared and sector-dependent deformations. The distinction matters because a complete response in one sector may leave two sectors aligned. We seek the smallest additional complex interaction that escapes alignment while preserving the three-dimensional carrier, together with a proof of what remains unidentifiable.

## Starting calculation and corrections

Orient edges as $12,13,14,23,24,34$. At uniform conductance the harmonic flows are $(a,b,-a-b,c,a-c,b+c)$. Let $V$ have the six coordinate rows of this map. Then

$$
G_0=V^TV,\qquad \dot G=V^T\mathrm{diag}(\dot c)V.
$$

The six rank-one terms span the symmetric forms. Work with $G_0^{-1}\dot G$ for operator comparisons, or whiten once in both sectors. Recompute harmonic representatives at finite deformation. The derivative alone gives no global range. A nontrivial rank-one coefficient twist removes the constant section and changes the first cohomology dimension from three to two by Euler characteristic. Compare it with an operator acting on the original fibre.

For the common left-handed space use $H_f=Y_fY_f^\dagger$ in the convention where rows label left states. Test simultaneous unitary conjugation through

$$
I_{\rm CP}=\operatorname{Im}\mathrm{tr}([H_u,H_d]^3).
$$

The triangle product of three entries survives diagonal rephasings, yet a general change of basis can alter it. Only relate it to $I_{\rm CP}$ after fixing a nondegenerate eigenbasis of the other sector and retaining the mass-difference factors. Its argument alone gives no CKM prediction. Check the antiunitary sign independently. If $e_+=(I-iJ)/2$ and $\Theta J\Theta^{-1}=-J$, conjugation of $i$ gives $\Theta e_+\Theta^{-1}=e_+$. An exchange of the two projectors would instead require $\Theta J\Theta^{-1}=J$.

## Port choices, mixing and an undetermined scale

At equal conductance let $B$ be the oriented incidence of the tetrahedron and $P=I-B^TB/4$ the cycle projector. Choose vertex 0 and the incident ordered edges $01,02$. Set $q_{0i}=Pe_{0i}$. The three incident projections span a plane. Its orthogonal line inside the cycle space has projector $P_h$. The first port picks a line in the plane. One finds $\lVert q_{01}\rVert^2=1/2$, $\langle q_{01},q_{02}\rangle=-1/4$ and residual squared norm $3/8$ after projection off the first line.

The trial matrix $aP_h+bq_{01}q_{01}^T+cq_{02}q_{02}^T$ has eigenvalues $a$ and $(b+c\pm\sqrt{b^2-bc+c^2})/4$ on the cycle space. Record the choice of vertex, port, ordering and coefficients as inputs. The real trial family tests a mass hierarchy. Its relative real rotations alone cannot account for CP violation.

A local attenuation magnitude $1/3$ gives a sequence $M_n=M_{\rm ref}3^{-n}$ only after specifying the reference and a stopping index. Kac recurrence for a stationary oriented edge measures a mean return time. Even a mean of twelve steps would leave the actual stopping rule undetermined.

## Research plan

- [ ] Prove the derivative rank, decompose the opposite-edge equalities into the three matching directions, and classify the stabilizers that force common diagonalization. Verify the action of reflections on oriented cycles.
- [ ] Freeze the microscopic parameter map before choosing either sector. Compare identical couplings, different functions of the same operator, and genuinely independent changes. Compute the rank of the joint response modulo simultaneous basis changes. Identify parameters that vary masses but cannot vary mixing.
- [ ] Construct real noncommuting examples with zero CP invariant. Add one imaginary skew term at a time from a specified list of oriented paths. Require Hermiticity, positivity and covariance under vertex relabelling. Determine which terms are removable by a common transformation.
- [ ] Prove minimality by excluding each lower-dimensional allowed family, or give a counterexample to the proposed minimum. Compare complex-conjugate pairs, repeated eigenvalues, and the case of a disconnected generation graph.
- [ ] Bound stability of inferred mixing using both spectral gaps. Repeat on a non-tetrahedral rank-three graph to separate conclusions that use incidence from those that use only dimension.

- [ ] Classify ordered port pairs up to simultaneous tetrahedral symmetry. Compare a shared flag, relative permutations and physically different vertex choices. Separate rotations inside a degenerate eigenspace from changes of observable flavour data.
- [ ] For each candidate pair of quark Yukawa maps specify the common left space, the private right spaces and every free coefficient. Reconstruct the Cabibbo–Kobayashi–Maskawa matrix modulo rephasing and permutation, then compare its moduli and signed Jarlskog invariant. Include a real noncommuting pair and its complex extension.
- [ ] Freeze the order of the first-return, intermediate and connected rotations before inspecting numerical data. Permute them as a sensitivity test. Propagate uncertainties in the scale, mass scheme and stopping rule. Reserve at least one observable for a prediction using no fitted inputs from that observable.
- [ ] Search for two admissible completions with identical local ports but different absolute masses or mixing. Compare any proposed global sign selection with [GTT-SPC-009](../../SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/) and state which flavour choices it actually constrains.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Checks the derivative, matching subspace and algebraic controls. The Hermitian matrices are reference examples, with no claim of microscopic realizability.

[Instructions and output](verification/README.md#archive-example) · [Python calculation](verification/archive_check.py)

The additional exact check computes the incident norm, overlap and second residual. A noncommuting real pair gives vanishing cubic trace. It supplies no CKM fit or absolute mass prediction.

## What would justify a separate paper?

Give a realizability or obstruction theorem for a constrained family of **pairs**, with an explicit invariant witness and a stability estimate. Fitting unconstrained Yukawa entries, or identifying a three-dimensional vector space, cannot explain numerical masses or phases.

## Related papers and prior work

[GTT-GEO-009](../GEO-009-action-multiplicity-duality/) addresses matter multiplicities. [GTT-GEO-007](../GEO-007-incidence-symmetry/) studies perturbations of commutants. Here the target is the joint flavour data after choosing a carrier. Use [Jarlskog's mass-matrix invariants](https://arxiv.org/abs/1102.2823) as the comparison for CP tests.

## Source passages

- A. Pélissier, *Renewal Currents, Perron Response, and the ℤ₄-Lifted K₄ Cycle Geometry*, lines 1918–1958, 2159–2210 and 2874–2903 (`thm:k4-response-completeness` and `prop:orientation-generation-exclusion`). Compare *Renewal Matter Geometry*, lines 3812–3844, and *The Renewal Grand Tensor*, V013, lines 8745–8799 and 21539–21580, for the imported carrier and moment assumptions.
- *Modular Renewal Dynamics and Chiral Conformal Geometry*, lines 3482–3527 and 4887–4907. Recheck the reversal convention before using any chirality inference. *Observable Consequences of Renewal Memory*, lines 1852–1875, and *Renewal Matter Phenomenology*, lines 702–830 (`prop:ckm-triangle-invariant`), motivate the flavour tests.

A. Pélissier, `SM_emergence.tex`, lines 3550–3630 (sequential generation flag) and `Yukawa_numericals.tex`, the opening CKM assembly, lines 16316–16430 and 16656–16704 (scale, recurrence and completion assumptions).

## Release history

Research proposal with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
