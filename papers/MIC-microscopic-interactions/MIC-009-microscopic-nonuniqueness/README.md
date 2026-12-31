# Microscopic Nonuniqueness and the Recovery of Hidden Interactions

[All papers](../../README.md) · [Microscopic Interactions and Emergent Quantum Dynamics](../README.md) · **GTT-MIC-009** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review A* |

**First objective.** Exhibit distinct interaction strengths that give the same limiting dynamics at a fixed set of ports. Then specify an experiment on the same microscopic material that recovers the difference, including the time and control it consumes.

## Scope

We study which microscopic couplings are identifiable when an experimenter prepares whole regions and observes only their occupations. A coarse site is a complete graph of $m$ physical sites. Each edge of a bounded-degree coarse graph becomes one microscopic bridge. The microscopic degree grows with $m$. The experiment must specify how it prepares, moves and reads the contents of a region.

## Proposed abstract

Does agreement on a quantum operation determine its microscopic interaction law? We examine hard-core hopping with a variable contact energy. A symmetric preparation can suppress the effect of contact over a long observation window. Near resonance, the same preparation can populate a second excitation in a region. We compare these regimes with a third experiment that returns material coherently and converts a hidden phase into a final occupation probability. The aim is to characterize when two laws give indistinguishable data, how rapidly that equivalence fails as access improves and what calibration the distinguishing experiment requires.

## Two observation scales

Use the convention $U_g(t)=\exp(it[A+gD])$. Here $A$ moves one excitation along an edge to an empty site and $D$ counts occupied edges. Fix the total number of excitations. Initially put at most one excitation in each clique, uniform over its sites. Observe counts at time $mT$ for bounded $T$, after removal of a common phase.

- **Away from resonance.** For bounded $g$ with $m|g-2|\to\infty$, test convergence to binary hopping with zero effective contact. In particular, compare $g=-1$ and $g=1$.
- **Near resonance.** For $g=2+\lambda/m$ with fixed $\lambda$, derive the limiting motion on clique populations with bosonic hopping weights and energy $\lambda$ per pair. Check whether a binary description loses observable probability.
- **Coherent return.** Permit timed permutations of entire cliques with their bridge sites aligned. Test whether repeatedly returning the material can excite modes hidden from the uniform preparation. Keep the final measurement a count event.

## Research plan

- [ ] Prove error bounds uniform on fixed charge sectors for bounded coarse degree. Track the dependence on graph size, time, proximity to resonance and the number of interventions.
- [ ] Derive the two-clique double-occupation probability at $T=\pi/4$ in both limits. Compare the reduced matrix with full microscopic evolution before taking $m$ large.
- [ ] Reconstruct the same signed replacement operation at $g=\pm1$ with identical supplied port controls. Record all projections, waits, clocks and discarded systems. Test the comparison with private references and repeated calls.
- [ ] Build the six-clique return experiment in the [research record](research-archive/README.md). Prove upper and lower bounds on the time and number of aligned swaps needed for a fixed distinguishing bias in this experiment class.
- [ ] Add an unknown potential proportional to the degree at each occupied site. Determine whether the phase reveals only the sum of field and contact. Price a separate calibration and test finite timing resolution.
- [ ] Compare a fixed number of experiments with repeated sampling as $m$ grows. State the strongest equivalence that survives when the error per experiment can accumulate.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The pilot evolves two particles on two cliques. Near resonance both excitations can reach the same clique even though no microscopic site can hold two. A separate calculation checks how the final mixer would convert a phase difference into a count difference.

## What would justify a separate paper?

A sharp result would pair an indistinguishability bound for one experimental class with an attainable recovery threshold under a specified enlargement of that class. A single insensitivity example would leave open the cost of recovering the coupling.

## Related papers and prior work

[GTT-MIC-002](../MIC-002-interaction-sign/) asks when a sign can be detected on a specified graph. [GTT-MIC-004](../MIC-004-collision-hamiltonians/) studies effective Hamiltonians from collisions. Here both the site resolution and the permitted interventions enter the inference problem. [Bravyi, DiVincenzo and Loss](https://arxiv.org/abs/1105.0675) give a framework for deriving effective Hamiltonians. The issue here is how the errors behave over an experiment that deliberately returns population to other modes.

## Cross-project validation

Give [GTT-ORG-004](../../ORG-self-organization/ORG-004-turnover-selection/) pairs of microscopic laws that agree at the service ports. Require a physical path from any additional sign measurement to a change in reproduction. With [GTT-CTL-002](../../CTL-quantum-control/CTL-002-quantum-start-cost/) count the timing reference and switching cost of the return experiment.

## Source passages

- [The Renewal Grand Tensor · Theorem 2.26 on an unobservable interaction sign](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L7890-L7898).
- The separate working notes `GT_Foundations_Microscopic_Primitive_Research_Notes_V100_f1.tex` contain the change of resolution in F004, matched replacement in F014 and return and calibration tests in F021–F025.
