# Degenerate Currents and Quantitative Response Completeness in Nonreversible Markov Chains

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-012** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Bernoulli* | Priority 7 of 7 · [Renewal studies](../../README.md#renewal-studies) | 10–20 person-weeks |

**First objective.** Certify a positive current variance even when one-step contraction fails.

## Scope

When does a centered state observable on a finite irreducible aperiodic Markov chain accumulate detectable fluctuations? Give an effective lower bound on the long-run variance of an entire family of currents. Include chains whose mean-zero transition operator has norm one.

## Proposed abstract

Fast mixing at long times can coexist with an exactly vanishing asymptotic variance. We will relate this degeneracy to the support of the individual transition rows and to the geometry of a chosen current family. We seek a criterion for a uniform response on this family even when the chain retains some information deterministically for one step. Experiments will probe sparse transitions, near degeneracies and uncertainty in the observed support.

## Corrected algebra

Use row-stochastic $P$ acting on functions and the stationary $L^2(\pi)$ adjoint. All inverses in the following identity are on the centered space. The Green–Kubo operator satisfies

$$
M=(I-P)^{-1}+(I-P^*)^{-1}-I
=(I-P^*)^{-1}(I-P^*P)(I-P)^{-1}.
$$

Set $h=(I-P)^{-1}f$. The quadratic form is $\|h\|^2-\|Ph\|^2=\sum_i\pi_i\mathrm{Var}_{P_{i\cdot}}(h)$. If the centered norm is at most $q<1$, then $\|f\|\le(1+q)\|h\|$ yields $M\succeq(1-q)I/(1+q)$. This removes the earlier $q<1/3$ restriction. A symmetric binary chain with second eigenvalue $-q$ attains the constant.

**Repair of the four-state example.** In the draft matrix, equality on each row support forces $h_3=h_4$, $h_1=h_2$ and $h_1=h_4$. Only a constant survives. Instead take states $(a,b)\in\{0,1\}^2$ and move to $(b,c)$ with $c$ an independent fair bit. The square is uniform. With $h(a,b)=a$, the nonzero $f(a,b)=a-b$ telescopes exactly. These two matrices are checked side by side below.

## Research plan

- [ ] Join two successor states when they occur in one row support. Prove that the null currents are exactly $(I-P)h$ for potentials constant on the connected components of this graph. Give the dimension after quotienting constants and intersect with the span of a specified current frame.
- [ ] Write the conditional variance as a weighted graph energy with unordered-pair weights $\sum_i\pi_iP_{ij}P_{ik}$. Bound the smallest positive response by the component gaps and the angle between the transformed frame and the kernel. Construct a family where each factor becomes small separately.
- [ ] Treat the moving frame $f_v=\sum v_i f_i$ under a parameter-dependent chain. Include the centering map and conditioning of the frame itself. Compare with the cruder one-step bound and with a multistep mixing estimate on the binary shift.
- [ ] Add a rare transition of probability $\epsilon$ between support components. Compute the order and leading coefficient of the lifted eigenvalue. Check whether an alternative perturbation moves the frame while leaving the support unchanged.
- [ ] For data from one trajectory, quantify which lower bounds survive simultaneous transition intervals. A missing count cannot certify a structural zero. Separate uncertainty about $\pi$, row support and numerical inversion.
- [ ] Treat edge currents by an explicit lifted chain and identify the gradient directions. Compare finite-horizon variance with the asymptotic certificate before drawing conclusions about finite experimental data.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Checks the two uniform-stationary four-state examples exactly. The general nonuniform argument uses the weighted adjoint.

## What would justify a separate paper?

Require a sharp estimate in the norm-one regime with an extremizing family or a statistically usable certificate for sparse chains. The factorization, corrected example and standard coboundary test are preliminary controls.

## Related papers and prior work

Compare [variational formulas for asymptotic variance](https://arxiv.org/abs/2012.13895) and [gauge invariance of current statistics](https://arxiv.org/abs/1407.2065). [GTT-REN-003](../REN-003-reversible-lumpability/) concerns lumpability. [GTT-SPC-007](../../SPC-spectral-theory/SPC-007-perron-response/) estimates an antisymmetric response, while [GTT-SPC-008](../../SPC-spectral-theory/SPC-008-critical-network-locality/) investigates growing networks.

## Source passages

A. Pélissier, *Renewal Loop Quantum Gravity*, lines 865–982 and 991–1068 (`prop:primitive-degenerate-response`, `thm:uniform-reversible-response` and `thm:nonreversible-response`). Compare *Renewal Currents, Perron Response, and the ℤ₄-Lifted K₄ Cycle Geometry*, lines 5225–5254, 5420–5437 and 6575–6589, on telescoping increments.

## Release history

Research proposal with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
