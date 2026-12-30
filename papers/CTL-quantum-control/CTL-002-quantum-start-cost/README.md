# The Physical Cost of Starting an Autonomous Quantum Operation

[All papers](../../README.md) · [Quantum Control, Symmetry and Reference Frames](../README.md) · **GTT-CTL-002** · [Formerly GTT-034](../../../registry.json) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* | 01 of 10 · Upstream studies | 8–16 person-weeks |

## Scope

Quantify the resources a local entrance needs to start a quantum operation at an uncertain arrival time. The same device must continue an old load or begin a fresh one while preserving both the displaced state and its reference.

## Proposed abstract

How accurately can a permanently coupled device tell when a new input arrived? An operation driven by the laboratory calendar and one driven by the age of a request can agree at a single deadline. We study a pair of future tests that distinguish the two clocks. We seek a lower bound on the number of bonds meeting the entrance at a given mean Bell error and a construction attaining its order. The comparison includes stationary inputs, occupied backgrounds and moving packets whose preparation may already supply the missing time reference.

## Research plan

Begin with one excitation on a simple graph, a localized insertion and a fixed receiver. V158 relates temporal resolution to disturbance. Here the unknown arrival date must be available to two later operations. The single-particle and many-body resource counts require separate arguments.

- [ ] Fix an old input entangled with a spectator, a fresh independent pair and two deadlines. Write the ideal channels for continuing and restarting the load at time $T+u$. Use a write that fails to commute with free evolution. Include missed insertions in the error.
- [ ] For an insertion $J$ compare the incoming and outgoing generators through $G_+J-JG_-$. Remove a common phase and derive a speed requirement from distinguishability at nearby dates. Check the passage from a time average to a uniform resource bound.
- [ ] Let $b$ count incident edges and $\epsilon$ denote mean Bell loss. Test whether $b=\Omega(1/\epsilon)$ is sharp in the one-excitation class. Report the receiver size, maximum degree and total wiring of the upper construction.
- [ ] For populated entrances, bound the variance by summing connected bond covariances. Compare short-range initial correlations with a coherently prepared background. Account for the time and radius needed to create the latter.
- [ ] Repeat with packets of equal site density and different phases. Track incoming energy spread and hidden clock correlations. Test interleaved arrival dates and a second request while the first remains unresolved.
- [ ] Release a matching resource law or an explicit family separating the two input models. State which part of the timing information still arrives from outside.

## Related papers

The monitor in [GTT-QIN-001](../../QIN-quantum-information/QIN-001-causal-quantum-stopping/) observes emissions. Here a physical contact launches an operation. Compare reference costs with [GTT-CTL-001](../CTL-001-finite-charge-references/) and pass the admissible launch conditions to [GTT-MIC-004](../../MIC-microscopic-interactions/MIC-004-collision-hamiltonians/).

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Overview · Temporal resolution and phase control](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1093-L1102)
- [Overview · A timing bound for a binary flag](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L2535-L2537) · `v141:supply-time`
