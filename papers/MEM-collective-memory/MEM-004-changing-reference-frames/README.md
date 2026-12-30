# Preserving information under changing reference frames

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-004** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Statistical Physics* | 09 of 12 · Response and memory studies | 12–24+ person-weeks |

**Research programme** · Relational memory and orientation

## Scope

Find the minimum information about an original reference frame needed to preserve historical answers when every carrier and reader can be replaced.

## Proposed abstract

A population may preserve all relative signs while losing the convention that gave a sign its external meaning. We ask which future questions can still be answered after such a change. A finite-group model will separate agreement between neighbors from identification of a past frame and quantify the value of noisy landmarks and action feedback.

## Research plan

Start with $g_i\in G$ on the vertices of a connected graph, observed through relative elements $g_i^{-1}g_j$. Common left multiplication leaves the observations invariant. At each generation allow noisy transmission to new vertices and randomly remove old ones. Score a relative query and a query about the initial convention separately. State the prior on the global transformation and the physical origin of every anchor.

- [ ] Solve the noiseless sign case. Pair each history with a globally flipped history and verify equality for every permitted relative probe. Allow a task with a nontrivial stabilizer and identify its distinguishable cosets.
- [ ] Represent replacement as a graph through space and time. Identify which observations connect a current component to an initial landmark. Prove the noiseless connectivity criterion under an explicit model of edge constraints.
- [ ] With noisy landmarks derive a testing lower bound for historical orientation. Construct a matching estimator on trees or expanders and quantify how common flips change the value of multiple anchors.
- [ ] Test whether action feedback actually breaks the symmetry by transforming sensors and actuators jointly. Include a control where the device takes the same actions but their consequences carry no orientation information.
- [ ] Extend to a nonabelian finite group and track the ordering of transports around cycles. Publish orientation error, relative error and coverage by generation under complete replacement.

## What would justify a separate paper?

Prove a necessary and sufficient criterion in one replacement model and a finite-noise resource bound. Establish the improvement over static group synchronization and the existing sign examples. Avoid interpreting a recovered convention as evidence of subjective continuity.

## Related papers

[GTT-CTL-004](../../CTL-quantum-control/CTL-004-reference-frame-formation/) studies acquisition of a quantum reference. This project asks whether a convention stays tied to its historical origin. [GTT-MEM-002](../MEM-002-decision-memory/) handles address permutations and [GTT-ORG-003](../../ORG-self-organization/ORG-003-quantum-module-assembly/) treats assembly.

The reserve project [GTT-QIN-007](../../QIN-quantum-information/QIN-007-predictive-screens/) asks which correlations survive compression into a smaller memory and when an entangled reference can be recovered.

## Source passages

- [Collective memory · T59–T60 · Agreement, landmarks and viewpoint](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L13792-L13833)
- [Collective memory · T79 · Joint sensor and actuator transformations](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L14755-L14779)
- [Collective memory · T84 · Orientation groups](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L14870-L14889)
- [Research Note 42 · Part XVI · Landmark information floor](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L9208-L9233)
- [Experience synthesis · Persistence and perspective](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/experience_synthesis.tex#L882-L901)
