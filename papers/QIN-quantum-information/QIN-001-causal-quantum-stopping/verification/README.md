# Verifying GTT-QIN-001 v5

From the paper directory use Python 3.10 or later.

~~~sh
python verification/verify.py
python research-archive/verify.py
~~~

The first command checks the release checksums, attribution, report content, the 23 labelled statements, their recorded proofs, responses to all twelve v4 comments and the submission abstract. The repository stores text checksums over UTF-8 with LF endings.

Editorial revision 1 replaces eight questions in the abstract, introduction, two headings, discussion and Appendix A. The verifier matches the [reviewed source](../research-archive/v5/reviewed.tex) to the two referee reports and checks that changes to the scientific text are confined to the passages containing those questions. The review disclosure identifies the copyedit separately. The [reviewed PDF](https://github.com/AI-MathPhys/grand-tensor-theory/blob/a6ef0812c00abf1763a0ff0927d0d168faee5aee/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf) and its original checksum remain available in the preceding commit.

The script also runs [exact arithmetic checks](check.py). For Theorem 8.6 these cover the error budget, the count of good starts, the three cost factors and the thresholds for a second cut. Examples on both sides of changes in the integer observation spacing test the rounding. The script checks the conditional tail after Theorem 6.1 and the two preparation margins in Theorem 4.3.

## Historical scope

The four technical assessments in [votes.json](../review/votes.json) and the 80 earlier coverage decisions apply to the [audited v4 text](../research-archive/v4/technical-audit.tex). The historical tests check those records against that text. The second command checks the 20-round research archive, including its earlier v2 selection. The [current reports](../review/report.md) apply to v5.

## Rebuilding

Run pdfLaTeX with shell escape disabled three times on main.tex inside paper and twice on report.tex inside review. Timestamps may change PDF checksums. Both sources are self-contained.

## Limits

These checks do not establish the operator inequalities, measurable selections, infinite implementations, novelty or correctness of the proofs. No Lean verification or human peer review has been performed. The numerical scores concern population expectations. There are no laboratory data.
