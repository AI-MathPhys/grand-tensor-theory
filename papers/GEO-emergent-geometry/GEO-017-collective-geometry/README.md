# Collective Selection of a Common Spacetime Geometry in Interacting Renewal Networks

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-017** · [Self-Organization](../../ORG-self-organization/) · [Renewal Theory](../../REN-renewal-dynamics/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🔵 In progress · [Exploration cycle 2](research-archive/exploration_notes_cycle_0002.tex) | *Classical and Quantum Gravity* |

**First objective.** Find a local interaction law under which fields with initially different propagation speeds approach one characteristic cone. Test whether renewal records from the same system predict that cone independently.

## Scope

Imagine launching two disturbances from one site. Their wavefronts separate. Can a change in the timing of interactions bring the fronts together in every direction, even if each site remains just as active? Would a small change in the microscopic law split them again?

[GTT-GEO-008](../GEO-008-emergent-spacetime/) reconstructs a spacetime geometry under specified physical conditions. [GTT-GEO-016](../GEO-016-hidden-circulation/) varies collective stability at fixed geometry. Here the geometry inferred from propagation can itself change as the network evolves.

## Proposed abstract

A single characteristic cone imposes a separate constraint on each of six directional couplings in an inertial renewal lattice. We ask whether collective dynamics can make those constraints attracting. We compare periodic activity patterns with identical firing rates at each site. In an illustrative two-field model, a travelling wave preserves a difference between the fields, while a permutation of the same firing phases drives that difference to zero. The result depends on an assumed response to neighbouring activation times. We propose to derive or rule out such a response in a local renewal model, measure its sensitivity to perturbations and compare the resulting cone with a second reconstruction from timed jumps. The comparison can fail even when all fields agree on their propagation speeds.

## What counts as a common geometry?

Use the same physical coordinates and clock for every field. In the [monograph's inertial model](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L152863-L152936), $M$ is the positive inertia matrix and $K_a$ is the positive stiffness matrix in root direction $r_a$. All fields share one principal cone exactly when

$$
K_a=\kappa_a M \quad (a=1,\ldots,6),\qquad
\omega^2=k^{\mathsf T}Gk,\qquad G=\sum_a\kappa_a r_a r_a^{\mathsf T}.
$$

For two fields, this imposes twelve independent scalar constraints at fixed $M$. A test of selection must start away from this set. It must also exclude a collapse of all speeds to zero. Even if the constraints hold, the renewal records must independently predict the same directional speeds and drift. Recovering the lapse and spatial metric separately requires additional calibration.

## A test with equal firing rates

In each of the [three activity patterns](https://github.com/AI-MathPhys/grand-tensor-theory/blob/eb5f8dc7ce1e57f831ce197fcc0a79ad6f1bfda8/assets/grand-tensor-overview.svg), every site fires once per six ticks. Arrange the twelve rows around a ring. In the wave, neighbouring sites always fire one tick apart. Scrambling the rows preserves the number of active sites at every tick, but changes the delays between neighbours.

For a concrete test, normalize each stiffness matrix by the inertia, $A_a=M^{-1/2}K_aM^{-1/2}$. Suppose a one-tick delay halves the difference between its two diagonal entries while preserving their sum. A two- or three-tick delay halves the off-diagonal entry. All other components stay fixed. Simultaneous firings leave the matrix unchanged. Count each ring edge once per period, using the shorter delay around the six-tick cycle.

Measure the splitting $\sigma$ by taking half the largest eigenvalue gap among the six matrices. The last column gives the largest fraction of a nonzero initial splitting that can remain after one period.

| Schedule | One-tick edges | Two- or three-tick edges | Worst-case fraction remaining |
| --- | ---: | ---: | ---: |
| Scrambled | 1 | 11 | 1/2 |
| Synchrony | 0 | 0 | 1 |
| Wave | 12 | 0 | 1 |
| Balanced permutation | 6 | 6 | 1/64 |

The [working calculation](research-archive/README.md) gives the exact worst-case factor for this rule. The fourth row is an additional control that attains the best possible contraction on twelve edges. A wave and the scrambled pattern both trigger twelve updates. Their effects differ because the wave repeatedly corrects only one component. The example assumes the response law and leaves the mean stiffness in each direction unchanged. It therefore leaves the value of the limiting geometry dependent on the initial conditions.

## Research plan

- [ ] Derive effective directional stiffnesses from local renewal interactions without imposing proportionality or supplying a target metric. Identify an open set of initial conditions with distinct cones, or a conserved quantity that prevents convergence.
- [ ] Measure the rate of approach to a common cone under perturbations to the clocks, interactions and initial couplings. Control the smallest propagation speed and the dependence on network size and resolution.
- [ ] Change the timing at fixed site frequencies and, where possible, fixed activity per tick. Perturb the fields after switching schedules to distinguish loss of attraction from an actual reopening of the cone splitting.
- [ ] Estimate the jump moments and drift from separate renewal records. Compare them with directional wave speeds in the same chart and units, with errors for finite sampling and lattice spacing.
- [ ] As a later extension, test whether collective fluctuations induce a connection whose transport around loops is observable. Establishing autonomous gauge dynamics would also require an evolution law for that connection. A collective phase symmetry alone is insufficient.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The calculation checks the four schedules and compares a common cone with two independently specified sets of jump rates. The examples use synthetic inputs. The derivation from a microscopic law and the independent reconstruction from data remain open.

## What would justify a separate paper?

An attraction theorem for a family of local renewal laws, with an independent test of the selected geometry, would address the [microscopic selection problem](../GEO-008-emergent-spacetime/paper/main.tex#L3377-L3386). A robust obstruction identifying which collective interactions necessarily preserve distinct cones would also answer the question. The illustrative mixing rule alone falls short of either result.

## Related papers and prior work

[Anber and Donoghue](https://arxiv.org/abs/1102.0789) study how interactions can bring limiting speeds together as the energy scale changes. [Visser and Weinfurtner](https://arxiv.org/abs/gr-qc/0506029) identify conditions for two phonon modes to share an effective metric. Here the control variable is the timing of interactions, and the renewal record supplies a separate prediction of the geometry.

## Cross-project validation

Compare the timing statistics with [GTT-ORG-005](../../ORG-self-organization/ORG-005-finite-population-order/) and test the reconstruction against [GTT-GEO-008](../GEO-008-emergent-spacetime/). Use [GTT-GEO-016](../GEO-016-hidden-circulation/) to check for changes in stability that leave geometry fixed. For the gauge extension, compare effective transport in [GTT-LGT-007](../../LGT-lattice-gauge-theory/LGT-007-hidden-vertex-holonomy/) with the emergence of gauge excitations in [Levin and Wen](https://arxiv.org/abs/cond-mat/0407140).

## Source passages

- *The Renewal Grand Tensor*, [common-cone factorization and quantitative obstruction](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L152863-L152936).
- *The Renewal Grand Tensor*, [RC.9–11 · jump moments, metric, lapse and shift](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L11596-L11632) and [comparison with wave propagation](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L152780-L152861).
- *The temporal organization of interactions shapes collective order and memory*, [G7 · choosing a wavelength without changing mean motion](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1703-L1758). This motivates the matched activity controls. The two-field update is introduced here.
