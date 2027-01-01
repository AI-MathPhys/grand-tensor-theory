# Verifying GTT-QIN-001

alphaXiv v4 lists Grand Tensor AI and Aurelien Pelissier in that order. The title page links to the description of their roles on page 41, where the review row links to the referee reports. The verifier checks the author order and version metadata, then reverses the changes to the byline, PDF metadata and disclosure to recover the exact source shared by v2 and v3. It also restores the [wording used for the literature and prose assessments](https://github.com/AI-MathPhys/grand-tensor-theory/blob/ee17ea8c635c58e6832b586be2f35e97b0486606/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.tex) and checks both historical source hashes.

The scientific referees read an earlier abstract, introduction and discussion. To verify their reports offline, the script reconstructs their input from the current scientific text, the original abstract in the publication record and the [two original sections](../review/referee-passages.json). It checks the result against the referee digest.

The introduction review identifies passages that introduce the field, describe the challenge, explain prior work, locate the remaining gap and first state the contribution. The script checks that each quoted passage occurs once, in order, and that the contribution heading falls between the gap and the new claim. Identifying the role of each passage remains an editorial judgment.

The [continuity review](../review/prose-review.json) covers the abstract, nine main sections, the introduction to the appendices and all four appendices. The verifier checks that each assessment quotes its assigned section, that no revision task remains in this review and that the manuscript digest matches. It checks the order of the disclosure and references and the page break before the appendix introduction. Scientific referee comments are tracked separately.

The final [introduction and discussion assessments](../review/literature-framing.json) are bound to the public source audit and the paper. The script verifies both bindings and checks each quotation against its assigned section. The [review history](../review/run.md) distinguishes the earlier section feedback from the final assessments.

The [public editions](references.json) list the scholarly identifier, open URL and SHA-256 of the PDF inspected for each citation. The [search record](searches.json) explains why the comparisons matter. The [coverage review](literature-audit.json) evaluates the closest results, foundations, adjacent work and recent literature. These targeted searches cannot establish priority. The offline checks below bind the recorded editions and links to this paper. They do not recheck network availability.

The two arguments attributed to Aurélien Pélissier appear in full in Section 2. The comparison with Sanz et al. separates a known characterization of primitive channels from the operational result on stopping. Eight [section checks](../review/literature-writing.json) cover the literature revision.

From this paper's directory, with Python 3.10 or later, run

~~~sh
python verification/verify.py
python research-archive/verify.py
~~~

The first command checks the UTF-8 source with LF endings and the distributed PDF byte checksums. It matches the scientific source, including the appendices, TikZ figures and bibliography, to both independent assessments. The author line and the provenance section were withheld from the referees. The script compares the 25 labelled results and their recorded proofs with [the claim list](claims.json), verifies 14 writing assignments and 15 subsequent writing checks, and checks the response record against all eleven comments on the prior manuscript and twenty comments on the two earlier drafts.

[Exact arithmetic checks](check.py) test the uniform numerical bounds in Theorem 5.2, the two timing deficits and the 0.694 estimate in Corollary 5.3. For Theorem 7.1 they check the enlarged score margin, population and terminal accuracy budgets, and the probability estimate above 0.0330. They also test the conditional tail in Theorem 5.1, the construction and return margins, and the first-cut charges and persistence thresholds of Theorem 8.6.

## Historical scope

The [technical checks](../review/votes.json) and 80 coverage decisions refer to [an earlier manuscript](../research-archive/review-inputs.zip). The [earlier reports](../review/prior-referees.json) apply to [their archived source](../research-archive/review-inputs.zip). The [prior manuscript release](https://github.com/AI-MathPhys/grand-tensor-theory/tree/5f6b94e408bde7bee7104e036fe83b4369e68892/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping) includes a later editorial revision. The second command checks all twenty rounds of research and the original selection.

## Rebuilding and limitations

Run pdfLaTeX three times with shell escape disabled in each of the paper and review directories on main.tex and report.tex respectively. Timestamps can change PDF checksums.

The checks establish consistency and numerical margins. They do not prove operator inequalities, measurable selection, infinite implementations, novelty or correctness of the mathematical arguments. The scores are population expectations. There are no laboratory data, human peer reviews or Lean proofs.
