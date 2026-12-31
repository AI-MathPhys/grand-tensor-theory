# Modular Rigidity of Random Clocks in Two-Dimensional Conformal Theories

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-015** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Letters in Mathematical Physics* |

**First objective.** Determine when a random time change preserves both the composition of cylinder amplitudes and exchange of the two cycles of a rectangular torus.

## Scope

A worldsheet cylinder can be cut into two shorter cylinders and reassembled. Closing the cylinder produces a torus, where either cycle can serve as Euclidean time. We ask whether a fluctuating clock can respect both operations when the vacuum energy, excitation multiplicities and physical parameters are fixed. The starting point is a specified two-dimensional conformal theory with a positive trace. This is a consistency test motivated by string theory. Constructing the full worldsheet theory from interaction histories remains open.

## Proposed abstract

A random clock can preserve composition of Euclidean time evolution while spoiling a geometric symmetry of its trace. We investigate this tension for two-dimensional conformal theories with a unique vacuum and a discrete gapped spectrum. Comparing the short and long cycles of a torus constrains the least possible speed of a scalar clock. The first subleading term then tests whether any random delay survives. We extend the comparison to finite hidden systems whose internal transitions can mix clock speeds, and examine how exchanging sectors with different vacuum energies can evade the obstruction. The aim is a precise distinction between loss of timing information and a genuine change in the spectrum of the theory.

## Two consistency conditions

Let $t>0$ denote aspect ratio, $-\kappa<0$ the vacuum energy, and $E_a$ the excitation energies with multiplicities $d_a$, $E_0=0$ and $d_0=1$. Require convergent traces and

$$
S(t)=\sum_a d_a e^{-tE_a},\qquad Z(t)=e^{\kappa t}S(t)=Z(1/t).
$$

A finite random duration $T_t\ge0$ acts on the excitation energies only. If its averaged amplitudes compose continuously on the observed levels, then $\mathbb E e^{-E_aT_t}=e^{-tf(E_a)}$ with $f(x)=-\log\mathbb E e^{-xT_1}$. The proposed rigidity statement is that cycle exchange for the modified trace forces $T_t=t$ almost surely for each fixed $t$.

To retain the clock in the trace, replace $E_a$ by a finite Hermitian matrix $H(E_a)=E_a V+G(E_a)$, where $V>0$ and $G$ is bounded, positive semidefinite and nondecreasing in matrix order. Trace over the full hidden space. The proposed conclusion is $V=I$ and $G=0$ on the spectrum, allowing repeated identical copies of the original theory.

## Research plan

- [ ] Derive the scalar obstruction on the discrete energy levels. Separate continuity of the averaged amplitudes from assumptions about independent increments of the clock.
- [ ] Justify the short-cycle expansion for noncommuting $V$ and $G$. Control the remainder uniformly before summing over states.
- [ ] Derive finite-aspect-ratio inequalities with a known gap and explicit trace-tail bounds. Determine the sensitivity to uncertainty in the vacuum energy.
- [ ] Test a pair of sectors exchanged by the symmetry. Identify which step changes for a transforming coupling, momentum-dependent energies or signed trace weights.
- [ ] Examine whether a dynamical metric or a clock that couples to both cycles can realize a consistent nontrivial example.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

A compact boson supplies a trace that can be evaluated independently by a product expansion and by theta and eta functions. The script measures the exchange defect for a scalar jump clock and a two-state switching clock.

## What would justify a separate paper?

A nonperturbative result for hidden systems with a quantitative finite-temperature diagnostic and a precise boundary case would justify a paper. A check at a few aspect ratios alone would be insufficient.

## Related papers and prior work

Compare [modular invariance and uniqueness of deformed conformal theories](https://arxiv.org/abs/1808.02492), [deformed torus partition functions](https://arxiv.org/abs/1806.07426) and [Hamiltonian deformations](https://arxiv.org/abs/1912.06132). The fixed-parameter identity here is more restrictive than modular covariance with a transforming coupling. The argument does not cover the full matter and ghost system of a fundamental string.

## Cross-project validation

Compare the scalar and hidden-state experiments with the same excitation levels and vacuum factor. [GTT-REN-003](../../REN-renewal-dynamics/REN-003-reversible-lumpability/) and [GTT-REN-007](../../REN-renewal-dynamics/REN-007-switching-renewal/) ask when projection leaves observable memory. Here even a family satisfying exact cylinder composition faces the separate torus test. [GTT-SPC-011](../../SPC-spectral-theory/SPC-011-flux-tube-spectra/) studies a strip with static endpoints, where the observable is an energy difference.

## Source passages

A. Pélissier, *Renewal Grand Tensor Monograph*, [protected ticks and their physical-time lift](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L112123-L112154), [projected dynamical memory](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L131658-L131690) and [static Weyl law and transfer clock](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L181467-L181484). The conformal spectrum and torus trace are supplied for this experiment.
