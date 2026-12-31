# Optimal reset times and the quadratic cost of quantum memory

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-001**

**Authorship** Grand Tensor AI · **Verification** Automated review only

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🟢 [alphaXiv preprint](https://www.alphaxiv.org/abs/2612.quantum-memory-optimal-reset-times) · [v2 PDF](https://www.alphaxiv.org/abs/2612.quantum-memory-optimal-reset-timesv2.pdf) · 31 December 2026 | *Quantum* |

## Preprint

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Review PDF](review/report.pdf) · [Referee reports](review/report.md) · [Release record](alphaxiv/README.md) · [Archived source and research records](https://github.com/AI-MathPhys/grand-tensor-theory/tree/52f2106b5af7b08207bcc75ebdc8f07427f57364/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping)

The paper studies the memory needed to certify equilibrium as early as possible. In the channels we construct, a classical record suffices for any one deadline. A detector minimizing mean waiting time must sometimes retain a quantum register of quadratic dimension, yet a small increase in mean waiting time allows purely classical storage. The full tradeoff between speed and memory remains open. Section 2 gives the simultaneous construction supplied by Aurélien Pélissier.

Theorem 5.1 isolates the exact separation. Corollary 5.3 shows that the quadratic memory requirement persists for exact public detectors with success shortfalls up to 10⁻⁷ at collision two and 10⁻⁴ at collision three. Theorem 7.1 gives two tests using only the system and the public record under trusted dynamics. A population score of at least 1/512 − 10⁻⁵ suffices for either test.

The random clock separates the cost incurred across all runs from uninterrupted storage on the same run. Theorem 8.6 counts all qualifying starting cuts. At least 0.91/a of them force a large register with probability at least 10⁻⁷ each, where a is the collision probability per step. The resulting cumulative bounds apply for 0 < a ≤ 1/25 under the stated near-optimality condition. The persistence interval can be much shorter. Table 1 gives the simultaneous policy for all seven initial sectors.

## Automated review

The earlier automated recommendations were **Minor revision** from Claude Opus and **Accept** from GPT-6.3 Astra. The abstract, introduction and discussion were subsequently revised. The [writing record](review/run.md) distinguishes the new section and literature checks from the earlier referee reports. No human review, Lean verification, journal submission or decision is recorded.

[Section continuity](review/prose-review.json) · [Earlier responses](review/responses.md) · [Verification](verification/README.md) · [Provenance](provenance.json) · [Technical assessments](review/assessments.md) · [Research archive](research-archive/README.md)

## Scope

Optimize a public stopping time for a fixed channel. The monitor has coherent access to each full emission and can remember earlier emissions, but it cannot act back on the system.

## Checks covered in the manuscript

Section 2 contains both arguments supplied by Aurélien Pélissier. The simultaneous construction gives an upper bound, while the comparison assumes a stronger public record. Private outcomes matter for the converse.

- [x] Derive the deadline bound from the unnormalized Choi order and construct a single nested sequence of success instruments. Check the output on an input entangled with a reference.
- [x] Reproduce the $d^2-1$ bound on the failure memory, count the classical clock separately and identify when the mean waiting time is finite.
- [x] Test the lower bound with arbitrary private discards. State precisely which outcomes must be public for each resource claim.

## Related papers

[GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) supplies a sequential realization principle. Here we optimize the monitor for a given dilation. [GTT-QIN-003](../QIN-003-heralded-source-tests/) concerns certification of a successful branch, and [GTT-QIN-005](../QIN-005-sequential-quantum-memory/) asks how much memory a process requires.

## Literature

[Public editions](verification/references.json) · [Searches and comparisons](verification/searches.json) · [Coverage assessment](verification/literature-audit.json) · [Introduction and discussion](review/literature-framing.json)
