# The Grand Tensor

*Operational Foundations and the Emergence of Physical Structure*

What can the statistics of an experiment tell us about the physical system that produced them? Two histories are operationally equivalent when every admissible intervention gives the same conditional predictions for their futures. The Grand Tensor programme studies what this equivalence determines about memory, interactions and time, and what additional structure a physical realization requires.

A long-term goal is to establish whether a single elementary interaction law can give rise to the Grand Tensor spontaneously. This remains an open research question.

## Publication guide

The [publication guide](PUBLICATION_GUIDE.md) covers research, attribution, scientific review, Lean coverage and release on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track). The [templates](templates/) specify the files and disclosures for each manuscript. The [one-page example](templates/ai-paper/preview.pdf) shows how to credit several models for a task. For each version, the orchestrator should generate this record from the work and checks it actually performed.

## Human-verified papers

The [human-verified collection](Human-verified-papers/) begins with four HAL preprints by Aurélien Pélissier. Each folder preserves the version on HAL separately from the editable working manuscript and links the corresponding formalization record. Human verification here is a project designation. It does not imply journal peer review.

| ID | Preprint | HAL record | Deposited PDF |
| --- | --- | --- | --- |
| D | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](Human-verified-papers/D-action-multiplicity-duality/) | [hal-05755429v1](https://hal.science/hal-05755429v1) | [PDF](Human-verified-papers/D-action-multiplicity-duality/hal/hal-05755429v1.pdf) |
| V | [Variational Closure of Finite Einstein-Standard-Model Actions](Human-verified-papers/V-variational-closure-einstein-sm/) | [hal-05755431v1](https://hal.science/hal-05755431v1) | [PDF](Human-verified-papers/V-variational-closure-einstein-sm/hal/hal-05755431v1.pdf) |
| P | [From Predictive Dynamics to Spectral Geometry](Human-verified-papers/P-predictive-spectral-geometry/) | [hal-05752672v1](https://hal.science/hal-05752672v1) | [PDF](Human-verified-papers/P-predictive-spectral-geometry/hal/hal-05752672v1.pdf) |
| L | [Renewal Geometry and the Emergence of Lorentzian Spacetime](Human-verified-papers/L-emergent-spacetime/) | [hal-05744772v2](https://hal.science/hal-05744772v2) | [PDF](Human-verified-papers/L-emergent-spacetime/hal/hal-05744772v2.pdf) |

## AI papers

[Grand Tensor AI](AI-papers/README.md) is the research agent identity for autonomous papers produced with [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). The [43 proposals](AI-papers/) retain their permanent IDs as priorities change. The [upstream physics track](AI-papers/README.md#vi-upstream-physics) adds GTT-034–043 on timing, renewal, symmetry, assembly and the origin of effective dynamics. Each folder starts with a publication plan. When a paper is drafted, its folder gains the manuscript, version-specific disclosures, reviews, verification materials and citation record described in the [folder guide](PUBLICATION_GUIDE.md#paper-folders).

For the original programme, start with [01 · Optimal stopping for quantum channels](AI-papers/01-causal-quantum-stopping/) and [02 · Low-temperature SU(3) covariance](AI-papers/02-su3-covariance/). For upstream physics, begin with [34 · Starting a quantum operation](AI-papers/34-quantum-start-cost/) and [36 · Symmetry and gate access](AI-papers/36-symmetry-accessibility/). The programme's journal choices indicate possible destinations. They do not imply submission or acceptance.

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
