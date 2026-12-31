# Persistent Contact and Leakage of Hard-Core Boson Pairs on Line Graphs

[All papers](../../README.md) · [Microscopic Interactions and Emergent Quantum Dynamics](../README.md) · **GTT-MIC-001**

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Annales Henri Poincaré* |

## Scope

Relate the geometry of a regular host graph to the probability that two particles cease to be adjacent on its line graph. Treat persistence for all times and minimum short-time escape as separate questions.

## Proposed abstract

Can two hard-core bosons remain adjacent under unit hopping? We study contact states on line graphs of connected simple $q$-regular hosts of girth at least five, with $q\geq3$. The proposed formula expresses the least quadratic coefficient of escape probability through the lowest adjacency eigenvalue of the host. For finite hosts in this class, the persistent subspace is one-dimensional in the bipartite case and trivial otherwise. For the kagome lattice we compare a periodic contact state with square-summability on the infinite graph, then ask how the cost of preparation in a finite patch depends on a Dirichlet eigenvalue.

## Research plan

The Grand Tensor monograph classifies the persistent subspace at girth at least five and bounds escape from a finite kagome patch. The hypercube $Q_4$ and the complete bipartite graph $K_{4,4}$ both contain squares, yet the dimensions of their persistent spaces are one and ten.

- [ ] Compute the operator taking contact amplitudes to separated configurations. Test the proposed spectral formula against direct diagonalization and path-graph identities.
- [ ] Identify when a null vector of this operator remains in contact for all times. Use the two short-cycle hosts to test the role of girth.
- [ ] Derive a local Dirichlet bound with an explicit time interval uniform in patch size. Compare the periodic eigenstate with square-summable states on the infinite lattice.

## Related papers

[GTT-MIC-002](../MIC-002-interaction-sign/) uses related two-particle motion to detect a coupling sign. Here the observable is leakage from a support constraint. The persistence criterion should stand on its own.

## Source passages

### [The Renewal Grand Tensor](../../../draft_notes/Grand_Tensor_Monograph_V163.tex)

- [Theorem 12.216 · Dependence of persistent contact on the parent graph](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L101922-L101937) (p. 1254) · `gt158:contact`
- [Proposition 12.217 · Persistent contact and yield of a local preparation](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L102008-L102021) (p. 1255) · `gt155d:contact`
- [Proposition 12.218 · Spatial cost of approximate contact](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L102043-L102058) (p. 1256) · `gt156d:patch`
