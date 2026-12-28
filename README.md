# The Grand Tensor

*Operational Foundations and the Emergence of Physical Structure*

What can the statistics of an experiment tell us about the physical system that produced them? Two histories are operationally equivalent when every admissible intervention gives the same conditional predictions for their futures. The Grand Tensor programme studies what this equivalence determines about memory, interactions and time, and what additional structure a physical realization requires.

A long-term goal is to establish whether a single elementary interaction law can give rise to the Grand Tensor spontaneously. This remains an open research question.

## Paper projects

The [AI-papers index](AI-papers/README.md) lists the **33 proposed papers** in research order and links the **four existing preprints**. Each proposal has a permanent ID and a folder with its working title, proposed abstract, scope, target journal, research checklist and links to related papers and source passages.

Start with [01 · Optimal stopping for quantum channels](AI-papers/01-causal-quantum-stopping/) and [02 · Low-temperature SU(3) covariance](AI-papers/02-su3-covariance/). Priorities can change without renumbering the proposals. Some projects may become examples or sections of a related paper.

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

## From a research question to a preprint

We plan to generate papers autonomously using the research, writing and review skills under development in [AI-MathPhys/paper-writer-orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). Each project starts from a specific question in the programme.

1. **Identify the contribution.** Select the proposal by ID. Supply its research question and relevant sources to the orchestrator. For Grand Tensor projects, use `--grand-tensor` with the path to the V158 LaTeX file and record the repository commit.
2. **Test the claim.** Separate existing proofs from conjectures. Investigate the remaining question, check counterexamples and record the assumptions under which the result holds.
3. **Write and review.** Have the agents draft a self-contained paper, independently check its arguments and revise it in light of the review. A failed proof attempt can narrow the claim or change the direction of the project.
4. **Publish progressively.** As individual manuscripts are completed and checked, we plan to publish them on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track). Record each public link and revision against its proposal ID so readers can follow the work across releases.

The journal suggestions describe possible destinations for individual papers. We will track public versions in the corresponding project README while keeping working drafts private. The orchestration software lives in its own repository.

## Building the monograph and publication programme

With a full TeX Live installation and latexmk, run from the repository root

```sh
cd draft_notes
latexmk -pdf Grand_Tensor_Monograph_V158.tex
latexmk -pdf Publication_Programme.tex
```
