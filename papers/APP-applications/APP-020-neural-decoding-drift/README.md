# The limits of stable neural decoding under representational drift

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-020** · [Collective Memory](../../MEM-collective-memory/) · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Neuroscience* | *Nature Communications* |

**First objective.** Determine when an unlabelled neural recording leaves two equally plausible interpretations of movement, and find the smallest set of labelled movements that resolves the ambiguity.

## Scope

A decoder trained on one day may fail later because the recorded units change, the population code drifts or the subject performs the task differently. These mechanisms can produce similar changes in recorded signals. We will first establish an ambiguity in a controlled model, then test whether it predicts failures in archived motor recordings. The empirical outcome is offline reconstruction of movement. Inferring changes in the underlying neurons requires independent evidence of their identity across days.

## Proposed abstract

A brain–computer interface must preserve the meaning of neural activity as the signals available to it change. Aligning patterns of activity across days can keep a decoder useful without repeated training, yet two alignments may reproduce the same neural dynamics while assigning different movements to them. We propose to identify the circumstances in which this ambiguity arises and the observations needed to resolve it. Using recordings of motor activity across sessions, we will test whether disagreement among plausible alignments predicts when an otherwise stable decoder will fail. We will then compare the value of observing a few selected movements with that of collecting a longer unlabelled recording. If the remaining ambiguity can be measured from the data available to a decoder, it could provide a principled basis for deciding when recalibration is necessary and which movements would make it most informative.

## Core pillars

1. **A symmetry with behavioural consequences.** Construct a latent movement process whose full time series is invariant under a rotation or reflection that changes the decoded movement. Characterise which transformations remain possible after observing a specified task sequence. Ambiguity matters only when it changes a prediction of interest.
2. **A warning from unlabelled activity.** Retain alignments that fit withheld neural observations within a tolerance fixed on development sessions. Measure how far their movement predictions disagree. Evaluate whether that disagreement forecasts error beyond changes in firing rates, signal quality or neural reconstruction loss.
3. **A minimal recalibration experiment.** In the controlled model, determine which labelled directions remove the remaining symmetries and how noise changes the answer. In recorded sessions, request labels for early trials selected by predicted disagreement and compare with random selection, balanced coverage and ordinary supervised recalibration.

## Research and writing plan

- [ ] Establish a lower bound on decoding error for two transformations with indistinguishable unlabelled observations. Test an asymmetric task distribution that removes the ambiguity, and distinguish exact symmetry from insufficient sample size.
- [ ] Audit recording dates, tasks, behavioural timestamps and preprocessing. Use the two released NoMAD sessions for reproduction and the longitudinal finger-movement archive for testing drift over time. Keep channel identity distinct from verified neuron identity.
- [ ] Train a reference decoder on an early session. Compare a frozen decoder, static alignment, alignment using latent dynamics and supervised retraining. Match the amount of neural data and behavioural supervision available at each decision.
- [ ] Hold out later sessions chronologically. Restrict label selection to currently available inputs and reserve subsequent trials for evaluation. Report movement error, calibration burden and failures missed by the warning rule with uncertainty across days and subjects where available.
- [ ] Compare natural changes with simulated channel loss, rotations and changes in movement frequency. If the ambiguity predicts failure only under imposed transformations, restrict the conclusion to the controlled model. Avoid extrapolating a single animal’s results to a population.
- [ ] Illustrate two alignments with the same neural fit and opposite predictions, then show the error warning and the benefit of selected trials over time. Archive splits, preprocessing, alignment criteria and offline replay code.

## Related papers

- [GTT-MEM-004 · Preserving information under changing reference frames](../../MEM-collective-memory/MEM-004-changing-reference-frames/) motivates identifying which reference information fixes the meaning of a record.
- [GTT-MEM-005 · Autonomous self-calibration under internal drift](../../MEM-collective-memory/MEM-005-autonomous-self-calibration/) treats the allocation of memory to self-calibration. Here the scarce resource is behavioural supervision.
- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) motivates measuring ambiguity across all alignments compatible with an observation.
- [GTT-APP-005 · Operational identifiability limits of self-models and conscious states](../APP-005-operational-self-identifiability/) studies self-models and conscious states. The observable in this project is measured movement.

## Source passages

- [Grand Tensor monograph, calibration rank](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L5237-L5291). Compare the linear measurement count with the number of movements needed to resolve a nonlinear symmetry.
- [Karpowicz and colleagues on stabilising neural interfaces through latent dynamics](https://www.nature.com/articles/s41467-025-59652-y) and the [associated Dryad recordings](https://doi.org/10.5061/dryad.q83bk3jtp) provide the main methodological comparison.
- [Longitudinal finger-movement recordings on DANDI](https://dandiarchive.org/dandiset/001201) provide an independent test of performance across sessions.
