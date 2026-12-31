# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The manuscript asks how much coherent memory an observer of a repeated-collision channel needs to announce exact, reference-independent equilibration as early as possible, when classical records, randomization and private discards are free. The simultaneous optimal detector and its d^2-1 memory bound are credited to earlier work and reproved. The new contribution is the converse. For every d >= 131072 the authors construct a unital channel with K^4 = D for which each deadline is classically attainable in isolation, while optimality at collisions two and three forces a register larger than m^2/2 with probability above 1/32. They add stability bounds, two-sided bounds on the peak dimension, a reference-free witness, and storage bounds under a random collision clock.

### Assessment

I believe the central result is correct, and it is of interest to Quantum: it shows that the quadratic upper bound has the right order even when the detector may choose any private decomposition. I concentrated on the step in Theorem 5.1 from pooled to componentwise constraints. Optimality at two fixes the survivor as alpha R, so almost every private component lies on the exchange graph. Zero pooled failure in Q then places the whole Q,P cross block in success, giving delta^2 <= 4s'/g. I tried to evade this with the X-sector partner that makes the isolated third deadline classical. That fails because alpha R has no weight in X; the inference would break only if appreciable stationary mass were held back at two, which is the trade-off the authors describe.

I also checked by hand the stationarity and positivity of the channel, the cancellation in Theorem 4.3, Lemma 4.1, the constants in Theorem 5.2 and Corollary 5.3, both directions of Theorem 6.1, the score inequalities of Theorem 7.1, and the main estimates of Section 8 and Appendices A to C. I found no error. I did not check the measurable selection arguments in Appendix D and Theorem 8.5 in detail, nor consult the cited works, so my view of novelty relies on the manuscript's account of them.

### Major comments

1. The paper should say what the quadratic memory buys. The classical policy already used in Section 7 (optimal at two, discard the register, wait until four) is exact and has deficit only at the third deadline, equal to alpha q = 7/128. Its mean stopping time therefore exceeds the optimum, about 2.07 collisions, by about 0.055. Corollary 5.3 forces large memory for a third deficit up to 10^-4, so the range between 10^-4 and 7/128 is unresolved even with no deficit at two. This does not weaken the theorem, but readers need it to judge the operational meaning of the cost. Please state the comparison near Theorem 5.1 and identify the intermediate regime as open.

2. The witness in Section 7 is presented less favorably than its proof allows. The margin 10^-5 is tied to excluding registers up to N/2, yet it is also the only gap quoted for classical detectors. For dimension one the dephased component has rank at most two, so D' is at least 2(1-1/N) rather than 1. Inserting this in (5.5) with the budget (7.5) appears to exclude all classical detectors at a margin of about 5 x 10^-4, fifty times larger, which would reduce the sampling estimates by a factor of about 2500. Please check this and, if it holds, state separate thresholds for certifying some coherent memory and for certifying quadratic memory.

3. The organization obscures the main argument. This is an exposition issue, not an error. The freezing construction of Section 8.2 is needed only for persistence on the same run, where the guaranteed interval is at most about 1.6 x 10^-23 of the mean collision spacing; the cumulative bound needs only zero delay, as the authors note. I recommend proving the single-cut estimate and the cumulative bound in the main text and moving the variable-cut argument to an appendix. The remark on a public first outcome in Section 2, which is not used later, could move as well.

### Minor comments

1. The tolerance in Theorem 5.2 is needlessly small. The proof reaches 0.365, whereas probability 1/32 requires only a value below about 0.707. By my calculation the same inequality allows errors of 9 x 10^-8, giving about 0.687.

2. Several symbols are overloaded. The letter v denotes a history, a graph vector, an error in Lemma 8.3 and a surviving mass in the proof of Theorem 7.1; xi is a density in Lemma 4.1 and a deficit in Corollary 5.3.

3. In Theorem 8.6 the deterministic interval depends on the detector through the choice of a good start. Please say so.

4. Please state after Proposition 3.1 that the lower bound uses only its necessity direction, so that readers can separate it from the measurable realization argument.

### Reasons for the recommendation

