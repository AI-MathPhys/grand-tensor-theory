# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The paper asks how early an observer who sees all the radiation from a repeated quantum channel can certify exact equilibrium, and how much memory this takes. The optimal weight at one deadline specializes a known decomposition, and the causal detector that attains every optimum with at most d^2 - 1 dimensions is credited to a private communication. The new contribution is the converse. The authors construct a unital channel with K^4 = D for which each deadline separately has a classical optimal detector. Attaining the second and third optima together, however, forces a register larger than m^2/2, with m about d/8192, with probability above 1/32 on the input u_A. Further results treat timing deficits, sharper peak bounds, a witness using the system alone, a random collision clock and late compression.

### Assessment

I believe the central claim is correct. The step I tried hardest to break is the passage in Theorem 5.1 from the pooled third survivor to individual private components, since a detector might hide coherence through cancellation between labels or by erasing records. It cannot. The pooled failure has no mass on Q, so positivity excludes such mass from almost every component. The whole Q-P cross block then belongs to success, which gives delta^2 <= 4s'/g for each component, and s' averages to h. Corollary 4.1a then yields the bound 16h/g. The argument needs the second survivor to lie on the exchange graph. It breaks once stationary weight remains in X, which is exactly what the isolated classical policy of Theorem 4.3 exploits. I also rechecked by hand the stationarity and positivity of theta_0, the return policy on T_0, both directions of Theorem 6.1, and the main constants in Sections 5, 7 and 8, and found no error. I did not consult the cited works, run numerics, or verify line by line the measurable selections in Proposition 3.1 and Appendix D.

The result goes beyond the fixed-strategy example the authors credit to Bisio et al., because here the detector may be redesigned freely. A quadratic lower bound that survives unlimited classical records is a clean statement of interest to readers of Quantum. It remains an existence result for an engineered channel. The timing gain is 7/128 of a collision, and at equilibrium the authors' policy needs its register on at most one run in 131072.

### Major comments

1. The robustness at the second deadline needs context. Corollary 5.3 tolerates a deficit xi_2 of only 10^-7, and the discussion after it examines the remaining gap only for xi_3. The competing classical policy lies at the other extreme. An exact announcement at collision two must be a multiple of D, so keeping weight kappa in X means withholding at least kappa/j = sqrt(g/x)/36 of the stationary weight. By my arithmetic this is about 0.89 to 0.92, out of p_2 = 15/16. The classical policy given for the third optimum can therefore announce almost nothing at two, whereas the abstract speaks of reserving 'some' of the output. This is an issue of exposition and scope, not an error, but readers may infer that a slight reserve suffices. Please state the figure, adjust the wording, and say explicitly that the classical cost between these deficits is open. A short interpolation by partial pairing would be welcome but is not a condition.

2. The main theorem is hard to see among its extensions. The uninterrupted interval in Theorem 8.5 is guaranteed to exceed one cut only when a is at most 1.6 x 10^-23, and the terminal score in Section 7 needs about 10^16 runs for a standard error of 10^-5. The authors disclose these limits candidly, but the material takes up much of the main text. I suggest moving the terminal score and the persistence statement to appendices while keeping the integrated bound of Theorem 8.6. The abstract should also say that the quadratic cost is a worst-case statement with a coefficient of order 10^-8.

### Minor comments

1. The proof of Theorem 4.3 combines several policies. The isolated third deadline, which carries the claim of classical optimality, deserves its own proposition.

2. After Definition 4.2, please separate what exactness requires from what robustness requires. The inequalities used in Theorems 4.3 and 5.1 appear to hold from d/m of about 1737, where 16h/g falls below 1/2. If so, a remark would improve the exact coefficient roughly twentyfold.

3. Definition 2.1 mixes the model with derived facts, such as the bound on cumulative success. Please move the latter to the text or to Theorem 2.3.

4. Theorem 5.1 should restate N = m^2 and the definitions of h and g so that it can be read alone.

5. Several symbols are overloaded: S is both system and exchange, G both isometry and survivor, R both graph density and residual, and X both sector and Choi matrix.

6. Please credit the construction in the heading of Theorem 2.3, and list the new results separately in the introduction.

