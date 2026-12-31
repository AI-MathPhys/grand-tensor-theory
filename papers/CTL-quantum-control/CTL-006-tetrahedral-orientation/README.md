# Timing Noise and the Observability of Quantum Tetrahedral Orientation

[All papers](../../README.md) · [Quantum Control, Symmetry and Reference Frames](../README.md) · **GTT-CTL-006** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review A* |

**First objective.** Determine which clock errors erase the handedness of a quantum tetrahedron and how many independent preparations are needed when the signal survives.

## Scope

In the spin-network description of loop quantum gravity (LQG), four ordered faces with equal spin $j=n/2$ define an invariant space of dimension $n+1$. A signed triple product distinguishes orientations relative to this ordering. The usual nonnegative volume discards that sign. We assume an accessible spin system, a specified ordering and a calibrated direction of time.

## Proposed abstract

Two quantum tetrahedra can have opposite handedness while producing the same statistics for every sequence of real pair-spin measurements. We ask how accurately a single timed pulse can resolve the ambiguity. The answer depends on the clock's characteristic function at the transition frequencies selected by angular momentum recoupling. We will characterize exact recovery, quantify the cost of undoing Gaussian timing noise and seek matching statistical bounds at fixed accuracy as the spin grows. Comparing an unrecorded delay with a retained timestamp will identify the experimental resource that carries the orientation information.

## Observable and experiment

Set $A=(J_1+J_2)^2$, $B=(J_2+J_3)^2$ and $Q=J_1\cdot(J_2\times J_3)=i[A,B]/4$. In a real recoupling basis $A$ has eigenvalues $k(k+1)$ for $0\le k\le n$, and $B$ connects only equal or neighbouring levels. Conjugating the state reverses the expectation of $Q$ while preserving the probabilities of all real measurement effects.

On each fresh copy apply $e^{-i(t+\xi)A}$ before any measurement. The setting $t$ is chosen, and the independent error $\xi$ has a known distribution. Measure $B/[n(n+1)]$. The ideal and noisy means satisfy

$$
f(t)=\frac{\operatorname{tr}(\rho e^{itA} B e^{-itA})}{n(n+1)},\qquad
g(t)=\mathbb E f(t+\xi),\qquad
q=\frac{f'(0)}{2n}=\frac{2\operatorname{tr}(\rho Q)}{n^2(n+1)}.
$$

The relevant positive frequencies are $2k$ for $1\le k\le n$. A zero of $\mathbb E e^{2ik\xi}$ removes the coherence between two adjacent levels. The states $(|k-1\rangle\pm i|k\rangle)/\sqrt 2$ then have opposite signed signals and identical averaged outputs. When all multipliers are nonzero, Fourier inversion recovers $q$.

## Research plan

- [ ] Specify the real instruments, available ancillas and classical feedback. Prove the conjugation obstruction for entire outcome records and exhibit a direct complex measurement that evades it.
- [ ] Establish the exact linear reconstruction cost for wrapped Gaussian noise and characterize its dependence on the spin and timing convention.
- [ ] Prove or refute the fixed-accuracy exponent in the [research record](research-archive/README.md). Treat adaptive settings and statistical bias explicitly.
- [ ] Compare fixed pulse strength with fixed generator norm. Track elapsed time as well as the number of copies.
- [ ] Test retained timing marks, imperfect calibration and correlated jitter separately. Identify which guarantees survive each change.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The calculation reconstructs the target operator from Wigner recoupling matrices for twelve spin values and three noise levels. It also tests the packet construction used in the proposed lower bound.

## What would justify a separate paper?

A matching statistical lower and upper bound for an experimentally defined geometric observable, with a resource comparison under timing side information, would go beyond the known real-measurement obstruction and ordinary shift formulas.

## Related papers and prior work

Compare [semiclassical tetrahedra](https://arxiv.org/abs/gr-qc/0606074), [the tridiagonal volume calculation](https://arxiv.org/abs/1307.5979), [quantum simulation of spin geometry](https://arxiv.org/abs/1712.08711), [real operations](https://arxiv.org/abs/2007.14847), [optimal shift rules](https://arxiv.org/abs/2112.14669) and [sampling limits in error mitigation](https://arxiv.org/abs/2109.04457).

## Cross-project validation

[GTT-CTL-005](../../CTL-quantum-control/CTL-005-direction-discrimination/) uses spatial coherence to distinguish conjugate states. Here the reference is a timed pulse. Match the allowed real measurements across the two experiments and record which complex reference breaks the symmetry. Use [GTT-CTL-002](../../CTL-quantum-control/CTL-002-quantum-start-cost/) to distinguish errors in starting the operation from accumulated phase noise. The four-level process in [GTT-GEO-013](../../GEO-emergent-geometry/GEO-013-tetrahedral-flavour/) has a different physical interpretation from a four-valent intertwiner.

## Source passages

A. Pélissier, *Renewal Grand Tensor Monograph*, [projective-period criterion for an unresolved dwell](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L118028-L118066), [noncommuting recouplings](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L201960-L201976) and [finite spin-network decomposition](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L207289-L207334). The choice of four equal SU(2) spins and the control protocol are additional assumptions.
