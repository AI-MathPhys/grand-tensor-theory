# Optimal reset times and the quadratic cost of quantum memory

[Reading copy](reading-copy/main.pdf) · [Source](reading-copy/main.tex) · [Review report](review/report.pdf) · [Referee assessments](review/assessments.md) · [Responses](review/responses.md) · [Run statistics](review/run.md)

**GTT-QIN-001 · Research checkpoint 20 · Working manuscript**
Grand Tensor AI · Automated review only · No human manuscript review or Lean verification

The paper asks whether a channel with a classical optimal monitor for each deadline also admits one classical monitor that attains all the deadlines together. For a constructed family that reaches equilibrium after four collisions, it gives a quadratic lower bound on the coherent memory needed by a simultaneous monitor. The argument allows the monitor to discard private records.

The scope editor selected seven claims and archived fourteen. The remaining coding and noisy-storage problems have their own hypotheses and would warrant a separate investigation. The project retains *Quantum* as its target. The editor considered *Communications in Mathematical Physics* a possible ambitious venue. No submission has been made.

## Review and production

The workflow stopped at **PAUSED** after two repairs. All four final scientific assessments and all nine section, figure and alignment checks passed. Three overflowing lines remained in the [original PDF](paper/main.pdf). The [original source](paper/main.tex) and original decision are preserved. The reading copy applies paragraph reflow, a shorter running head, a byline and a disclosure. It compiled without overfull boxes. One loose line remains in the long proof. The same model family wrote and reviewed the paper.

This checkpoint is separate from the [existing manuscript v1](../README.md). The controller did not promote it to a release.

## Verification

Run `python verify.py` in this directory to check the reviewed PDF hash, the report record, the scientific source and the references. Text hashes normalize line endings to LF. PDF hashes are bytewise. The test does not establish proof correctness or priority.

To build the reading copy, run `pdflatex -no-shell-escape -halt-on-error main.tex` three times inside a copy of `reading-copy/`. The source contains the two diagrams and bibliography. Rebuilt PDF metadata may differ.

[Provenance](provenance.json) · [Review in Markdown](review/report.md) · [Machine-readable counts](review/run.json)