The converse is new relative to the results the authors credit, its proof withstood my attempts to break it, and the limits imposed by the small constants are mostly disclosed. The channel is highly engineered and the coefficients are tiny, but the claim concerns scaling and is supported as such. Publication should be conditional on stating the classical benchmark, clarifying the witness thresholds, and reorganizing Section 8 so that the main argument is easier to follow. None of these changes requires a new central result, and I would not need the unresolved intermediate regime to be settled.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Accept

### Summary

The manuscript studies the coherent memory required to certify exact equilibration by monitoring successive emissions of a quantum channel. The simultaneous optimal stopping law and its general quadratic upper bound are credited to Pelissier. The principal new result is a matching lower bound in order for an explicit family of channels that equilibrate in four collisions and admit classical optimal detectors at every isolated deadline. The authors establish the lower bound even when private classical records and discards are unrestricted. They also quantify possible memory savings, derive a witness using the stopping record and a system measurement, and establish cumulative storage bounds for a random collision clock with observable sector pinching.

### Assessment

I find the separation between isolated and simultaneous optimality significant for Quantum. Existing realization criteria for a specified quantum strategy leave open the possibility of choosing a different strategy with the same public operations. The manuscript addresses precisely this freedom. I tested whether decomposing the second survivor into classically labelled pure states could evade Theorem 5.1. In Theorem 4.3 the signed ensemble indeed permits classical cancellation because the additional X contribution has the requisite opposite cross block, while averaging the relative sign restores the prescribed second operation. At simultaneous optimality positivity excludes X from almost every surviving component. Zero pooled failure mass in Q then forces the entire cross block into success component by component. Its norm gives the bound on the conditional mean of delta squared by 4h/g. Corollary 4.1a converts this into the claimed dimension obstruction. I found no assumption here that private outcomes individually certify equilibrium.

The clock extension raises a separate concern because conditioning on a measured collision count could exclude coherent detectors. Lemma 8.3 avoids this problem successfully. Pinching the aggregate of frozen states bounds its change by twice the jump probability per active step, and the subsequent projection is used only in estimating continuation probabilities. On the projected support only a single jump from B contributes to the free cross block. The first-violation argument in Theorem 8.5 therefore addresses uninterrupted storage on the same runs, whereas Theorem 8.6 can sum individual cut bounds. I also checked the strict limiting positivity on the four fixed reference directions in Theorem A.1, which is essential for continuing the same private label, and the common positive lower bound in Example B.1 that permits selection of half the P mass after loss. I did not independently verify bibliographic priority or every rounded numerical estimate.

### Minor comments

1. Consider stating equation (5.5) and its consequence for the probability of large registers as a separate estimate in terms of the five observed or inferred masses. Theorem 7.1 uses this inequality without the trace error hypotheses of Theorem 5.2. The derivation supports that use because those hypotheses enter only in bounding the masses. Making the logical independence explicit would help readers assess the witness.

2. In the proof of Theorem C.2, the sentence saying that adding the A and Y contributions yields the ideal survivor is imprecise. The prescribed paired failure already contains the additional Q mass f. Please distinguish the binomial reconstruction of the ideal terms from the actual final survivor, which equals the ideal survivor plus eta times the uniform reference and stationary system product. The subsequent thinning argument uses the correct excess.

3. Appendix D describes the instrument density construction for bounded register dimension. A sentence explaining how to apply it on the countably many incoming and outgoing dimension strata, retaining their respective measure weights, would make the necessity argument for variable registers in Section 3 more explicit.

### Reasons for the recommendation

The paper establishes a substantial converse for a physically motivated optimization problem, with an explicit construction and a persuasive argument covering arbitrary private refinements. The large starting dimension, demanding witness precision and extremely small clock tolerances limit immediate experimental relevance, and the manuscript describes these limitations candidly. The asymptotic separation remains compelling. I found no substantive error requiring another round of review. The suggested clarifications can be addressed during preparation of the final version.

[Responses to earlier reviews](responses.md) · [Review history](run.md) · [Verification](../verification/README.md)
