# Verifying GTT-QIN-001 v4

From the paper directory run the following commands with Python 3.10 or later.

~~~sh
python verification/verify.py
python research-archive/verify.py
~~~

The four original technical checks and coverage matrix apply to [the audited LaTeX](../research-archive/v4/technical-audit.tex). The current disclosure adds the target journal and referee assignments. The verifier compares the scientific text and bibliography exactly, checks the separate [referee reports](../review/referees.json) and preserves their recommendations. Passing these checks does not resolve any objections.

The first checks the reviewed scientific text, file checksums, round fingerprints, model coverage, claim labels and submission abstract. It runs [check.py](check.py) with rational arithmetic and upper bounds on square roots. The second checks the original 20-round archive and its historical v2 selection. The historical count of seven refers only to v2.

Rebuild by running the following commands in the paper directory.

~~~sh
cd paper
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
~~~

The figures and references are embedded. The checked build has 39 pages. For the review PDF run pdfLaTeX twice on report.tex inside review. PDF timestamps can vary. Git text hashes use UTF-8 with normalized LF line endings.

## Scope of the checks

The calculation uses the interval from 1/8704 to 1/8192 for the ratio of the input sector dimension to the system dimension. It checks positivity margins, the two-state example, the peak interval at m = 32, the separate small-increment bounds and both measurement score implications. The tolerance thresholds concern population expectations. No outcome data, confidence intervals or laboratory tests were generated.

The checks also cover the private rejection interval, the tolerance in the small-increment example and numerical margins in the calendar argument. The coverage audit verifies the 80 decision keys and inclusion excerpts. The spectral appendix uses an analytic limiting argument. No script verifies the operator inequalities, existence of a measurable refinement, infinite implementation or novelty. All mathematical proofs remain informal. [Claims](claims.json) contains the labelled statements and proof blocks. The surrounding notation and observations in [the LaTeX](../paper/main.tex) form part of their context.
