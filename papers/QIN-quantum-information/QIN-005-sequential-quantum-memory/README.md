# Separating Static Factorization Rank from Sequential Quantum Memory

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-005** · [Programme entry](../../../draft_notes/Publication_Programme.tex#L373-L378) · [Programme PDF, p. 14](../../../draft_notes/Publication_Programme.pdf#page=14)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [🔵 In progress](../../README.md#publication-status) | *Quantum Information Processing* | 19 of 33 · Original programme | 10–20+ person-weeks |

A candidate separation for a controlled process awaits independent checking. The remaining questions include robustness and extension to a stationary process.

## Scope

Compare static positive-semidefinite rank and the memory dimension required to implement all compatible continuations of the same process. Keep the observed data fixed when optimizing over realizations.

## Proposed abstract

The positive-semidefinite rank of a probability table measures how economically one can encode preparations and measure them once. Sequential data impose additional constraints because the same completely positive operations must implement all compatible continuations. We seek an explicit finite process with a small static factorization but a strictly larger minimum dimension for sequential quantum memory. A convincing separation must exclude every factorization in the smaller dimension and exhibit a larger realization. A robust example would also bound the error incurred by an observer using too little memory.

## Research plan

The transpose example in V158 rules out a completely positive successor for a particular qubit factorization. A lower bound on the process must also exclude every alternative small factorization of the observed data.

- [ ] Provide a finite process, a complete list of observables and an explicit static factorization in the smaller dimension.
- [ ] Find a constraint on observable probabilities shared by every smaller sequential model. Prove violation and construct a larger instrument realizing all histories.
- [ ] Bound the distance to the set of smaller models if possible. If the result concerns only a specified realization, compare its contribution with [GTT-QIN-003](../QIN-003-heralded-source-tests/).

## Related papers

[GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) covers a perfectly distinguishing panel and [GTT-GEO-009](../../GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) includes coherent tests. The proposed lower bound ranges over all compatible realizations. [GTT-QIN-001](../QIN-001-causal-quantum-stopping/) instead fixes a channel and its observable environments.

## Validation focus

For the controlled separation, account for all persistent side information as part of sequential memory, including classical data and any external reference retained between operations. Otherwise a separation for a particular implementation does not certify the minimum over compatible sequential realizations.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 6.46 · Exact static matrix-memory dimension](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L15683-L15701) (p. 221) · `thm:op088-static-psd`
- [Theorem 6.47 · Finite completely positive compatibility of a fixed matrix factorization](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L15734-L15754) (p. 222) · `thm:op088-dynamic-choi`
- [Countertheorem 6.49 · Static positivity does not enforce complete positivity](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L15816-L15821) (p. 223) · `cth:op088-positive-successors`
