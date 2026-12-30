# The Grand Tensor

*Operational Foundations and the Emergence of Physical Structure*

What can the statistics of an experiment tell us about the physical system that produced them? Two histories are operationally equivalent when every admissible intervention gives the same conditional predictions for their futures. The Grand Tensor programme studies what this equivalence determines about memory, interactions and time, and what additional structure a physical realization requires.

A long-term goal is to establish whether a single elementary interaction law can give rise to the Grand Tensor spontaneously. This remains an open research question.

Browse [47 papers in nine scientific areas](papers/), the [AI project index](AI-papers/) or the [human-verified versions](Human-verified-papers/). The [registry](registry.json) resolves the original proposal IDs, preprint letters and former FND identifiers. The [naming guide](PUBLICATION_GUIDE.md#paper-identifiers) explains how to add papers.

## Publication guide

The [publication guide](PUBLICATION_GUIDE.md) covers research, attribution, scientific review, Lean coverage and release on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track). The [templates](templates/) specify the files and disclosures for each manuscript. The [one-page example](templates/ai-paper/preview.pdf) shows how to credit several models for a task. For each version, the orchestrator should generate this record from the work and checks it actually performed.

## Papers by research area

### [Grand Tensor Research Programme](papers/README.md)

*Independent Studies in Mathematical Physics and Quantum Information*

The [47 projects](papers/README.md#research-areas) share one classification. The primary research area determines where to find a paper. Authorship, verification and [publication status](papers/README.md#publication-status) are recorded separately.

| Part | Research areas | Projects |
| --- | --- | ---: |
| **A. Microscopic Foundations** | [I. Interactions](papers/README.md#i-microscopic-interactions-and-emergent-quantum-dynamics) · [II. Quantum control](papers/README.md#ii-quantum-control-symmetry-and-reference-frames) · [III. Memory](papers/README.md#iii-quantum-memory-measurement-and-information) | 13 |
| **B. Renewal and Physical Organization** | [IV. Renewal theory](papers/README.md#iv-renewal-theory-and-stochastic-dynamics) · [V. Physical selection](papers/README.md#v-self-organization-robustness-and-physical-selection) | 10 |
| **C. Gauge Fields, Geometry and Continuum Physics** | [VI. Lattice gauge theory](papers/README.md#vi-lattice-gauge-theory-and-renormalization) · [VII. Spectra](papers/README.md#vii-spectral-theory-and-the-mass-gap) · [VIII. Geometry and matter](papers/README.md#viii-emergent-geometry-matter-and-continuum-limits) | 20 |
| **D. Mathematical Structures and Arithmetic** | [IX. Arithmetic reconstruction](papers/README.md#ix-symplectic-dynamics-and-arithmetic-reconstruction) | 4 |

[Grand Tensor AI](papers/README.md) is the research agent identity for autonomous papers produced with [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). See each project folder for the available manuscript, authorship disclosures, reviews and verification materials. The [folder guide](PUBLICATION_GUIDE.md#paper-folders) describes these records.

Read the [first AI manuscript, GTT-QIN-001](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/) or explore the [shared tests for autonomous dynamics](papers/README.md#shared-tests). Journal choices indicate possible destinations.

## Human-verified papers

The [human-verified collection](Human-verified-papers/) begins with four HAL preprints by Aurélien Pélissier. Each folder preserves the version on HAL separately from the editable working manuscript and links the corresponding formalization record. Human verification here is a project designation. It does not imply journal peer review.

| ID | Historical aliases | Preprint | HAL version | Deposit |
| --- | --- | --- | --- | --- |
| GTT-SPC-006 | P, GTT-FND-001 | [From Predictive Dynamics to Spectral Geometry](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) | [hal-05752672v1](https://hal.science/hal-05752672v1) | [PDF](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/hal/hal-05752672v1.pdf) |
| GTT-GEO-008 | L, GTT-FND-002 | [Renewal Geometry and the Emergence of Lorentzian Spacetime](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/) | [hal-05744772v2](https://hal.science/hal-05744772v2) | [PDF](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/hal/hal-05744772v2.pdf) |
| GTT-GEO-009 | D, GTT-FND-003 | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) | [hal-05755429v1](https://hal.science/hal-05755429v1) | [PDF](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/hal/hal-05755429v1.pdf) |
| GTT-GEO-010 | V, GTT-FND-004 | [Variational Closure of Finite Einstein-Standard-Model Actions](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/) | [hal-05755431v1](https://hal.science/hal-05755431v1) | [PDF](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/hal/hal-05755431v1.pdf) |

## Working documents

This private repository holds the mathematical source material and the publication plan for AI-MathPhys.

| Document | LaTeX | PDF |
| --- | --- | --- |
| G · The Grand Tensor, V158 | [Source](draft_notes/Grand_Tensor_Monograph_V158.tex) | [Monograph](draft_notes/Grand_Tensor_Monograph_V158.pdf) |
| Publication programme | [Source](draft_notes/Publication_Programme.tex) | [Research plan](draft_notes/Publication_Programme.pdf) |
| Y · Renewal Yang–Mills Theory, V19 | [Source](draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex) | — |
| S · Renewal Standard Model–Einstein Continuum Emergence, V17 | [Source](draft_notes/SM_Einstein_Continuum_Monograph_V17.tex) | — |
| A · Finite Recognition and Obstructions for Arithmetic–Wilson Correspondences | [Source](draft_notes/Arithmetic_Wilson_Monograph.tex) | — |
| The temporal organization of interactions shapes collective order and memory, V3 | [Source](draft_notes/Collective_Emergence_and_Memory_V3.tex) | — |

The original programme uses the earlier name *Renewal Geometry*. Its **G** line numbers refer to V157. The individual paper plans point to V158 and include LaTeX labels so readers can locate results even when line numbers change. The collective memory manuscript provides additional examples for the renewal and information projects. Its external figures are not included in this source collection.

## Building the monograph and publication programme

With a full TeX Live installation and latexmk, run from the repository root

```sh
cd draft_notes
latexmk -pdf Grand_Tensor_Monograph_V158.tex
latexmk -pdf Publication_Programme.tex
```
