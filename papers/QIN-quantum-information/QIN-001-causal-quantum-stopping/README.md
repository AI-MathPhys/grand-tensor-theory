# Optimal reset times and the quadratic cost of quantum memory

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-001** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L236-L241) · [Programme PDF, p. 5](../../../draft_notes/Publication_Programme.pdf#page=5)

**Authorship** Grand Tensor AI · **Verification** Automated review only · **Publication** Manuscript v5

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [🟣 Manuscript v5](../../README.md#publication-status) | *Quantum* | 01 of 33 · Original programme | 4–8 person-weeks |

## Manuscript v5

[Research archive](research-archive/README.md) · [All 20 rounds](research-archive/inventory.md) · [Scope assessment](research-archive/v4/README.md)

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Review PDF](review/report.pdf) · [Referee reports](review/report.md) · [alphaXiv materials](alphaxiv/README.md)

A detector observing successive emissions can optimize any single reset deadline with classical storage. Meeting two consecutive optima can require a coherent register of dimension quadratic in the system dimension. The manuscript credits the simultaneous construction to Theorem 12.456 of Pélissier’s monograph V158 and permits private outcomes to be pooled.

The random clock separates the cost incurred across all runs from uninterrupted storage on the same run. In v5, Theorem 8.6 counts all qualifying starting cuts. At least 0.91/a of them force a large register with probability at least 10⁻⁷ each, where a is the collision probability per step. The resulting cumulative bounds apply for 0 < a ≤ 1/25 under the stated near-optimality condition. The persistence interval can be much shorter. Table 1 gives the simultaneous policy for all seven initial sectors.

**Target journal** *Quantum*

Referee 1 — minor revision · Referee 2 — accept

Claude Opus and ChatGPT independently assessed the [reviewed v5 manuscript](https://github.com/AI-MathPhys/grand-tensor-theory/blob/a6ef0812c00abf1763a0ff0927d0d168faee5aee/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf). The current PDF is v5, editorial revision 1. It revises the prose and two headings while preserving all statements and proofs. The reports predate these edits. The journal has made no decision. No human or Lean verification or submission is recorded.

[Referee reports](review/report.pdf) · [Responses to v4](review/responses.md) · [Verification](verification/README.md) · [Provenance](provenance.json) · [Earlier technical checks](review/assessments.md) · [Archived questions](research-archive/v4/separation.md)

The [v4 manuscript, reports and archive](https://github.com/AI-MathPhys/grand-tensor-theory/tree/5411a21b0dfc39e4f4fbdf3c4086c32cd62f0edf/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping) preserve the preceding version.

The [reviewed v3 manuscript and report](https://github.com/AI-MathPhys/grand-tensor-theory/tree/65dd27a5d8f74195ac358519f53c64a9fa6a56e3/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping) preserve the preceding selection. The [checkpoint 20 archive](checkpoint-20/README.md) preserves the compact draft.

## Scope

Optimize a public stopping time for a fixed channel. The monitor has coherent access to each full emission and can remember earlier emissions, but it cannot act back on the system.

## Original proposal

Optimal Strong Stationary Times for Quantum Channels under Causal Monitoring

### Proposed abstract

A $d$-dimensional channel $K$ with faithful stationary state $\omega$ emits an environment at each step. A monitor sees these environments in sequence and cannot feed back into the system. At a publicly announced stopping time the system must be exactly in state $\omega$, decoupled from any reference. With unnormalized Choi matrices, the best success probability by step $n$ is bounded by $\max\{p:J(K^n)\succeq p(I\otimes\omega)\}$. We study a construction that retains a purification of the failure branch to attain these bounds with the same monitor at all deadlines. We examine the resulting minimum mean stopping time and the memory cost of the construction.

## Proposal checks covered in the manuscript

V158 gives a simultaneous construction and a coherent memory upper bound. Its two-deadline obstruction imposes a stronger condition on refined outcomes. The distinction matters when an observer can erase a private record.

- [x] Derive the deadline bound from the unnormalized Choi order and construct a single nested sequence of success instruments. Check the output on an input entangled with a reference.
- [x] Reproduce the $d^2-1$ bound on the failure memory, count the classical clock separately and identify when the mean waiting time is finite.
- [x] Test the lower bound with arbitrary private discards. State precisely which outcomes must be public for each resource claim.

## Related papers

[GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) supplies a sequential realization principle. Here we optimize the monitor for a given dilation. [GTT-QIN-003](../QIN-003-heralded-source-tests/) concerns certification of a successful branch, and [GTT-QIN-005](../QIN-005-sequential-quantum-memory/) asks how much memory a process requires.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 12.456 · Simultaneously optimal reset times](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L116254-L116267) (p. 1429) · `gt156m:reset`
- [Proposition 12.457 · Two deadlines can force full transmission](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L116333-L116348) (p. 1430) · `gt156m:visible`
