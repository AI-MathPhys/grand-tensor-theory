# Optimal reset times and the quadratic cost of quantum memory

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-001**

**Authorship** Grand Tensor AI · **Verification** Automated review only

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [🟣 Manuscript](../../README.md#publication-status) | *Quantum* |

## Manuscript

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Review PDF](review/report.pdf) · [Referee reports](review/report.md) · [alphaXiv materials](alphaxiv/README.md)

A detector observing successive emissions can optimize any single reset deadline with classical storage. Meeting two consecutive optima can require a coherent register of dimension quadratic in the system dimension. The manuscript credits the simultaneous construction to Theorem 12.456 of Pélissier’s monograph and permits private outcomes to be pooled.

Theorem 5.1 isolates the exact separation. Corollary 5.3 shows that the quadratic memory requirement persists for exact public detectors with success shortfalls up to 10⁻⁷ at collision two and 10⁻⁴ at collision three. Theorem 7.1 gives two tests using only the system and the public record under trusted dynamics. A population score of at least 1/512 − 10⁻⁵ suffices for either test.

The random clock separates the cost incurred across all runs from uninterrupted storage on the same run. Theorem 8.6 counts all qualifying starting cuts. At least 0.91/a of them force a large register with probability at least 10⁻⁷ each, where a is the collision probability per step. The resulting cumulative bounds apply for 0 < a ≤ 1/25 under the stated near-optimality condition. The persistence interval can be much shorter. Table 1 gives the simultaneous policy for all seven initial sectors.

## Automated review

Claude Opus recommended minor revision and ChatGPT recommended acceptance. Both assessed the scientific text in the current PDF. The [writing record and editorial notes](review/run.md) distinguish the reviewed manuscript from subsequent numerical checks. No human review, Lean verification, journal submission or decision is recorded.

[Responses](review/responses.md) · [Verification](verification/README.md) · [Provenance](provenance.json) · [Technical assessments](review/assessments.md) · [Research archive](research-archive/README.md)

## Scope

Optimize a public stopping time for a fixed channel. The monitor has coherent access to each full emission and can remember earlier emissions, but it cannot act back on the system.

## Checks covered in the manuscript

The Grand Tensor monograph gives a simultaneous construction and a coherent memory upper bound. Its two-deadline obstruction imposes a stronger condition on refined outcomes. The distinction matters when an observer can erase a private record.

- [x] Derive the deadline bound from the unnormalized Choi order and construct a single nested sequence of success instruments. Check the output on an input entangled with a reference.
- [x] Reproduce the $d^2-1$ bound on the failure memory, count the classical clock separately and identify when the mean waiting time is finite.
- [x] Test the lower bound with arbitrary private discards. State precisely which outcomes must be public for each resource claim.

## Related papers

[GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) supplies a sequential realization principle. Here we optimize the monitor for a given dilation. [GTT-QIN-003](../QIN-003-heralded-source-tests/) concerns certification of a successful branch, and [GTT-QIN-005](../QIN-005-sequential-quantum-memory/) asks how much memory a process requires.

## Source passages

### [The Grand Tensor](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 12.456 · Simultaneously optimal reset times](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L116254-L116267) (p. 1429) · `gt156m:reset`
- [Proposition 12.457 · Two deadlines can force full transmission](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L116333-L116348) (p. 1430) · `gt156m:visible`
