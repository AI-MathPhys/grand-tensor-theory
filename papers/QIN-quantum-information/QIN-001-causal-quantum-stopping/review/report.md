# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The manuscript asks how early an observer who holds all radiation emitted under a repeatedly applied channel can certify exact reset to equilibrium, and how much quantum memory this requires. The optimal causal stopping law (Theorem 2.3) is credited to a private communication from Pelissier, and the replacement decomposition, network realization and fixed-strategy memory criteria to earlier literature. The new contribution is a family of unital channels with K^4 = D in which every isolated deadline has a classical optimal detector, while attaining the second and third optima together forces, on input u_A, a register of dimension above m^2/2 with probability above 1/32. Robustness, witness, random-clock and late-compression results follow.

### Assessment

I concentrated on Theorem 5.1 and tried to defeat it by splitting the survivor into low-rank private pieces, including through discarded registers. The decisive inference is that zero pooled failure mass on Q forces zero failure mass on Q, and hence no failure cross block, in almost every private component. This holds by positivity. Success must then carry the whole cross block, so delta^2 <= 4s'/g with mean at most 4h/g, and Corollary 4.1a excludes small registers on most surviving runs. The argument would break if components kept weight in X, which is exactly how the isolated third-deadline policy of Theorem 4.3 escapes, so the two claims are consistent. I also rechecked by hand the stationarity equation, positivity of theta_0, the condition on kappa, Theorem 6.1, and the main estimates in Corollary 5.3 and Theorems 7.1, 8.5 and 8.6. I found no error.

In the appendices I followed the splitting in Theorem A.1, the example in Appendix B and the estimates in Theorems C.1 and C.2. I did not check the measurable selection arguments in detail, nor the statements attributed to cited works. The result should interest readers of Quantum. Incompatibility between cuts was known for a fixed strategy, whereas here the detector may be redesigned freely and the obstruction comes from the stopping rule itself. The main limitation is that this is an existence result for an engineered family with very small constants.

### Major comments

1. The restriction 8192 <= d/m <= 8704 makes the phenomenon look more remote than the exact argument seems to require, and Section 4 explicitly leaves smaller ratios open. Taking d/m = 650 in the balance equation of Definition 4.2, I obtain t_0 theta_0 >= 0.126 omega, which still covers both return decisions in Theorem 4.3, and the pairing condition has ample room. Since 8h/g is then about 0.63, Theorem 6.1 would exclude classical simultaneous detectors already at m = 2 and d = 1300, with a much larger quadratic coefficient. This is a hand estimate that the authors should check. Please state the exact result on a wider range, reserving the narrow interval for the robust results, or explain what fails.

2. The abstract should convey the scale of the cost. A quadratic dimension means 2 log2 d + O(1) qubits, at most a factor of about two over a register of linear dimension. The proved threshold lies about 27 qubits below 2 log2 d, exceeds d only near d = 1.4 x 10^8, and the simultaneous policy uses its register on at most one run in 131072 at equilibrium. The body discloses all of this, but a reader of the abstract would not suspect it. This is a matter of scope, not an error, and a sentence or two would suffice.

3. The uninterrupted-storage claim in Theorems 8.5 and 8.6 extends beyond one cut only when a <= 1.6 x 10^-23, as the authors acknowledge. For any realistic clock it is a single-cut statement, despite the section title. The integrated bound of order (log d)/a is the meaningful result. I recommend leading with it and moving the variable-cut freezing argument to an appendix. Section 7 could also be shortened, since the terminal score needs about 10^16 runs against 8.3 x 10^7 per group for the population score.

### Minor comments

1. Theorem 5.2 claims only a probability above 1/32, yet its tolerance leaves about 0.054. A tolerance near 9 x 10^-8 appears to suffice for the stated conclusion. Enlarge it or state the stronger probability.

2. Please say which results in Section 8 need the sector record on idle steps. The classical policy in Proposition 8.2 does, but Lemma 8.3 appears not to, since it pinches only in the analysis.

3. Definition 2.1 mixes the model, derived facts and general conventions, and should be separated. Positivity of theta_0 should be verified directly after Definition 4.2.

4. Several symbols are overloaded, notably G and G_i, E for dephasing and expectation, X and Y for sectors and tree matrices, and H for operators, sectors and step counts. A notation table would help.

