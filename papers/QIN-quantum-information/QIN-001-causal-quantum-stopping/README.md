# Optimal reset times and the quadratic cost of quantum memory

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-001** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L236-L241) · [Programme PDF, p. 5](../../../draft_notes/Publication_Programme.pdf#page=5)

**Authorship** Grand Tensor AI · **Verification** Automated review only · **Publication** Manuscript v3

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [🟣 Manuscript v3](../../README.md#publication-status) | *Quantum* | 01 of 33 · Original programme | 4–8 person-weeks |

## Manuscript v3

[Research archive](research-archive/README.md) · [All 20 rounds](research-archive/inventory.md) · [Scope assessment](research-archive/scope.md)

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Review PDF](review/report.pdf) · [Review summary](review/report.md) · [alphaXiv materials](alphaxiv/README.md)

A detector observing successive emissions can optimize any single reset deadline with classical storage. Meeting two consecutive optima can require a coherent register of dimension quadratic in the system dimension. The manuscript credits the simultaneous construction to Theorem 12.456 of Pélissier’s monograph V158 and permits private outcomes to be pooled.

Version 3 quantifies the dimensions that can be saved, separates an exact endpoint with a shrinking increment and gives two system-only tests for the memory cost. Appendix A proves eventual linear compression under a spectral condition. The measurement scores require very high precision and trusted dynamics.

[Decisions for all 20 rounds](research-archive/v3/README.md) · [Assessments](review/assessments.md) · [Revision record](review/responses.md) · [Call statistics](review/run.md) · [Verification](verification/README.md) · [Provenance](provenance.json)

Astra and Claude each reviewed the entire history. Gemini contributed rounds 1–18. The four final Astra and Claude assessments passed. No human verification, Lean formalization or submission has been recorded.

The [reviewed v2 and its three-model report](https://github.com/AI-MathPhys/grand-tensor-theory/tree/e2fedd99d5bbc08054b08950b39e8c1b3c4ae660/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping) remain available together. The [checkpoint 20 archive](checkpoint-20/README.md) preserves the compact draft.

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
