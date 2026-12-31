# Verification record for GTT-QIN-001

The source `earlier/storage/paper/main.tex` is in the [review inputs](../../../review-inputs.zip). Extract it before running the typesetting commands.

The paper contains informal mathematical proofs. No proof assistant ran and no claim has human verification. The demonstrations below check finite arithmetic and typesetting. They do not verify the universal quantification over detectors, the purification argument, the existence of a measurable refinement or the persistence theorem.

## Exact arithmetic

From this paper's directory, use Python 3.13.12 or a compatible Python 3 with assertions enabled. The script uses only the standard library.

~~~sh
python verification/check.py
~~~

Expected output

~~~text
PASS  sector bounds, deficit and peak constants (5 dimensions)
PASS  binomial envelope, window mass and increment (6 windows)
PASS  qubit reset at 1/16 and partial transpose witness -169/112
~~~

The first group samples dimensions 131072, 139263, 139264, 1000000 and 1000000000. They include both sides of a change of the floor in Definition 3.2. For each size the script checks the scalar sector estimates in Proposition 3.3 and the constants used in Section 4 at three choices of the channel parameter. It does not allocate a channel matrix of that dimension.

The second group uses collision probabilities 1/25, 1/100 and 1/250, with observation separations 1, 4 and 7 respectively. At both ends of the window in Lemma 5.4 it compares the survival formula with the sum of the increments, checks the minimum graph mass and bounds the increment. The one-jump lower bound is checked with a frozen length of zero. These finite examples cannot exhibit the long intervals in Theorem 5.6.

The final group forms the two-emission word matrix in the input-first convention. It checks the Choi identity by rational matrix multiplication, positivity of the effect and its complement at probability 1/16, and the expectation on the symmetric single-excitation vector after partial transposition. This is the introductory comparison in which one deadline already requires coherent storage.

## Build and inspect the paper

From the paper directory, run the following commands with pdfLaTeX. The recorded build used pdfTeX 1.40.28 from MiKTeX 25.12 and Poppler for page rendering. The source includes the diagrams and references.

~~~sh
cd paper
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex
pdfinfo main.pdf
pdftoppm -png -scale-to 1150 main.pdf page
~~~

Check for unresolved citations, missing references, overfull boxes and clipping. The delivered PDF hash identifies the file in this repository. Local builds may differ at the byte level because of timestamps, package versions and PDF metadata.

## Source and review coverage

- [Prior theorem and readable-outcome restriction in V158](https://github.com/AI-MathPhys/grand-tensor-theory/blob/f2ab706a7641ff8b1d16999abb4f03c902c10122/draft_notes/Grand_Tensor_Monograph_V158.tex#L116238-L116444)
- [Scientific findings](https://github.com/AI-MathPhys/grand-tensor-theory/blob/f2ab706a7641ff8b1d16999abb4f03c902c10122/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review/report.md) and [responses](https://github.com/AI-MathPhys/grand-tensor-theory/blob/f2ab706a7641ff8b1d16999abb4f03c902c10122/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review/responses.md)
- [Anonymized aggregate run statistics](https://github.com/AI-MathPhys/grand-tensor-theory/blob/f2ab706a7641ff8b1d16999abb4f03c902c10122/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review/run.md) and [artifact checksums](https://github.com/AI-MathPhys/grand-tensor-theory/blob/f2ab706a7641ff8b1d16999abb4f03c902c10122/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/provenance.json)

The reviewers saw the structured paper with mathematical statements, proofs and registered references. Visual checks used separately rendered pages. A returned automated vote cannot establish novelty beyond the sources compared or replace independent mathematical review.
