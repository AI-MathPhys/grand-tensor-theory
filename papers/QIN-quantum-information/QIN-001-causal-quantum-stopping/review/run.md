# Final consolidation and referee review

The automated recommendations were **Minor revision** from Claude Opus and **Accept** from GPT-6.3 Astra. The [independent reports](report.md) concern the same scientific source, including its complete bibliography. Both models contributed to earlier work. The reports are automated opinions. No human review or journal decision is recorded.

## Revising the argument

Separate Astra assignments reconsidered the introduction and discussion against the literature. The introduction now distinguishes the freedom to choose a detector from the cost of implementing a fixed strategy. The discussion returns to this distinction to explain why making an early public commitment limits the later decision. It distinguishes the specified test input from equilibrium and relates storage to the timing gain.

Opus reviewed the sections separately. The first reading requested an explicit description of the output bit and its partner before the symmetry argument, and a sharper account of the interval between the proven timing tolerances and an explicit classical policy. Both passages were revised. Later readings prompted a comparison of the two measurement protocols and a more precise statement of the clock assumptions. The updated [literature audit](../verification/literature-audit.json) and [two section assessments](literature-framing.json) cover the final source.

The [public editions](../verification/references.json) contain 26 journal or conference papers and five preprints. A comparison with Cope and Uola distinguishes the average dimension of one channel from the register costs of one causal detector over time. The [search record](../verification/searches.json) documents the scope of this comparison. These checks cannot establish priority.

The abstract now gives the clock regime and the gap between the bounding coefficients. Section 5 specifies the scope of the mass estimate. Section 8 explains the role of the input distribution, and Appendix C distinguishes the ideal survivor from the additional failure mass. All 25 labelled statements remain unchanged. The [earlier reports and response history](https://github.com/AI-MathPhys/grand-tensor-theory/tree/d75e3bc67f08519602ae3182bec42d1a5d39d97e/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review) apply to the previous manuscript.

## Remaining comments

Referee 1 requests a clearer interpretation of entanglement conditioned on classical histories, a more explicit account of the trusted dynamics assumption and a more detailed proof of Theorem 5.1. Referee 2 suggests two clarifications in Section 7 and Appendix C. These comments are preserved in the reports. The provenance page, withheld from both referees, already records that Pélissier supplied the arguments in Section 2 directly from his notes and that no separate publication is known.

## Earlier revision history

This revision addresses the [two earlier reports](prior-referees.json). The [responses](responses.md) record the mathematical changes and their limits. The study used the existing research archive and ran no new exploration.

### Section writing

Fourteen isolated assignments covered the revised abstract, Sections 1–9 and Appendices A–D. Each writer received its assigned text and local context. The [writing record](section-writing.json) preserves suggested wording and concerns before integration. The final manuscript incorporates editorial judgment, so suggestions can differ from the integrated text.

| Section | Model | Proposed edits | Elapsed seconds |
| --- | --- | ---: | ---: |
| abstract | gpt-6.3-astra | 1 | 19.6 |
| introduction | claude-opus-5-6 | 3 | 84.7 |
| section-2 | gpt-6.3-astra | 3 | 25.0 |
| section-3 | gpt-6.3-astra | 3 | 20.0 |
| section-4 | claude-opus-5-6 | 3 | 101.2 |
| section-5 | gpt-6.3-astra | 3 | 19.5 |
| section-6 | gpt-6.3-astra | 3 | 24.5 |
| section-7 | gpt-6.3-astra | 3 | 20.9 |
| section-8 | gpt-6.3-astra | 3 | 24.1 |
| discussion | claude-opus-5-6 | 3 | 44.4 |
| appendix-a | gpt-6.3-astra | 3 | 17.4 |
| appendix-b | claude-opus-5-6 | 3 | 48.0 |
| appendix-c | gpt-6.3-astra | 3 | 20.3 |
| appendix-d | gpt-6.3-astra | 3 | 18.9 |

These times are per call. Up to four assignments ran concurrently.

The [first manuscript](../research-archive/review-inputs.zip) received [two minor revision recommendations](revision-first-read.json). After these revisions, seven further [section writing checks](section-polish.json) covered the abstract, introduction, Sections 3, 5, 7 and 8, and Appendix C. A [second pair of reports](revision-second-read.json) on the [revised manuscript](../research-archive/review-inputs.zip) prompted [targeted writing checks](clarifications.json). The final two referee sessions began after these clarifications were incorporated.

### Independent reports for Quantum

Two fresh sessions evaluated the same [scientific source](../paper/main.tex), including figures, appendices and references. We withheld the author line, provenance, writing feedback and earlier decisions. Neither referee saw the other's report. Both model families contributed to manuscript preparation. These [automated assessments](report.md) are independent sessions, with no human peer review or journal decision.

[Structured reports](referees.json) · [Verification](../verification/README.md) · [previous review history](https://github.com/AI-MathPhys/grand-tensor-theory/tree/5f6b94e408bde7bee7104e036fe83b4369e68892/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review/run.md) · [technical assessments](assessments.md)

The historical timing data in run.json concern the earlier consolidation.

### Editorial notes after the final reports

These calculations address Referee 1's numerical suggestions. They are outside the reviewed manuscript. The [arithmetic checks](../verification/check.py) include them under `post_review`. Neither referee has assessed this note.

**Time saved.** The optimal mean is $2+1/16+1/128=265/128$ collisions. The classical policy that is optimal at two and waits until four on failure has mean $2+2/16$. Its sole deficit is $7/128$ at three. The gap between the sufficient $10^{-4}$ third deficit in Corollary 5.3 and this example, at exact optimality at two, merits separate analysis.

**Certifying any coherent memory.** The stronger numerical suggestion checks out for the trusted dynamics in Section 7. Select only the dimension-one histories in the projection argument of (5.5). Each normalized projected pure column has a dephased density of rank at most two on a space of dimension $2N$. Testing the complement of its support against the uniform state gives $D'\ge 2(1-1/N)$. At either score at least $1/512-0.0005$, the inequalities preceding (7.5) give $b>0.04526$, budget below $0.0005608$ and the same leakage bound. Since $N\ge256$, the projected mass of dimension-one histories is at most

$$
\frac{16(\sqrt{13.28\cdot0.0005608}+\sqrt{0.000115})^2}{(2\cdot255/256)^2}<0.03795.
$$

This leaves probability above 0.0073 for a larger register. The margin is fifty times the one used to certify quadratic memory. Only the weaker conclusion about some coherent memory follows at this wider margin. An inverse-square variance estimate alone does not give a confidence guarantee.

**Survivor tolerance.** Substituting $9\times10^{-8}$ into the bound for $4B_0/\sqrt b$ in Theorem 5.2 gives less than 0.688 using the same separate worst-case endpoints. The resulting lower probability still exceeds $1/32$.

**Journal preparation.** The reports suggest separating the single-cut argument from persistence, isolating the general mass estimate, and clarifying notation and the detector dependence of the interval. In Appendix C the ideal convolution excludes the extra failure mass on Q. The paired failure and its stationary completion together add $\eta u\otimes\omega$ to the ideal survivor. The measurable argument in Appendix D would benefit from spelling out how the dimension strata are weighted. These points remain for a journal revision.
