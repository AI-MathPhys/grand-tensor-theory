# Temporal memory and the information required for optimal quantum error correction

[All papers](../../README.md) · [APP](../README.md) · [Publications and manuscripts](../../../README.md#publications-and-manuscripts) · [Registry](../../../registry.json) · [Publication guide](../../../PUBLICATION_GUIDE.md#human-verification)

**GTT-APP-002** · Related areas [QIN](../../QIN-quantum-information/), [REN](../../REN-renewal-dynamics/), [OPR](../../OPR-operational-reconstruction/)

**Aurélien Pélissier** · [Zenodo 10.5281/zenodo.25613977](https://doi.org/10.5281/zenodo.25613977) · [alphaXiv](https://www.alphaxiv.org/abs/2701.temporal-memory-quantum-error-correction) · 24 Dec 2026 · [Companion repository](https://github.com/AI-MathPhys/renewal-qec)

**Authorship** Human · **Publication** Preprint on Zenodo and alphaXiv · **Verification** Human-verified and finalized preprint (with zero-`sorry` Lean 4.30.0 formalization and open Python package `renewal-qec`).

## Scope

How much temporal fault history must a quantum error-correcting decoder model, and how much calibration information is actually needed to reach near-optimal logical recovery? Applying renewal theory and operational decision-oriented calibration to superconducting quantum processor syndrome archives (IBM, Google, and Rigetti), this paper establishes sharp regimes separating exponential logical-error penalties of Markovian decoding from finite-horizon calibration sufficiency.

## Abstract

Quantum error correction relies on noise calibration, yet short windows of syndrome data can hide correlations that determine the optimal correction. We show that near-optimal recovery can require modeling temporal correlations without precisely estimating their strength. Under renewal noise, where faults recur after independent, identically distributed waiting times, spatial redundancy reveals more about recurrence as codes grow. At and above a critical recurrence probability, a single decoder approaches optimal recovery uniformly, while ignoring temporal memory can increase logical error by an exponential factor. Below this cutoff, we identify a regime where two additional syndrome records recover the optimal error exponent, yet closing the relative error gap requires a growing number of records. These findings motivate decision-oriented calibration, which prioritizes resolving uncertainties that affect logical recovery. Applying this principle to IBM records, we preserve most of the overall reduction in logical error by retaining only one-fifth of the candidate temporal correlations, achieving lower mean logical error than probability-based selection at the same budget.

## Preprint, data, and code

| Purpose | Resource | Details |
| --- | --- | --- |
| Cite the preprint | [Zenodo record 25613977](https://doi.org/10.5281/zenodo.25613977) · [alphaXiv](https://www.alphaxiv.org/abs/2701.temporal-memory-quantum-error-correction) · [Citation](CITATION.cff) | Preprint v2 (6 main + 15 supplementary figures), 24 Dec 2026 |
| Download PDF | [Preprint PDF on Zenodo](https://zenodo.org/records/25613977/files/Pelissier_Temporal_memory_and_the_information_required_for_optimal_quantum_error_correction.pdf) | Hosted on Zenodo |
| Dataset | [Zenodo dataset 10.5281/zenodo.25617003](https://doi.org/10.5281/zenodo.25617003) | Multi-vendor QEC benchmark records |
| Code, PyPI, and Lean 4 | [AI-MathPhys/renewal-qec](https://github.com/AI-MathPhys/renewal-qec) · [PyPI `renewal-qec`](https://pypi.org/project/renewal-qec/) | Reproducibility suite, Python library v2.0.1, and zero-`sorry` [Lean 4 formalization](https://github.com/AI-MathPhys/renewal-qec/tree/main/lean) |

## Review and formalization

The manuscript is finalized and human-reviewed by the sole author, accompanied by a zero-`sorry` Lean 4.30.0 formalization and automated Python test suite in the companion repository. This status does not imply journal peer review.

**Target journal** *PRX Quantum* (prospective).

## Related projects

- [GTT-APP-006 · Temporal memory, complexity thresholds, and asymptotic scaling for quantum error correction under shared environmental disturbances](../APP-006-environmental-memory-qec/) — spatially shared environmental bursts, state-complexity lower bounds, blind safe online hedging, and Google Willow $d=29$ replays.
- [GTT-QIN-001 · Optimal reset times and the quadratic cost of quantum memory](../../QIN-quantum-information/QIN-001-causal-quantum-stopping/)
- [GTT-QIN-006 · Identifiability of Hidden Quantum Renewal Instruments](../../QIN-quantum-information/QIN-006-hidden-renewal-instruments/)
- [GTT-QIN-008 · Complex quantum theory from relational renewal under physical turnover](../../QIN-quantum-information/QIN-008-relational-renewal-complex-qm/)
- [GTT-REN-001 · Detecting marked renewal from consecutive waiting times](../../REN-renewal-dynamics/REN-001-two-gap-renewal/)
