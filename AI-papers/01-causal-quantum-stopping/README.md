# Optimal Strong Stationary Times for Quantum Channels under Causal Monitoring

[All papers](../README.md) · Proposal **01** · **GTT-001** · [Programme entry](../../draft_notes/Publication_Programme.tex#L236-L241) · [Programme PDF, p. 5](../../draft_notes/Publication_Programme.pdf#page=5)

[Publication guide](../../PUBLICATION_GUIDE.md) · [Folder layout](../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../templates/)

| Target journal | Research priority | Estimated effort |
| --- | --- | --- |
| *Quantum* | 01 of 33 · First proof tests | 4–8 person-weeks |

## Scope

Optimize a public stopping time for a fixed channel. The monitor has coherent access to each full emission and can remember earlier emissions, but it cannot act back on the system.

## Proposed abstract

A $d$-dimensional channel $K$ with faithful stationary state $\omega$ emits an environment at each step. A monitor sees these environments in sequence and cannot feed back into the system. At a publicly announced stopping time the system must be exactly in state $\omega$, decoupled from any reference. With unnormalized Choi matrices, the best success probability by step $n$ is bounded by $\max\{p:J(K^n)\succeq p(I\otimes\omega)\}$. We study a construction that retains a purification of the failure branch to attain these bounds with the same monitor at all deadlines. We examine the resulting minimum mean stopping time and the memory cost of the construction.

## Research plan

V158 gives a simultaneous construction and a coherent memory upper bound. Its two-deadline obstruction imposes a stronger condition on refined outcomes. The distinction matters when an observer can erase a private record.

- [ ] Derive the deadline bound from the unnormalized Choi order and construct a single nested sequence of success instruments. Check the output on an input entangled with a reference.
- [ ] Reproduce the $d^2-1$ bound on the failure memory, count the classical clock separately and identify when the mean waiting time is finite.
- [ ] Test the lower bound with arbitrary private discards. State precisely which outcomes must be public for each resource claim.

## Related papers

[Preprint P](../../Human-verified-papers/P-predictive-spectral-geometry/) supplies a sequential realization principle. Here we optimize the monitor for a given dilation. [Paper 25](../25-heralded-source-tests/) concerns certification of a successful branch, and [paper 31](../31-sequential-quantum-memory/) asks how much memory a process requires.

## Source passages

### [The Grand Tensor · V158](../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 12.456 · Simultaneously optimal reset times](../../draft_notes/Grand_Tensor_Monograph_V158.tex#L116254-L116267) (p. 1429) · `gt156m:reset`
- [Proposition 12.457 · Two deadlines can force full transmission](../../draft_notes/Grand_Tensor_Monograph_V158.tex#L116333-L116348) (p. 1430) · `gt156m:visible`