### Reasons for the recommendation

The lower bound is new relative to the results the paper credits to others, its key inference withstood my attempts to break it, and the separation between individual and joint optimality is conceptually interesting. My reservations concern scope and presentation, not validity. Publication should be conditional on stating how much equilibrium output the classical policy withholds at the second collision, making the worst-case nature and small constants visible in the abstract, and giving the main theorem more prominence. None of this requires a new theorem, and the editor could check the changes without another full round of review.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Accept

### Summary

The manuscript studies exact certification of equilibrium by an observer who collects successive emissions of a quantum channel without acting back on the system. Its principal result is a family of unital channels for which classical storage suffices to attain each deadline optimum separately, whereas attaining two consecutive optima requires coherent memory of dimension quadratic in the system dimension with positive probability on a specified input. The paper also establishes stability estimates, gives two indirect witnesses of the memory requirement, and derives cumulative storage bounds under a random collision clock. The appendices examine late compression, partial register loss, the accuracy required at nearby observations, and measurable implementations.

### Assessment

I consider the separation between isolated and simultaneous optimality a substantial contribution suitable for Quantum. The manuscript appropriately credits Hirche for the replacement decomposition, Raginsky for the underlying realization results, and Pelissier for the causal construction and dimension bound in Theorem 2.3. The new lower bound addresses a freedom that matters considerably here. Unlike the fixed strategy problem discussed by Bisio et al., the detector can redesign its entire measurement procedure subject to the public stopping operations. Demonstrating a quadratic obstruction despite that freedom and unrestricted private classical records gives the result considerable conceptual interest.

I tried to circumvent Theorem 5.1 by refining the second survivor into low rank components whose unwanted coherences cancel upon pooling. The decisive inference withstands this test. Positivity transfers the graph support at two and the absence of failure mass in Q at three to almost every refined component. Keeping the actual continuation fixed under refinement, the successful block must therefore carry the entire free cross block. Its positivity gives delta squared at most 4s'/g, and the conditional mean of s' is h. Corollary 4.1a then supplies the claimed probability bound. I also checked the converse construction in Theorem 4.3. The independent bit sign preserves the partner's dephased image, while the relative sector sign recovers the desired ensemble average. The cancellation consequently works before pooling at the third decision. These two arguments together establish the central separation convincingly.

### Minor comments

1. In Figure 1, please identify the vanishing block explicitly as the off-diagonal block between Q and P. The diagonal blocks remain populated, and their available mass is essential to the subsequent subtraction of the failure operator. This is a small point of exposition.

2. The discussion following Proposition 6.3 could make the connection to Appendix B more explicit. Tracing out L in the selected contribution there gives exactly g/2 times the uniform reference and P product density. Consequently, if this particular loss occurs on the rejected fraction beta, those histories can supply beta g/2 of the required failure, extending the sufficient range to beta <= 2h/g for that loss model. This would illustrate neatly why h/g is specific to the rule that accepts every rejection. The existing proposition is correct as stated.

3. In the proof of Theorem C.2, please clarify that the Y term at the first observation uses the continuation of the initial-A isolated policy after one jump. A reader consulting Table 1 could otherwise confuse this with the policy for an input initially prepared in Y. The uniform tag can be resolved classically here, which also makes the claimed storage bound transparent.

### Reasons for the recommendation

I found no substantive error requiring revision. The clipped dimension argument in Theorem 6.1 and the projection estimate underlying Theorem 7.1 are sound. In Section 8, freezing at the first violation genuinely establishes persistence on common runs, while summing over distinct starting cuts establishes the separate cumulative claim. The manuscript is commendably explicit about the very small tolerances, the restricted input and the trusted dynamics. I also checked the eventual positive domination in Appendix A, the partial loss construction in Appendix B, the accuracy constructions in Appendix C and the measurable support completion in Appendix D. I did not independently verify the bibliographic attributions or recalculate every rounded numerical constant. The remaining suggestions concern presentation and an optional consequence of the existing results. I would support publication without another round of scientific review.

[Review history](run.md) · [Literature framing](literature-framing.json) · [Continuity](prose-review.json) · [Verification](../verification/README.md)
