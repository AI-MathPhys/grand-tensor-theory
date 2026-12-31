# Verification of GTT-QIN-001 v2

From this paper's directory, run the following with Python 3.10 or later. Neither check requires external packages or a network connection.

~~~sh
python verification/check.py
python verification/verify.py
~~~

The first command checks the rational inequalities in the construction and the final probability estimate. For the floor choice m = floor(d/8192) and d at least 131072, m is at least 16. Hence 8192 m ≤ d < 8192(m + 1) ≤ 8704 m. The interval calculation uses the resulting endpoints and rounds square roots upwards with integer arithmetic. No sampling, data files or random seeds enter the calculation.

The second command checks the release hashes, seven claim identifiers, references, provider votes, section decisions, author list and submission fields. It then runs the scalar checks. PDF hashes refer to the exact binary files. Text hashes use UTF-8 with LF line endings. The manifest in [provenance.json](../provenance.json) excludes itself. These checks detect mismatched artifacts. They cannot establish a theorem.

The [claim graph](claims.json) holds the formal statements and mathematical arguments. The [article](article.json) records the text, insertion points and diagrams. The [references](references.json) identify the sources used. The scientific portion and bibliography of the final TeX were compared with the source used for the last review. The final export adds the completed disclosure and verification information.

For a local typesetting check, copy [main.tex](../paper/main.tex) into an empty directory and run `pdflatex -no-shell-escape -halt-on-error main.tex` there three times. The diagrams and bibliography are embedded. A different LaTeX distribution or compilation date may change the PDF bytes.

The analysis assumes a full emission at each step and excludes feedback to the system. The scalar checks leave the operator estimates, measurable refinement and physical implementation of the detector to mathematical review. There is no Lean proof or independent human verification.
