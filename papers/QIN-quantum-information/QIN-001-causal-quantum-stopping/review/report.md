# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The paper asks how much quantum memory an observer of a repeated channel's emissions needs in order to certify exact equilibrium as early as possible. The causal detector that is optimal at every deadline with dimension at most d^2-1 (Theorem 2.3) is credited to Pelissier; the main new contribution is the converse. The manuscript constructs a unital channel with K^4 = D for which each deadline is classically attainable in isolation, yet attaining the second and third optima together forces a register larger than N/2, with N = m^2, on a constant fraction of runs from input u_A. Extensions treat perturbations, bounds on the peak dimension, a reference-free witness, and cumulative storage under a random clock.

### Assessment

I concentrated on the step from pooled operations to private histories in Theorem 5.1, since free classical refinement is what could defeat such a bound. Attaining p_2 fixes the pooled survivor as alpha R, so positivity places almost every private component on the exchange graph. Attaining p_3 removes failure mass from Q, so the whole Q,P cross block belongs to success, giving E delta^2 <= 4h/g. Corollary 4.1a then requires delta >= 1/2 whenever r <= N/2. I find this correct. I tried to break it by leaving stationary weight in X. The inference then fails, as it should: this is the classical policy for the isolated third deadline in Theorem 4.3, whose cancellation and condition kappa <= lambda_F j I also confirmed. The converse therefore uses the second optimum exactly where it must.

I also rechecked the stationarity and positivity of theta_0, the constants in Theorem 5.2, Corollary 5.3, Theorem 7.1 and Lemma 8.4, both directions of Theorem 6.1, and the freezing argument of Lemma 8.3, and found no error. I did not check the measurable selection in Appendix D in detail, nor the cited theorems or novelty against the literature. That individually classical optima can jointly require quadratic coherent memory is a clear and surprising statement about sequential quantum measurement, and it suits Quantum. The limitations are an engineered channel and very small constants, which the manuscript mostly discloses.

### Major comments

1. The cost is tied to a rare input, and the paper should say how rare. Sector A has stationary weight x = m/d, at most 1/8192, and the policy of Theorem 4.3 uses coherent memory only from A and only on survivors at the second cut. On input omega it therefore needs the register with probability x alpha, at most 1/131072. The peak convention in Definition 2.1 is an essential supremum, so the theorems stand, but the proof of Theorem 5.1 says only that the event has positive probability on omega. Please give the figure there, and note the corresponding factor x in the upper bound on cumulative storage near Theorem 8.6. This concerns scope, not validity.

2. The robustness results need a benchmark. Corollary 5.3 tolerates deficits of 10^-7 and 10^-4 at deadlines two and three, while the explicit classical policy loses 7/128 at the third. The paired policy supplies the other end: withholding weight xi_2 at the second deadline leaves mass xi_2 j in X, so p_3 is attained classically once xi_2 >= kappa/j, which I compute as about 0.89 at d/m = 8192. A short remark giving both endpoints, and saying what is not known between them, would show how far the proven tolerances lie from explicit classical strategies. No new theorem is needed.

### Minor comments

1. Theorem 2.3 and the public-label remark in Section 2 are credited by name, but the bibliography has no matching entry. Please cite a source or state that the results are unpublished. The remark is not used in the lower bound and could move to an appendix.

2. In Section 7 the terminal score needs about 10^16 runs for a standard error of 10^-5, against about 10^8 per group for the population score. The introduction highlights the single binary measurement and should mention this cost.

3. The abstract's cumulative storage claim omits the condition a <= 1/25 and the gap of nearly six orders of magnitude between the coefficients. Please indicate both.

4. The isolated classical policy in Proposition 8.2 appears correct but is described in dense prose. A small table organized by jump count and by whether the last step is idle would help.

5. Notation is overloaded. B is a sector, B_k a mass and B_0 an error bound; v is a vector, a history and an error; H is an operator and a step count. Renaming the Section 8 quantities would help.

### Reasons for the recommendation

