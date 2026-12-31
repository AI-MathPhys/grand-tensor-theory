# Universality and Nonuniqueness of Quantum Instruments on Unweighted Graphs

[All papers](../../README.md) · [Microscopic Interactions and Emergent Quantum Dynamics](../README.md) · **GTT-MIC-003** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Annales Henri Poincaré* | 06 of 10 · Upstream studies | 10–20 person-weeks |

**Research programme** · I-II and Ω-II

## Scope

Determine which finite quantum instruments can be approximated by a prepared excitation evolving on a simple graph with equal hopping strengths. Keep physical ports and the logical frame fixed across targets. Count how many inequivalent graphs can realize the same operation.

## Proposed abstract

A unitary walk can encode a quantum instrument in its output ports. We ask whether arbitrary complex isometries from four input modes to twenty-four output modes admit approximations with fixed maximum degree, a common preparation and a target-independent schedule at each precision. We then ask whether two physically distinct graphs can agree on the complete coherent output. The aim is an explicit cost bound and a nonuniqueness test that survives removal of inaccessible subgraphs and trivial changes of coordinates.

## Research plan

Begin with a graph chosen for each target. The distinction between choosing the wiring and producing that wiring from unselected matter is central. A construction on prepared graphs answers the synthesis question only.

- [ ] Write $W=\sum_{e=1}^6 |e\rangle\otimes K_e$ with $\sum_e K_e^\dagger K_e=I_4$. Specify whether the output record remains coherent or is measured. State the allowed complex preparation, time convention and equivalence under changes of representation.
- [ ] Construct a real embedding of complex amplitudes and a simple-graph implementation of signed couplings. Verify injectivity, unwanted sectors and the actual preparation of the phase reference. Test conjugate inputs and a non-real target.
- [ ] Prove a uniform operator error bound on the input code including leakage. Report time, degree, sites and bonds as accuracy increases. Compare exact and reduced propagation on small instances and test generic isometries alongside structured ones.
- [ ] Find two connected graphs with the same fixed ports and target. Exclude port-preserving isomorphisms and differences confined to unreachable modes. Compare cost at matched precision, then test hidden times and local interventions.
- [ ] Distinguish equality at one deadline from equality of the complete process. If a probe separates the graphs, quantify its resolution. If they agree on every allowed probe, characterize the remaining freedom on the accessible subspace.
- [ ] Compare with known universal continuous-time quantum walk constructions. State exactly which combination of uniform preparation, resource bound or physical degeneracy adds a theorem.

## Related papers

[GTT-MIC-006](../../MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) tests a specific repeated instrument on a prepared occupied graph. Its control experiment keeps the displaced clients and the complete history, including unsuccessful offers.

Use [GTT-QIN-003](../../QIN-quantum-information/QIN-003-heralded-source-tests/) to certify success branches, [GTT-QIN-005](../../QIN-quantum-information/QIN-005-sequential-quantum-memory/) to test compatibility across successive calls and [GTT-MIC-004](../MIC-004-collision-hamiltonians/) to challenge agreement between deadlines.

## Cross-project validation

For a matched comparison with [GTT-CTL-002](../../CTL-quantum-control/CTL-002-quantum-start-cost/), [GTT-CTL-003](../../CTL-quantum-control/CTL-003-symmetry-accessibility/) and [GTT-MIC-004](../MIC-004-collision-hamiltonians/), retain the ports, input code and reference. Compare at intermediate times and a second request, and record external timing or phase resources rather than treating a prepared single-operation implementation as autonomous service.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 6.47 · Completely positive compatibility of a fixed factorization](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L15734-L15754) · `thm:op088-dynamic-choi`
- [Overview · Equal endpoint amplitudes and different paths](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L2043-L2049)
- [Theorem 29.37 · Five preparations certify a heralded unitary bridge](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L208709-L208728) · `thm:GT90-five-preparation-bridge`