5. The remark on a public first outcome in Section 2 is not used in the lower bound and would sit better in an appendix.

### Reasons for the recommendation

The central theorem is new, its proof withstood my attempts to break it, and the separation between isolated and joint optimality is conceptually clear. My reservations concern the engineered setting, the small constants and the weight given to secondary results, none of which undermines correctness. Publication should be conditional on resolving the parameter range question, by extension or explanation, stating the scale of the cost in the abstract, and reorganizing Section 8 around the integrated bound. The remaining points are expository. No new line of research is needed.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Accept

### Summary

The manuscript studies how rapidly an observer monitoring successive emissions can certify that a quantum system has reached equilibrium independently of its initial correlations. The fixed-target replacement coefficient specializes Hirche's framework, and the manuscript credits Pelissier with the simultaneous optimality construction and the upper bound of d^2-1 on memory dimension in Theorem 2.3. The principal new result is a matching lower bound in order of magnitude for channels admitting classical optimal detectors at every isolated deadline. Further results quantify the effects of timing errors, give observable witnesses of storage, and establish cumulative memory bounds under a random collision clock.

### Assessment

I find the separation in Theorems 4.3 and 5.1 substantial and well suited to Quantum. The distinction from the example of Bisio et al. is important because the observer here can redesign the entire detector subject to the public stopping law. I tried to evade the lower bound by decomposing the survivor into pure states and allowing their unwanted coherences to cancel upon pooling. The decisive inference in Theorem 5.1 withstands this test. Positivity transfers both the graph support at two and the absence of failure mass in Q at three to almost every refined component. Consequently the entire free cross block must belong to success on each component. Its positivity implies g delta^2 <= 4s', and averaging gives the claimed second-moment bound. Corollary 4.1a then excludes small registers on the stated fraction of runs. Conversely, I checked that the two independent signs in Theorem 4.3 recover the required ensemble average while permitting cancellation within each paired component. This establishes the essential distinction between the two optimization problems.

The extensions are generally convincing. In particular, the projection argument leading to equation (5.5) keeps the actual continuation fixed, which is essential when the refining label is unavailable to the detector. The coordinatewise interpolation in Theorem 6.1 respects positivity of both outcomes. Theorem 7.1 appropriately limits the interpretation of the witness to trusted dynamics. In Lemma 8.3, pinching the frozen aggregate controls the discarded mass, and the subsequent comparison uses a common terminal observation without assuming that the detector reads the clock. Appendix C gives a convincing explanation of the quadratic accuracy scale through the idle P contribution to the denominator defining f. I also checked the eventual positivity argument for the fixed private labels in Appendix A and the support completion in Appendix D. I did not independently recompute every rounded numerical estimate or verify the historical and bibliographic claims. The exceptionally small tolerances and the distinction between register dimension and qubit cost are disclosed clearly.

### Minor comments

1. In Figure 1, I suggest labeling the vanishing quantity explicitly as the off-diagonal block between Q and P. The diagonal blocks on both sectors remain positive in the displayed construction. Introducing Delta_v immediately before the figure would also make the cancellation easier to follow.

2. Consider stating the direct probability consequence of equation (5.5) alongside the equation. The lower bound on the probability of a large register is b minus 16 times the square of the bracketed expression. This would make the reuse of the estimate in Corollary 5.3 and Theorem 7.1 particularly transparent.

3. Appendix B contains a useful additional observation worth making explicit. Tracing out L in the selected contribution g A_i/4 leaves a uniform product on the two remaining factors. Summing the bit blocks therefore gives precisely g/2 times the desired normalized failure density. For a flagged mixture of perfect storage and this particular loss mechanism, the available failure mass is consequently g(1-beta/2), sufficient for beta <= 2h/g. This would illustrate concretely why the threshold in Proposition 6.3 depends on the chosen rejection rule.

### Reasons for the recommendation

The central separation is original in its operational formulation, technically persuasive, and relevant to quantum information theory beyond the particular collision model. The proofs address the main difficulty posed by unrestricted private refinements, and the manuscript carefully qualifies the practical significance of its asymptotic results. I found no substantive error requiring correction before publication. My suggestions concern presentation and an optional consequence of the partial-loss example.

[Review history](run.md) · [Literature framing](literature-framing.json) · [Continuity](prose-review.json) · [Verification](../verification/README.md)
