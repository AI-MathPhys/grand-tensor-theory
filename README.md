# The Grand Tensor

*Operational Foundations and the Emergence of Physical Structure*

What can the statistics of an experiment tell us about the physical system that produced them? Two histories are operationally equivalent when every admissible intervention gives the same conditional predictions for their futures. The Grand Tensor programme studies what this equivalence determines about memory, interactions and time, and what additional structure a physical realization requires.

A long-term goal is to establish whether a single elementary interaction law can give rise to the Grand Tensor spontaneously. This remains an open research question.

The [paper registry](registry.json) maps the original 43 proposal IDs and four preprint letters to their current IDs and folders. The [naming guide](PUBLICATION_GUIDE.md#paper-identifiers) explains how to add papers.

## Publication guide

The [publication guide](PUBLICATION_GUIDE.md) covers research, attribution, scientific review, Lean coverage and release on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track). The [templates](templates/) specify the files and disclosures for each manuscript. The [one-page example](templates/ai-paper/preview.pdf) shows how to credit several models for a task. For each version, the orchestrator should generate this record from the work and checks it actually performed.

## Human-verified papers

The [human-verified collection](Human-verified-papers/) begins with four HAL preprints by Aurélien Pélissier. Each folder preserves the version on HAL separately from the editable working manuscript and links the corresponding formalization record. Human verification here is a project designation. It does not imply journal peer review.

| ID (alias) | Preprint | HAL record | Deposited PDF |
| --- | --- | --- | --- |
| GTT-FND-003 (D) | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](Human-verified-papers/FND-003-action-multiplicity-duality/) | [hal-05755429v1](https://hal.science/hal-05755429v1) | [PDF](Human-verified-papers/FND-003-action-multiplicity-duality/hal/hal-05755429v1.pdf) |
| GTT-FND-004 (V) | [Variational Closure of Finite Einstein-Standard-Model Actions](Human-verified-papers/FND-004-variational-closure-einstein-sm/) | [hal-05755431v1](https://hal.science/hal-05755431v1) | [PDF](Human-verified-papers/FND-004-variational-closure-einstein-sm/hal/hal-05755431v1.pdf) |
| GTT-FND-001 (P) | [From Predictive Dynamics to Spectral Geometry](Human-verified-papers/FND-001-predictive-spectral-geometry/) | [hal-05752672v1](https://hal.science/hal-05752672v1) | [PDF](Human-verified-papers/FND-001-predictive-spectral-geometry/hal/hal-05752672v1.pdf) |
| GTT-FND-002 (L) | [Renewal Geometry and the Emergence of Lorentzian Spacetime](Human-verified-papers/FND-002-emergent-spacetime/) | [hal-05744772v2](https://hal.science/hal-05744772v2) | [PDF](Human-verified-papers/FND-002-emergent-spacetime/hal/hal-05744772v2.pdf) |

## AI papers

### [Grand Tensor Research Programme](AI-papers/README.md)

*Independent Studies in Mathematical Physics and Quantum Information*

The [43 projects](AI-papers/README.md#research-areas) are grouped into nine research areas. Each has a permanent ID, an individual plan and a [publication status](AI-papers/README.md#publication-status).

| Part | Research areas | Projects |
| --- | --- | ---: |
| **A. Microscopic Foundations** | [I. Interactions](AI-papers/README.md#i-microscopic-interactions-and-emergent-quantum-dynamics) · [II. Quantum control](AI-papers/README.md#ii-quantum-control-symmetry-and-reference-frames) · [III. Memory](AI-papers/README.md#iii-quantum-memory-measurement-and-information) | 13 |
| **B. Renewal and Physical Organization** | [IV. Renewal theory](AI-papers/README.md#iv-renewal-theory-and-stochastic-dynamics) · [V. Physical selection](AI-papers/README.md#v-self-organization-robustness-and-physical-selection) | 10 |
| **C. Gauge Fields, Geometry and Continuum Physics** | [VI. Lattice gauge theory](AI-papers/README.md#vi-lattice-gauge-theory-and-renormalization) · [VII. Spectra](AI-papers/README.md#vii-spectral-theory-and-the-mass-gap) · [VIII. Geometry and matter](AI-papers/README.md#viii-emergent-geometry-matter-and-continuum-limits) | 16 |
| **D. Mathematical Structures and Arithmetic** | [IX. Arithmetic reconstruction](AI-papers/README.md#ix-symplectic-dynamics-and-arithmetic-reconstruction) | 4 |

[Grand Tensor AI](AI-papers/README.md) is the research agent identity for autonomous papers produced with [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). See each project folder for the available manuscript, authorship disclosures, reviews and verification materials. The [folder guide](PUBLICATION_GUIDE.md#paper-folders) describes these records.

Read the [first manuscript, GTT-QIN-001](AI-papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/) or explore the [shared tests for autonomous dynamics](AI-papers/README.md#shared-tests). Journal choices indicate possible destinations.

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