The central theorem is correct as far as I could check, and the contrast between isolated and consecutive deadlines is interesting enough to merit publication. The requested changes concern scope statements, a benchmark remark, a missing citation and readability. None requires a new proof or alters a theorem. I would support publication once the input weight and classical benchmarks are stated, the source of Theorem 2.3 is clarified, and the abstract and introduction reflect the conditions noted above.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Minor revision

### Summary

The manuscript studies the coherent memory needed to certify exact equilibration by monitoring successive emissions of a quantum channel. The fixed-target decomposition at a single deadline builds on work on quantum Doeblin coefficients, and the manuscript credits Pelissier with the simultaneous attainment construction and the upper bound of d^2-1 in Theorem 2.3. The principal new result is a matching worst-case order of growth even among channels that forget their input in four collisions and admit classical optimal detectors at every isolated deadline. The authors also bound the savings obtainable from private records, derive observable memory witnesses, and establish cumulative storage bounds for a random collision clock. The appendices address late compression, partial register loss, accuracy thresholds and measurable implementation.

### Assessment

I find the separation in Theorems 4.3 and 5.1 convincing and sufficiently significant for Quantum. The freedom to vary the detector while prescribing only its public operations makes this a substantial extension of the fixed-strategy memory questions discussed in Section 3. I tried to circumvent the lower bound by splitting the second survivor into low-rank private contributions whose coherences cancel on averaging. This works for the isolated third deadline because the signed ensemble in Theorem 4.3 supplies an opposing contribution from X. At simultaneous optimality, positivity confines each refined survivor to the exchange graph and excludes X. Moreover, zero pooled failure mass on Q forces zero failure cross block on almost every component. Consequently the success block alone must accommodate the free coherence. Its positivity gives the claimed mean squared discrepancy bound of 4h/g, and Corollary 4.1a then rules out the proposed refinement. This argument correctly keeps the detector's continuation fixed when resolving private discards.

I also checked the stronger kernel estimate in Theorem 6.1 and the use of the terminal contrast in Theorem 7.1. Including runs stopped at three in the earlier contrast is essential to recovering the free evolution. The discussion of calibration and sampling limitations is unusually helpful. In Section 8 the crucial step is comparing histories frozen at different times. Pinching removes the idle contribution to the change in the aggregate, and the remaining single-collision cross block survives the comparison without assuming that the detector reads the clock. The distinction between cumulative cost and uninterrupted storage is well drawn. In Appendix A the eventual positivity argument works because each label stays supported on its four reference directions. Appendix B establishes the stated selectable mass without implying recovery of the full stopping law. The support projection in Appendix D agrees with the transposed Kraus-coordinate convention. I did not independently verify the cited literature or recompute every rounded numerical constant.

### Minor comments

1. Equation (5.5) is used in Theorem 7.1 outside the trace-error hypotheses of Theorem 5.2. This is legitimate because its derivation requires only the five event and leakage masses and positive b. Please state that scope explicitly alongside (5.5). It would make the logical independence of the observable witness from the small-error assumption easier to follow.

2. In Appendix C.1, the proof of Theorem C.1 attributes the failure bound of 10^-10 t to Lemma 8.3. The displayed bound of that lemma concerns a different projection and does not directly give this estimate. Please attribute the step to Cauchy-Schwarz applied to the compressed failure blocks, using the two totals bounded by 10^-20 t and t. The estimate itself is correct.

3. In Theorem C.2, the sentence saying that adding the A and Y contributions yields the ideal survivor needs a qualification. The prescribed paired failure already includes the extra Q mass f. Please distinguish the ideal terms in the binomial convolutions from the completed survivor, which exceeds the ideal survivor by eta times the stationary product density.

### Reasons for the recommendation

The central construction and converse withstand the checks above, and the random-clock extension adds a meaningful result about duration. The large dimensions and stringent tolerances limit immediate experimental relevance, but the manuscript reports these restrictions candidly and establishes a clear theoretical separation. I recommend publication after the local clarifications concerning the scope of the estimates and the accounting of excess failure mass. I see no need for additional results or a change to the principal claims.

[Review history](run.md) · [Literature review](../verification/literature-audit.json) · [Verification](../verification/README.md)
