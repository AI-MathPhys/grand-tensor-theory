# Recovering the growth history of the Universe from cosmic structure

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-022** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Astronomy* | *Nature Communications* |

**First objective.** Determine how many independent features of earlier cosmic growth can be recovered from a single epoch of matter clustering once the linear power spectrum at that epoch is fixed.

## Scope

Growth histories can leave small residuals in nonlinear clustering even when their final linear predictions agree. Existing emulators use this dependence to predict spectra. This project studies the inverse problem. It will restrict the family of expansion histories, construct histories that agree on selected observables and quantify what another measurement can recover. The initial experiment uses simulated matter fields at a fixed epoch. A separate observation model is needed before interpreting a result as a constraint on dark energy.

## Proposed abstract

The distribution of matter in the Universe reflects the growth of structure over cosmic time. Different expansion histories can produce the same pattern of clustering on large scales today, leaving open how much of their past can be reconstructed from the smaller structures that formed along the way. We propose to simulate universes in which the final linear clustering agrees while the growth of fluctuations takes place at different epochs. We will measure which changes in growth leave a detectable signature in the nonlinear matter spectrum and which become visible only when the arrangement of matter in triangles is included. By testing these distinctions across independent simulations and through a model of galaxy observations, we aim to identify the periods of cosmic growth that present structure can constrain and the combinations of earlier changes that remain observationally indistinguishable.

## Core pillars

1. **Different paths to the same linear structure.** Vary the expansion history in broad intervals of scale factor within a physically specified model family. Match the linear spectrum in common physical units at the target epoch. Pair initial phases to reduce sample variance. Where feasible, also match the instantaneous expansion and growth rates to isolate earlier evolution.
2. **Observable combinations of growth.** Estimate how binned nonlinear power changes along the allowed directions in history space. Weight these responses by the measurement covariance and quantify their size relative to an explicit norm on histories. Test the leading combinations on finite changes, including pairs selected to cancel their power-spectrum response.
3. **Information beyond pairs.** Add the bispectrum, which measures correlations among triangles of Fourier modes. Account for its covariance with power. Compare the gain against extending the power spectrum over more scales at the same survey volume and against an existing integrated growth correction.

## Research and writing plan

- [ ] Reproduce the evolution-mapping reference calculation. Fix the redshift, physical scale range, matter content and admissible changes in the background. Check the linear match numerically with an independent calculation before evolving particles.
- [ ] Audit public simulation products for volume, phases, parameter coverage and summary conventions. Use Quijote for estimator and covariance checks. Generate dedicated matched simulations where the archive lacks the required histories.
- [ ] Estimate covariance with independent realisations. Use common phases for response differences only. Hold out entire initial seeds and expansion histories. Check numerical convergence with box size, mass resolution, initial redshift and time stepping.
- [ ] Compare a growth-amplitude baseline, a history-corrected emulator and joint inference from power and bispectrum. Repeat the analysis after varying the history basis, prior width and noise model. Distinguish local sensitivity from unique global reconstruction.
- [ ] Test whether the extra information survives plausible galaxy bias, redshift distortions, baryonic effects and survey geometry. If it disappears, bound the recoverable combinations for the specified precision and report the dominant degeneracy.
- [ ] Show different paths ending at the same linear spectrum, the combinations resolved by each statistic and an independent recovery test. Archive cosmologies, seeds, matching residuals, covariance estimates and simulation settings.

## Related papers

- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) motivates testing the full set of histories compatible with a finite collection of measurements.
- [GTT-APP-011 · Spatial memory beyond pair correlations at the deconfinement transition](../APP-011-lattice-confinement/) asks what spatial predictions require information beyond pair correlations. Here the unknown is a time-dependent history of growth.
- [GTT-APP-015 · Testing emergent spacetime through directional dispersion of gamma rays](../APP-015-emergent-spacetime-tests/) concerns propagation through spacetime. The present study assumes a background model and tests how that background influences structure formation.

## Source passages

- [Grand Tensor monograph, target calibration and missing measurements](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L5237-L5291). Apply the null-space comparison to local responses of the observables and test finite alternatives explicitly.
- [Evolution mapping for nonlinear clustering](https://academic.oup.com/mnras/article/514/4/5673/6609938) and [the Aletheia emulator](https://arxiv.org/abs/2511.13826) provide forward models and the benchmark for residual growth dependence.
- [Quijote simulation paper](https://arxiv.org/abs/1909.05273) and [data documentation](https://quijote-simulations.readthedocs.io/en/latest/) describe the simulation ensembles and available summary statistics.
