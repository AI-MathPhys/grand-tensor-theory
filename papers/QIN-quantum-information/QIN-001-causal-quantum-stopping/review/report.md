# Automated scientific review · GTT-QIN-001 v2

## The manuscript decision

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001   /   Manuscript v2   /   Automated review complete

The paper asks whether a monitor can meet all optimal reset deadlines without retaining quantum information between emissions. It gives a family that reaches equilibrium in four collisions. Each deadline on its own admits a classical monitor. Meeting just the second and third optima together can require a register whose dimension grows quadratically with the system dimension.

### Final scientific panel

| Review | Astra | Gemini | Claude |
|---|---|---|---|
| Mathematical rigor | PASS | PASS | PASS |
| Physical interpretation | PASS | PASS | PASS |
| Prior work and novelty | PASS | PASS | PASS |
| Exposition | PASS | PASS | PASS |

GPT-6.3 Astra, Gemini 4 Neon and Claude Opus 5.6 each assessed every claim through four lenses. The sessions used the same comparison material. Some models also participated in writing, so the twelve responses are correlated.

### What the evidence supports

For sufficiently large system dimension d, take m equal to the integer part of d/8192 and N equal to m squared. On the uniform input in sector A, the probability of carrying a register of dimension greater than N/2 after the second collision exceeds 1/32. The construction uses dimension N. The comparison counts all runs, including those already stopped.

The lower bound applies after pooling private records for each public announcement. It concerns a constructed family, full access to each emission, no feedback, a specified input and the two survivor conditions stated in the theorem. It does not establish the prevalence of the effect in typical physical systems.

### Review limits

The automated review supports circulation as an AI-generated preprint. A human expert has not checked the proof. There is no Lean certification, journal decision or claim that the literature search is exhaustive.

## What changed in consolidation

The seven results selected at checkpoint 20 define this version. Consolidation added no exploratory branches.

### Assessment before revision

| Review | Astra | Gemini | Claude |
|---|---|---|---|
| Mathematical rigor | PASS | PASS | PASS |
| Physical interpretation | PASS | PASS | PASS |
| Prior work and novelty | PASS | PASS | PASS |
| Exposition | PASS | PASS | REVISE |

Claude identified a missing minimum in the last theorem. An optimal detector can retain unnecessary degrees of freedom. The relevant resource is the smallest peak dimension among detectors that attain all optimal deadlines. The revised statement takes the worst case over channels only after this minimization.

The proof for an isolated third deadline now states how the relative sign is sampled. Choosing it uniformly and independently removes the interference term when the private ensemble is averaged.

### Attribution and physical interpretation

A. Pélissier’s Grand Tensor monograph, V158, Theorem 12.456, supplies simultaneous attainment, the upper bound and the optimal mean. Proposition 12.457 assumes reset separately on refined public outcomes. Here the detector can pool private records.

Bisio and coauthors already show that optimizing memory at individual cuts of a fixed strategy can give incompatible choices. This paper also optimizes over monitors compatible with the prescribed public operations and quantifies the resulting cost.

### Objections to the full manuscript

Astra reviewers supplied a candidate refinement of dimension N minus one. The paper now states only the interval proved here. The quadratic order is unaffected.

Gemini and Claude questioned a refinement argument for detectors without a uniform memory bound. The proof now decomposes only histories with small registers, using the full mass in the denominator. Gemini also identified where the timing of private flags needed to be explicit to give one public law across all sectors.

### Reading the diagrams

Figure 1 accounts for the stationary mass that the isolated detector can reserve. Figure 2 restricts the output to two sectors. Its block traces need not sum to one. The zero failure blocks in that diagram describe the exact optimum.

## Verification and provenance

Grand Tensor AI   /   AI-MathPhys   /   GTT-QIN-001 v2

| Measure | Earlier workflow | Consolidation |
|---|---|---|
| Exploration rounds | 20 | 0 |
| Returned calls | 556 | 126 |
| Cache hits | 246 | 1 |
| Invalid outputs | 37 | 2 |
| Failed calls | 3 | 0 |
| Unfinished calls | 5 | 1 |
| Elapsed time | 50 h 02 min | 1 h 39 min |

Earlier work covers twenty research rounds and the compact checkpoint draft. One formatting job was superseded by the corrected text. Calls overlap and include format corrections. They do not measure subscription usage.

### Arithmetic verification

A Python check bounds the scalar inequalities over the entire allowed interval of the dimension ratio using rational arithmetic and integer square roots. The resulting root mean square bound is below 0.34. The probability lower bound exceeds 1/32. These inequalities check the constants conditional on the operator argument.

### Model assignments

Astra produced the earlier investigation and the focused proof corrections. Gemini and Astra worked on the sections. Claude reviewed the writing. The final panel used all three providers. The supporting records list the model assignments, section checks and claim-level votes.

The consolidation log records 50 Astra, 27 Gemini, 49 Claude responses. The counts include review requests and proposed corrections. The coordinating session is excluded. The one unfinished consolidation call was a superseded layout edit. All final panel and section checks returned.

### Reviewed release PDF · SHA-256

7273ea70dd29fe223b18b97a4f344cb0cdb6b6c8720b65f6eabdb7a3fdac85a1

The final source was compared with the reviewed article before export. The manuscript includes its own verification method and panel summary so readers can use it without the private project archive.

[Paper](../paper/main.pdf) · [Detailed assessments](assessments.md) · [Response record](responses.md) · [Run statistics](run.md) · [Verification](../verification/README.md)
