# Predictive memory and the arrow of time in turbulent pair dispersion

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-008** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Nonlinear Partial Differential Equations](../../PDE-nonlinear-equations/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Determine whether a model that resolves the present separation and relative velocity of two tracers can reproduce the difference between their forward and backward dispersion over several steps.

## Scope

The same turbulent flow can carry a patch of material away from its source and bring together particles that started far apart. Predicting these two processes requires following pairs in opposite directions through the flow. We will test the information needed for this task at a given sampling interval and spatial resolution. The result would concern a reduced description of tracer motion. The regularity of the underlying velocity field lies outside the study.

## Proposed abstract

In three-dimensional turbulence, particles at a given distance apart tend to separate faster when their paths are followed backwards in time. The transfer of energy across scales explains this asymmetry at short times, but leaves open how much of each pair’s history a model must retain to predict the spread of a cloud over longer intervals. We propose to trace pairs through simulated and laboratory flows and compare those that reach the same separation with the same relative velocity after different journeys. A model fitted to successive observations will first establish how much asymmetry the present state can explain. We will then test whether recording the last contraction or expansion improves predictions across scales. Identifying where this memory matters could guide the design of transport models that estimate both where tracers will travel and where they came from.

## Core pillars

1. **A common starting point.** Sample pairs at a central instant and trace them in both directions. For each initial separation, measure backward minus forward mean squared displacement of the separation vector. Reproduce the short-time cubic law in its regime of validity before examining longer lags.
2. **A test of the resolved state.** Fit a transition law for separation and relative velocity that can already be irreversible. Iterate it from the same initial ensemble in both directions, estimating reverse transitions from the same adjacent observations and reversing velocity signs. Compare the resulting asymmetry with the measured curve at lags excluded from fitting.
3. **A physical memory variable.** Add the time since the last change in the sign of radial relative velocity, using only the history available in each direction. Test whether this variable explains residual errors in the curve and in the probability of rapid separation. Compare with adding instantaneous relative acceleration and with retaining a longer sequence of observations.

## Research and writing plan

- [ ] Sample bounded space–time regions of the Johns Hopkins forced isotropic simulation. Integrate passive tracers with periodic boundaries and unwrap their paths. Check convergence under changes in integrator, interpolation and cadence against the short, finely sampled record.
- [ ] Fix starting scales, forecast horizons in local turnover times and a minimum useful reduction in prediction error before testing. Split by time blocks with buffers longer than each trajectory window. Exclude shared tracer histories between fitting and evaluation.
- [ ] Validate the analysis on reversible dynamics and on an irreversible Markov process with a known state. Refine the state bins and match model capacity to quantify apparent memory from coarse observations or an underfit transition law.
- [ ] Repeat the frozen comparison on water-tank tracks. Estimate velocities from positions using only the appropriate side of each time point. Audit secondary circulation, tracking errors, field-of-view losses and the number of independent blocks. Report uncertainty by block and restrict the comparison to supported lags.
- [ ] If retaining history improves forecasts equally in both directions while leaving the asymmetry unchanged, report the two findings separately. If better resolution removes the gain, identify the resolution at which the simpler model suffices.
- [ ] Open the paper with matched pairs whose histories differ. Follow their trajectories with a plot of the measured and predicted asymmetry across scales, then show the independent laboratory comparison. Archive the sampling queries, trajectory code, data splits and sensitivity checks.

## Related papers

- [GTT-OPR-009 · Orientation, Irreversibility and Hidden Memory in Noisy Predictive Dynamics](../../OPR-operational-reconstruction/OPR-009-record-orientation/)
- [GTT-OPR-007 · Observation Renormalization and the Identifiability of Temporal Memory](../../OPR-operational-reconstruction/OPR-007-observation-renormalization/)
- [GTT-PDE-001 · Necessary Spectral Transfer for Critical Sobolev Growth in Navier–Stokes](../../PDE-nonlinear-equations/PDE-001-critical-spectral-transfer/)

## Source passages

- [Grand Tensor monograph, information lost by truncating a history](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L14221-L14235). The stationary finite-alphabet construction gives a benchmark for binned trajectories. Check the effect of sampling and conditioning on the central separation before using it in either time direction.
- [Jucha and colleagues, *Time-reversal-symmetry Breaking in Turbulence*](https://arxiv.org/abs/1406.4790) derives the short-time benchmark for particle pairs.
- [*Diffusion approximation in turbulent two-particle dispersion*](https://doi.org/10.1103/PhysRevE.88.041001) provides a comparison with closures based on separation statistics.
- [Johns Hopkins Turbulence Database, forced isotropic turbulence](https://turbulence.idies.jhu.edu/datasets/homogeneousTurbulence/isotropic) documents the velocity fields and the two sampling intervals.
- [Shnapp and colleagues’ laboratory particle archive](https://zenodo.org/records/6802680) provides the experimental coordinates, sampling units and flow conditions.
