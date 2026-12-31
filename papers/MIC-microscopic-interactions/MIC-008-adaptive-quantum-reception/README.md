# Adaptive Quantum Reception under a Fixed Hamiltonian

[All papers](../../README.md) · [Microscopic Interactions and Emergent Quantum Dynamics](../README.md) · **GTT-MIC-008** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* |

**First objective.** Test whether a sender can inspect a released quantum system and use it to choose the next arrival on one prepared graph whose internal bonds remain fixed.

## Scope

On a prepared simple graph $G$, take $a_x=|0\rangle\langle1|_x$, $n_x=a_x^\dagger a_x$ and

$
H_G=-\sum_{\{x,y\}\in E(G)}(a_x^\dagger a_y+a_y^\dagger a_x+n_x n_y).
$

The graph is chosen before the sender chooses the sequence of customers. A refused customer can return with its entanglement intact. The sender can also remain silent or stop. The device must release each answer in time to affect the next choice. The sender supplies incident wave packets and can act on released registers and private memory.

## Proposed abstract

A device can reproduce a prearranged sequence of quantum operations yet fail when the next input depends on an earlier output. We study a receiver with stationary output registers, a moving control and a four-level resident. A single Hamiltonian must support continuation, replacement and refusal, including coherent commands and retries. We propose to bound the error of the entire interaction uniformly over adaptive senders, with a deadline for each output. The comparison includes private references, displaced register contents and all failed requests. We also count the physical volume and elapsed time needed for an increasing number of deliveries.

## The ideal receiver

Order the labels as $12,13,14,23,24,34$ with indices $1$ through $6$. Label zero denotes a blank. For $s=(1,1,1,1)^T/2$, $S=ss^\dagger$ and the rank-one projector $P_{ij}$ onto $(e_i-e_j)/\sqrt{2}$, set

$$
K_e=P_e/\sqrt{2}+\frac{\sqrt{2}+2\sigma_e}{6}S,\qquad
W X=\sum_e |e\rangle K_e X.
$$

The first three signs are positive and the last three negative. A resident $(r,X)$ meets a four-level arrival $Y$ carrying a command $c$ and integrity bit $a$. Export the previous label $r$, both controls and the grant bit $b=ca\,\mathbf{1}_{r\le3}$. At admission the remaining action is

| Condition | New label and resident | Released word |
| --- | --- | --- |
| Continue, $c=0$ | $WX$ | $Y$ |
| Replace, $b=1$ | $WY$ | $X$ |
| Refuse, $c=1$ and $b=0$ | $\lvert 0\rangle X$ | $Y$ |

Extend this map linearly. Between arrivals the resident evolves continuously. Silence consumes no output address. Start with label zero, a fixed resident and one intact seed replacement.

## Research plan

- [ ] Independently derive the admission map from a hard-core model with unit hopping and nearest-neighbour attraction on a prepared simple graph of bounded degree. Identify every initialized register and the energy carried by the incident wave.
- [ ] Reconstruct the stationary collector. Follow each displaced word to its destination. Check that a sender's operation on an earlier release commutes with all later ideal traversals.
- [ ] Allow a sender to measure or retain past releases, choose classical launch times and entangle the incoming data and command with a private memory. Include a retry of the very system returned after refusal.
- [ ] Prove a uniform error bound through the common drain time by replacing one interval at a time on a purified input. Keep classical launch errors, stops and all complementary output modes in the comparison. Test the earliest allowed feedback time.
- [ ] Obtain a delivery guarantee at adaptive stopping counts under intact replacement requests. Retest with impaired packets and mixed commands, specifying which terms change.
- [ ] Count the preparation, idle, collection and drain costs. Seek an improved rate or a lower bound under the same access restrictions. State the extra resources needed to prepare the arriving waves autonomously.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The check reconstructs all 28 control sectors of the ideal map. It includes a phase change invisible to separate label probabilities and a refusal test in which a substitute with the correct marginal passes a reference check with probability only $1/16$.

## What would justify a separate paper?

The decisive test is a uniform approximation for a receiver used inside a feedback experiment. A final-state fit for each fixed input list leaves that test open. The [research record](research-archive/README.md) gives a candidate schedule, error scale and cost to audit.

## Related papers and prior work

[GTT-MIC-006](../MIC-006-autonomous-instrument-replacement/) supplies the prepared sequence benchmark. [GTT-CTL-002](../../CTL-quantum-control/CTL-002-quantum-start-cost/) accounts for starting a quantum operation. [Childs, Gosset and Webb](https://arxiv.org/abs/1205.3782) study computation by interacting quantum walks. [Gutoski](https://arxiv.org/abs/1008.4636) gives a norm for distinguishing quantum strategies. Here the sender's allowed access and the times of release are part of the physical problem.

## Cross-project validation

Use [GTT-QIN-003](../../QIN-quantum-information/QIN-003-heralded-source-tests/) to test phase coherence and reference custody on both grants and refusals. Give [GTT-ORG-001](../../ORG-self-organization/ORG-001-renewal-resource-bounds/) the entire material and time ledger, including the unused capacity on histories that stop early.

## Source passages

- [The Renewal Grand Tensor · energy conservation for the signed instrument](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L1442-L1448).
- See the [update rule and adaptive reception theorem](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L145919-L145979) and the separate working notes `GT_I_Realization_V031.tex`, I.1391–I.1405. Use the permanent collection audit in I.1405 for the candidate scaling.
