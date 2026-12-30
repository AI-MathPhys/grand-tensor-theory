# Coherent Phase Selection under Dephasing and Cyclic Symmetry

[All papers](../../README.md) · [Microscopic Interactions and Emergent Quantum Dynamics](../README.md) · **GTT-MIC-007** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review A* | **In reserve** · [Renewal studies](../../README.md#renewal-studies) | 14–28+ person-weeks |

> **In reserve.** Find a physical rule for the winding sign or a matched pair that reverses it.

## Scope

Can symmetry and dephasing in an open quantum ring fix the sign of a phase-sensitive current statistic? Keep a measured preference for a flux distinct from physical evolution that actually selects that flux.

## Proposed abstract

We propose to compare the third cumulant of a counted bond with a matched incoherent control. Winding paths constrain the flux dependence, but their complex weights can cancel. We seek a sign criterion with an explicit perturbative remainder or a pair of cyclically symmetric generators whose leading harmonics disagree. Only after obtaining such a comparison will we ask whether an internal degree of freedom can stabilize the preferred phase.

## Model and correction

Start with one excitation on an $L$-cycle, $L\ge3$, hopping amplitude $\epsilon e^{i\Phi/L}$ in the forward direction and its conjugate in reverse. Use site dephasing jumps $\sqrt{\gamma}\lvert j\rangle\langle j\rvert$ and homogeneous incoherent nearest-neighbour jumps of rates $r_+,r_-$. Begin with $r_+=r_->0$. State all rates, any reservoirs, and the physical detector. Require a unique stationary state and an isolated simple counting eigenvalue at zero field.

For a coherent bond detector use opposite half-counting fields on the left and right Hamiltonians. Specify whether incoherent jumps are counted, and use the identical convention in the control. Define $c_3$ by three derivatives in $i\chi$ at zero of the eigenvalue continued from zero. Document the detector interpretation if the generating function corresponds to a quasiprobability. Set $F=c_3-c_3^{\rm control}$ and study the odd part

$$
F_{\rm odd}(\Phi)=[F(\Phi)-F(-\Phi)]/2
=\sum_{m\ge1}a_m\sin(m\Phi).
$$

Cyclic symmetry equates translates of a winding path. It does **not** prove that their summed coefficient is strictly positive. A dissipative gap alone also need not control a nonnormal resolvent. Replace both assumptions with explicit calculations. The condition $\sum_{m\ge2}m^2|a_m|<|a_1|$ controls the second derivative at $\pi/2$ only after proving stationarity there. Even harmonics can shift the extremum.

## Research plan

- [ ] Verify flux periodicity by diagonal gauge transformations. Compare reversal of the detector, reversal of physical flux and complex conjugation. Derive the symmetry needed to remove even harmonics or solve for the displaced extremum.
- [ ] Compute $L=3,4,5$ with symbolic differentiation of the tilted stationary equations. Extract the first allowed winding order. Include terms from differentiating the stationary projector and any normalization subtraction.
- [ ] Evaluate the leading coefficient on a compact set of rates using rational enclosures. Test for zeros and sign changes with fixed positive hopping magnitude and identical counted direction. Exclude a mere edge relabelling as an explanation for any reversal.
- [ ] Prove a uniform analytic remainder using explicit complementary resolvent bounds. Check the limits of large dephasing, weak hopping and closing incoherent gap separately. Match diagonal rates when comparing the dephased control.
- [ ] Test whether a fixed physical decision process could use the measured contrast. If proposing spontaneous selection, supply an autonomous flux variable, its backreaction, competing steady states and a stability calculation. Optimization over externally imposed flux describes only a response.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Checks a short-time triangle with site dephasing and zero incoherent hopping as a separate control. It measures a population difference. The stationary coefficient and any selection mechanism remain open.

## What would justify a separate paper?

Promote on a robust sign theorem with an explicit domain of rates, or a matched sign reversal that invalidates a proposed symmetry mechanism. Keep a short-time transport asymmetry separate from a stationary third cumulant. A numerical maximum in a fixed ring cannot establish a selected phase.

## Related papers and prior work

Compare [measurement-induced dephasing on a ring](https://arxiv.org/abs/cond-mat/0511191). [GTT-MIC-002](../MIC-002-interaction-sign/) asks how to detect an interaction sign. [GTT-SPC-007](../../SPC-spectral-theory/SPC-007-perron-response/) studies varying control parameters. [GTT-ORG-004](../../ORG-self-organization/ORG-004-turnover-selection/) compares selection under material turnover.

## Source passages

A. Pélissier, *Renewal Matter Geometry*, lines 1929–2036 and 2079–2281 (`def:coherent-skewness`, `thm:winding-expansion`, `thm:winding-dominance` and `thm:cyclic-leading-positivity`). Check the counting convention and the asserted positivity separately.

## Release history

Research proposal held in reserve with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
