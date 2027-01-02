# The Physical Cost of Starting an Autonomous Quantum Operation

[All papers](../../README.md) · [Quantum Control, Symmetry and Reference Frames](../README.md) · **GTT-CTL-002** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🔵 In progress · [Exploration cycle 2](research-archive/exploration_notes_cycle_0002.tex) | *Quantum* |

## Scope

Separate detection of the first arrival from accumulation of timing errors over repeated contacts. Quantify the resources a local entrance needs to start a quantum operation at an uncertain arrival time. The same device must continue an old load or begin a fresh one while preserving both the displaced state and its reference.

## Proposed abstract

How accurately can a permanently coupled device tell when a new input arrived? An operation driven by the laboratory calendar and one driven by the age of a request can agree at a single deadline. We study a pair of future tests that distinguish the two clocks. We seek a lower bound on the number of bonds meeting the entrance at a given mean Bell error and a construction attaining its order. The comparison includes stationary inputs, occupied backgrounds and moving packets whose preparation may already supply the missing time reference. We will then test whether an entrance that meets one deadline can preserve the entire coherent history when the caller is allowed to replace the carrier.

## Research plan

Begin with one excitation on a simple graph, a localized insertion and a fixed receiver. The Grand Tensor monograph relates temporal resolution to disturbance. Here the unknown arrival date must be available to two later operations. The single-particle and many-body resource counts require separate arguments.

- [ ] Fix an old input entangled with a spectator, a fresh independent pair and two deadlines. Write the ideal channels for continuing and restarting the load at time $T+u$. Use a write that fails to commute with free evolution. Include missed insertions in the error.
- [ ] For an insertion $J$ compare the incoming and outgoing generators through $G_+J-JG_-$. Remove a common phase and derive a speed requirement from distinguishability at nearby dates. Check the passage from a time average to a uniform resource bound.
- [ ] Let $b$ count incident edges and $\epsilon$ denote mean Bell loss. Test whether $b=\Omega(1/\epsilon)$ is sharp in the one-excitation class. Report the receiver size, maximum degree and total wiring of the upper construction.
- [ ] For populated entrances, bound the variance by summing connected bond covariances. Compare short-range initial correlations with a coherently prepared background. Account for the time and radius needed to create the latter.
- [ ] Repeat with packets of equal site density and different phases. Track incoming energy spread and hidden clock correlations. Test interleaved arrival dates and a second request while the first remains unresolved.
- [ ] Release a matching resource law or an explicit family separating the two input models. State which part of the timing information still arrives from outside.

### Timing tolerance under two intervention rules

- [ ] Fix the signed edge instrument $K_e$ of [GTT-ORG-004](../../ORG-self-organization/ORG-004-turnover-selection/), its common free Hamiltonian $H_*$ and spectral width $D>0$. With $U(t)=e^{-itH_*}$, compare the following isometry at $t=T_j$ and $t=T_j-d_j$ on every call, retaining all earlier records and a reference.

$$
H_*=\begin{pmatrix}2&1&0&0\\1&-1&0&-1\\0&0&-1&0\\0&-1&0&0\end{pmatrix}.
$$

$$
V_j(t)=\sqrt{1-\rho_j}\,|0\rangle\otimes U(t)
 +\sqrt{\rho_j}\sum_e |e\rangle\otimes U(t)K_e .
$$

- [ ] Assume orthogonal labels, a fixed lower bound $0<\rho\le\rho_j\le1$ and $D|d_j|\le\pi$. The elapsed-time error acts on the bypass too. Measure worst-case half trace distance on the whole output as the history length grows. Keep the nominal schedule identical in both experiments.
- [ ] **Continuing carrier.** With no intervention between contacts, test whether vanishing error is equivalent to $\sum_j d_j^2\to0$. Recompute the invariant subspace of the averaged edge map and the contraction $(1+\sqrt2)/3$ on its orthogonal complement. Check that the drift couples to a contracting direction and establish necessity along arbitrary error arrays.
- [ ] **Replacement allowed.** Allow common interventions to keep every output and present fresh jointly prepared carriers. Test the sharper criterion $\sum_j|d_j|\to0$. Pair a telescoping upper bound with an input using extremal energy modes and signs chosen for the prescribed error array. Record the calibration knowledge needed for that witness.
- [ ] For $m$ contacts try $d_j=c/m$ with fixed $0<Dc<\pi$, then alternate signs. The squared sum vanishes while the absolute sum stays $c$. Compare with $c/m^{3/2}$ and $c/\sqrt m$. Repeat with a shrinking contact probability and incoherent record readout as controls outside the claim. Release full output distances and single-deadline Bell errors separately.

## Scope and non-overlap

These criteria concern a specified free-flight error after admission. Derive the map from unscheduled arrivals to such errors before using them to price entrance bonds. [GTT-CTL-005](../CTL-005-direction-discrimination/) fixes the input packet and varies spatial readout. [GTT-MIC-005](../../MIC-microscopic-interactions/MIC-005-quantum-relay-width/) studies regeneration across new physical channels.

## Related papers

[GTT-MIC-006](../../MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) assumes a registered incident carrier at every date, including vacancies. Use this as a baseline when testing requests whose content and arrival time are chosen after launch.

The monitor in [GTT-QIN-001](../../QIN-quantum-information/QIN-001-causal-quantum-stopping/) observes emissions. Here a physical contact launches an operation. Compare reference costs with [GTT-CTL-001](../CTL-001-finite-charge-references/) and pass the admissible launch conditions to [GTT-MIC-004](../../MIC-microscopic-interactions/MIC-004-collision-hamiltonians/).

## Cross-project validation

Use the same ports, input code, deadline and reference when comparing the prepared-operation model of [GTT-MIC-003](../../MIC-microscopic-interactions/MIC-003-unweighted-instruments/) with the accessibility question of [GTT-CTL-003](../CTL-003-symmetry-accessibility/). Explicitly report externally supplied triggers or phase references, and test a second request rather than inferring continued service from a single successful launch.

## Source passages

### Working notes for the proposed tests

- For the coherent-history test, see [timing accuracy](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L144168-L144202), the [transversality bound](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L144219-L144239) and the [Hamiltonian convention](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L115743-L115767).

### [The Renewal Grand Tensor](../../../draft_notes/Grand_Tensor_Monograph_V163.tex)

- [Overview · Temporal resolution and phase control](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L1320-L1329)
- [Overview · A timing bound for a binary flag](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L2817-L2819) · `v141:supply-time`
