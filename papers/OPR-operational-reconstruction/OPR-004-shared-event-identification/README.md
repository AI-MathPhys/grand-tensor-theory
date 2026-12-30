# Identifying shared physical events from partial interventions

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-004** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review E* | 07 of 12 · Response and memory studies | 10–20 person-weeks |

**Research programme** · Shared events and causal interventions

## Scope

Determine which physical events can be inferred to influence two readouts when interventions address overlapping groups of transitions and have imperfect targeting.

## Proposed abstract

Shared inputs, one-way writing and reciprocal feedback can produce similar correlations between an early response and a later record. Restricted perturbations give only projections of the effects of individual jumps. We seek a sharp lower bound on the magnitude of their overlap after accounting for measured common inputs, uncertainty in the perturbation profiles and finite sampling. We will test which additional interventions distinguish reciprocal pathways from simultaneous jumps.

## Research plan

In a finite continuous-time jump process let $j_E,j_M$ be changes in the two conditional forecasts across a marked transition. Weight events by intensity times path probability and time. For intervention profiles $h_i$, define $G_{ij}=\langle h_i,h_j\rangle$, $B_{iY}=\langle h_i,j_Y\rangle$ and $A=B^\top G^\dagger B$. Write $D$ for the full effect Gram matrix. The source argument gives $D-A\succeq0$ and a residual radius $\sqrt{(D_{EE}-A_{EE})(D_{MM}-A_{MM})}$.

- [ ] Derive the score identity for predictable rate perturbations and specify how the diagonal budgets are measured. Compare a full-state fork with a fork that reconstructs unobserved variables conditionally.
- [ ] Minimize $\int |j_Ej_M|\,d\nu$ over effects compatible with the measured projections. First solve the unrestricted Hilbert-space problem. Then impose realizability by a common generator and two bounded readouts.
- [ ] Project out a calibrated common input. Allow uncertainty in both the nuisance and target profiles. Determine whether small singular values of $G$ can make a nominally positive bound disappear.
- [ ] Construct confidence bounds from independent runs. Split calibration and evaluation data, retain negative results and report coverage near a rank change and under off-target perturbations.
- [ ] Compare common drive, one-way writing, feedback and a single state-dependent joint jump. Test directional cuts independently and together. Report when direction remains unidentifiable even with two positive reset responses.

## What would justify a separate paper?

Deliver a sharp identification interval with realizable endpoint examples, or a pair of indistinguishable mechanisms plus the smallest intervention that separates them. Benchmark against existing fluctuation-response inequalities. Claims about subjective experience lie outside these tests.

## Related papers

[GTT-OPR-002](../OPR-002-temporal-interaction-order/) studies passive observations. Use [GTT-REN-007](../../REN-renewal-dynamics/REN-007-switching-renewal/) for controlled changes of setting and [GTT-MEM-003](../../MEM-collective-memory/MEM-003-renewal-by-reading/) to test whether a physical return actually sustains a record.

[GTT-OPR-007](../OPR-007-observation-renormalization/) changes detection probabilities. [GTT-REN-010](../../REN-renewal-dynamics/REN-010-post-event-survival/) scales the focal hazard while keeping the preparation fixed. These provide two controls for interpreting an intervention.

## Source passages

- [Collective memory · T56–T57 · Shared history and partial intervention bounds](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L13612-L13677)
- [Collective memory · T65 · Off-target effects](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L14111-L14137)
- [Research Note 42 · Part XVI · Nuisance inputs and directional resets](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L9040-L9110)
- [Experience synthesis · Shared events · How to interpret the simulations](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/experience_synthesis.tex#L864-L881)
- [Fluctuation-response bounds for rate perturbations](https://doi.org/10.1103/h45s-4118)
