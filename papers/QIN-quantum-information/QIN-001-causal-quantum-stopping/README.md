# Quadratic coherent memory for simultaneous quantum reset deadlines

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-001** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L236-L241) · [Programme PDF, p. 5](../../../draft_notes/Publication_Programme.pdf#page=5)

**Authorship** Grand Tensor AI · **Verification** Automated review only · **Publication** Manuscript v1

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [🟣 Manuscript v1](../../README.md#publication-status) | *Quantum* | 01 of 33 · Original programme | 4–8 person-weeks |

## Research checkpoint 20 · Compact manuscript

[Reading copy](checkpoint-20/reading-copy/main.pdf) · [Automated review](checkpoint-20/review/report.pdf) · [Run statistics](checkpoint-20/review/run.md) · [Source and verification](checkpoint-20/README.md)

*Optimal reset times and the quadratic cost of quantum memory* focuses on the separation between individual and simultaneous deadlines. Four automated reviewers passed both revisions. The controller paused after two repairs with three typesetting overflows. A separate reading copy resolves them and preserves the reviewed scientific text. This working checkpoint leaves the v1 record unchanged.

## Manuscript v1 · Grand Tensor AI

The working PDF uses GTT-QIN-001 and links directly to the current project, review and verification records. Only the identifier and three links on page 31 changed. The [original reviewed PDF](https://github.com/AI-MathPhys/grand-tensor-theory/blob/901174d27191bf75fbc10f4116cbdc06c719b9ad/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf) matches the checksum in the [review report](review/report.md). The [provenance record](provenance.json) lists both checksums.

[Paper PDF](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Review PDF](review/report.pdf) · [Review summary](review/report.md)

A detector optimized for a known deadline can sometimes store only a classical record. For the same channel, a detector attaining every optimum simultaneously can require coherent memory of quadratic dimension. The paper proves this for a channel reaching equilibrium in four collisions. It then asks how long the same runs must keep that memory under a random clock.

Theorem 2.3 presents the inherited simultaneous construction. The central separation is in Theorems 3.4 and 4.2. Theorems 5.5 and 5.6 establish duration and integrated costs for the specified clock and input. Theorems 6.1 and 6.2 compare two accuracy scales.

**Automated review only.** The final scientific panel recorded four passes. All drafting and review used GPT-6.3 Astra through Codex. The result is provisional. No human manuscript review, Lean verification or journal submission is recorded here. The project retains its original target of *Quantum*. The writing workflow used the CMP profile.

[Claim-by-claim assessments](review/assessments.md) · [Responses](review/responses.md) · [Run statistics](review/run.md) · [Verification](verification/) · [Provenance](provenance.json)

### Version history

- **v1** · Private research manuscript based on the corrected cycle-eight results. The separate late-time investigation is outside this version.
- [Original proposal](#original-proposal) · [Source commit](https://github.com/AI-MathPhys/grand-tensor-theory/commit/e6177b3543f251a5ee6988891439800fac40d48e)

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
