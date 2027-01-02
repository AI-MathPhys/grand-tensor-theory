# Continuity of an artificial agent’s self-model across controller replacement

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-010** · [Collective Memory](../../MEM-collective-memory/) · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Machine Intelligence* | *Nature Communications* |

**First objective.** Identify the smallest record that lets a replacement controller predict the consequences of its own actions before it has a chance to learn from fresh feedback.

## Scope

A controller that inherits a log of successful actions may fail when the arm it controls has changed. Conversely, the same controller may succeed on a new task because it knows how the arm responds. The distinction matters whenever a software upgrade or restart separates the system that learned a skill from the one that must use it.

Here, continuity of identity has a narrow operational meaning. Two histories count as equivalent when they predict the same outcomes for every allowed action after a handover. We will vary the body, the task and the controller independently to determine which distinctions must cross that boundary. The target is a transferable model of action consequences. The study makes no inference about subjective experience.

## Proposed abstract

An artificial agent can retain a detailed record of its past and still misjudge what it can do after an upgrade. Success on familiar tasks gives little indication of whether a successor has inherited a model of its abilities or simply learnt to repeat useful actions. We propose to separate these explanations by transferring the same record to controllers that face different combinations of familiar tasks and altered capabilities. In simulated robots and software agents, we will exchange records between otherwise identical systems and measure how each successor predicts the consequences of an unfamiliar action before receiving feedback. By varying the information available at handover, we aim to establish when a compact account of an agent’s capabilities can preserve competent behaviour across successive replacements. The resulting test could guide the design of persistent agents that recognise which parts of their own experience remain reliable after a change.

## Core pillars

1. **A measurable cost of continuity.** Start with a finite set of actuator maps and a shared menu of probes. Construct two histories with identical visible state and task success but opposite optimal first actions on a new target. For exact predictions, count the distinct response laws at each shared observation. For approximate predictions, bound the error from merging two laws and test whether a smaller record still preserves optimal decisions.
2. **A causal test of the record.** Cross the source of the record with the actual actuator map. Compare a correct transfer, an exchange between different maps, a sham exchange between equivalent maps and a reset. A useful self-model should shift predictions in the direction specified by the donor map. Restoring the correct record should rescue performance before the first observation of the new action.
3. **Transfer beyond a single interface.** Introduce hidden changes in joint response in a simulated reaching task. Repeat the same design in a local software environment where tools differ in precision or output units. Vary the task independently of those changes. Compare whether the same measure of distinguishable action outcomes predicts the memory needed in both settings.

## Research and writing plan

- [ ] Solve the finite example by enumeration. State which side information the successor receives, charge every transmitted bit and keep the controller weights fixed across histories. Check the limits of free calibration and indistinguishable actuators.
- [ ] Pin the simulator and tool implementations. Split by actuator maps, tool configurations and goals before generating trajectories. Randomise names and remove identifiers, timestamps and cached state that could reveal the source.
- [ ] Compare explicit calibration, compressed histories, retrieval, recurrent policies and a controller given the true map. Match storage and interaction budgets, and allow joint encodings of the task and the agent’s capabilities.
- [ ] Predefine predictive log loss on a common set of action probes and first-action regret on held-out tasks. Score predictions on separate copies of the simulator to prevent feedback leakage. Estimate paired uncertainty across independent controller seeds and environments.
- [ ] Test repeated handovers, partial changes and deliberately stale records. If retrieval matches calibration, narrow the claim to the information that must survive. If sham exchanges produce comparable effects or the advantage disappears on independent goals, report the failed separation before expanding the benchmark.
- [ ] Open the paper with the crossed handover experiment. Show the exact memory bound, the two transfer tests and the failure regimes in separate figures. Archive protocols, frozen splits, seeds, null outcomes and runnable evaluations for the Nature track.

## Related papers

- [GTT-APP-005 · Operational identifiability limits of self-models and conscious states](../APP-005-operational-self-identifiability/) asks what an observer can infer. Here the successor itself must act on a transferred record.
- [GTT-APP-004 · Collective memory under turnover](../APP-004-collective-memory-turnover/) studies persistence across a population. The present test isolates a change of controller and a change of capability in one agent.
- [GTT-MEM-005 · Autonomous self-calibration under internal drift](../../MEM-collective-memory/MEM-005-autonomous-self-calibration/) supplies the calibration comparison. Its controller can learn during operation. The first decision after replacement is decisive here.
- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) provides the response equivalence criterion.

## Source passages

- [Grand Tensor monograph, history equivalence and minimal predictive states](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L6480-L6528). For the handover, fix the observations shared by both controllers and restrict the future tests to actions available to the successor.
- [Grand Tensor programme · Which differences between histories matter?](../../../README.md#which-differences-between-histories-matter) gives the predictive criterion to specialise to post-replacement actions.
- [Bongard, Zykov and Lipson, *Resilient machines through continuous self-modeling*](https://doi.org/10.1126/science.1133687) and [Kumar et al., *Rapid Motor Adaptation*](https://arxiv.org/abs/2107.04034) motivate the comparison with online adaptation.
- [MemoryArena](https://arxiv.org/abs/2602.16313) provides a comparison with multi-session tasks. The additional intervention here is to vary the capabilities of the successor independently of the history it receives.
- [Gymnasium’s MuJoCo Reacher](https://gymnasium.farama.org/environments/mujoco/reacher/) provides the starting environment. The handover and actuator interventions are proposed extensions.
