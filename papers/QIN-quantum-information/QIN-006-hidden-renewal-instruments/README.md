# Identifiability of Hidden Quantum Renewal Instruments

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-006** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* | Priority 6 of 7 · Renewal study cohort | 12–24 person-weeks |

**First objective.** Find the least monitoring needed to recover the first-return operation.

## Scope

Determine the least monitoring needed to identify when a quantum renewal happens and what operation it performs on a client. Fix the available interventions, the visible output and the monitoring instrument. Distinguish detecting an event from verifying physical replacement.

## Proposed abstract

All visible interventions can agree even when hidden instruments assign entirely different waiting times to renewal. We will classify which aspects of the first-return instrument survive erasure, merging or misclassification of the records. We aim to reconstruct the identifiable operations with finite-data bounds that include missed returns, entangled inputs and a finite observation horizon. A prepared device with record-controlled replacement provides a test of the proposed criteria.

## Baseline ambiguity and reconstruction

Let $\Phi_b$ be completely positive branches summing to a trace-preserving channel. Assume no persistent hidden feedback beyond the modeled state. Summing over hidden labels at every step gives the same intervention statistics for any such decomposition with the same sum. In particular a reset $\mathcal R(\rho)=\mathrm{tr}(\rho)\omega$ can have branches $\lambda\mathcal R$ and $(1-\lambda)\mathcal R$. Its first event at $n$ has weight $\lambda(1-\lambda)^{n-1}$. Record erasure hides even the distinction between certain and absent renewal.

For a stationary fully resolved instrument with a no-event branch $\Phi_0$ and event labels $m$, the target maps obey

$$
F_{n,m}=\Phi_m\circ\Phi_0^{n-1},\quad S_N=\Phi_0^N,\qquad
\sum_{n=1}^N\sum_m F_{n,m}^*(I)+S_N^*(I)=I.
$$

With hidden persistent memory the formula holds on the enlarged state under the stated stationary model. Reduced visible maps may fail to compose. Reconstruct complete words directly in that case. Do not discard the survivor or divide out branch probabilities.

## Research plan

- [ ] Define observational equivalence by equality of all allowed multitime intervention probabilities. Begin with memoryless instruments, then allow a bounded private memory and a retained reference. Specify whether the allowed probes can disturb the scheduler.
- [ ] Let $D_{yb}$ be a calibrated column-stochastic reporting matrix. For full single-step process tomography, derive which linear branch sums lie in the row span of $D$. Prove necessity on an interior family by perturbing Choi matrices along a null vector while keeping the total channel fixed. Check boundary cases where positivity removes ambiguity.
- [ ] Determine when an occurrence bit suffices and when one must also resolve the score. Compare noisy monitors of equal alphabet size by their smallest relevant singular value. Construct a minimal separating panel or a pair no allowed monitor distinguishes.
- [ ] Estimate subnormalized Choi matrices with simultaneous uncertainty bounds. Propagate the reporting error to the flagged first-return instrument in diamond norm. Use a survivor bound to truncate the horizon and exhibit the deterioration as the return rate approaches zero.
- [ ] Challenge the proposed certificate with a reset that only reassigns a label, a real swap, and a partial exchange of an entangled input. Trace out the old client in one experiment and retain it in another. Specify the physical ports whose observation establishes a claim about material exchange.
- [ ] Compare complete passive logging with an invasive measurement that changes later interference. Release the smallest ambiguous pair, monitor matrices and reconstructed maps including all failures.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Checks the scalar reset refinements and the row-space distinction for one monitor. The example has no private feedback and supplies no bound on a physical device.

## What would justify a separate paper?

Seek a necessary and sufficient monitoring criterion with a finite-error extension, or a sharp resource separation between identifying times and identifying operations. The scalar thinning example alone is a baseline.

## Related papers and prior work

Compare [quantum recurrence of a subspace](https://math.berkeley.edu/~wilken/papers/Subspace_Recurrence_CMP.pdf) for monitored return amplitudes. [GTT-REN-001](../../REN-renewal-dynamics/REN-001-two-gap-renewal/) tests regeneration of observed gaps. [GTT-QIN-003](../QIN-003-heralded-source-tests/) certifies an announced branch. [GTT-MIC-006](../../MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) proposes a physical device. This paper asks what its external records can certify. [GTT-QIN-007](../QIN-007-predictive-screens/) instead asks how much quantum information survives compression.

## Cross-project validation

Retain every unresolved branch when reconstructing the first-return instrument. Use [GTT-QIN-007](../QIN-007-predictive-screens/) as a separate reference-access test, distinguishing ambiguity due to reported branches from incompleteness of the allowed predictive measurements.

## Source passages

A. Pélissier, *The Renewal Grand Tensor*, V013, lines 2097–2207 (`cth:store-scheduler-no-go` and `thm:marked-first-return`). Compare *Renewal Records and Apparent Wavefunction Collapse*, lines 148–226 and 357–398, for the distinction between a record sector and its implementation. *Bridge Geometry from Renewal Memory*, lines 1883–1902, separates recovery of one state from recovery on a code.

## Release history

Research proposal with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
