# Persistent Contact and Leakage of Hard-Core Boson Pairs on Line Graphs

[All papers](../../README.md) · [Microscopic Interactions and Emergent Quantum Dynamics](../README.md) · **GTT-MIC-001** · [Formerly GTT-003](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L251-L256) · [Programme PDF, p. 6](../../../draft_notes/Publication_Programme.pdf#page=6)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Annales Henri Poincaré* | 03 of 33 · Original programme | 5–10 person-weeks |

## Scope

Relate the geometry of a regular host graph to the probability that two particles cease to be adjacent on its line graph. Treat persistence for all times and minimum short-time escape as separate questions.

## Proposed abstract

Can two hard-core bosons remain adjacent under unit hopping? We study contact states on line graphs of connected simple $q$-regular hosts of girth at least five, with $q\geq3$. The proposed formula expresses the least quadratic coefficient of escape probability through the lowest adjacency eigenvalue of the host. For finite hosts in this class, the persistent subspace is one-dimensional in the bipartite case and trivial otherwise. For the kagome lattice we compare a periodic contact state with square-summability on the infinite graph, then ask how the cost of preparation in a finite patch depends on a Dirichlet eigenvalue.

## Research plan

V158 classifies the persistent subspace at girth at least five and bounds escape from a finite kagome patch. The hypercube $Q_4$ and the complete bipartite graph $K_{4,4}$ both contain squares, yet the dimensions of their persistent spaces are one and ten.

- [ ] Compute the operator taking contact amplitudes to separated configurations. Test the proposed spectral formula against direct diagonalization and path-graph identities.
- [ ] Identify when a null vector of this operator remains in contact for all times. Use the two short-cycle hosts to test the role of girth.
- [ ] Derive a local Dirichlet bound with an explicit time interval uniform in patch size. Compare the periodic eigenstate with square-summable states on the infinite lattice.

## Related papers

[GTT-MIC-002](../MIC-002-interaction-sign/) uses related two-particle motion to detect a coupling sign. Here the observable is leakage from a support constraint. The persistence criterion should stand on its own.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 12.213 · Dependence of persistent contact on the parent graph](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L99464-L99479) (p. 1223) · `gt158:contact`
- [Proposition 12.214 · Persistent contact and yield of a local preparation](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L99550-L99563) (p. 1224) · `gt155d:contact`
- [Proposition 12.215 · Spatial cost of approximate contact](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L99585-L99600) (p. 1225) · `gt156d:patch`
