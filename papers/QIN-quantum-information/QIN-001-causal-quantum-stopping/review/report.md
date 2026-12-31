# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 v5 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The manuscript studies a detector that sees all radiation from a repeated quantum channel and announces when the system has exactly reached its stationary state. That one causal detector attains every optimal cumulative probability with memory at most d^2-1 (Theorem 2.3) is credited to earlier work and reproved. The new contribution is a converse. For a unital family with K^4=D, every single deadline has a classical optimal detector, yet attaining the optima at collisions two and three together forces a register larger than m^2/2, of order d^2, with probability above 1/32, even when private classical records are free (Theorems 4.3 and 5.1). Further results bound the possible saving, give reference-free witnesses, treat a random collision clock, and address late compression and accuracy scales.

### Assessment

I tried to break the central step, namely that no private decomposition of the survivor evades the bound. Exact optimality at collision two leaves alpha R, so positivity places almost every private component in the graph range and excludes the X sector that enables classical cancellation. At collision three the failure has no Q mass, so the whole Q,P cross block, of trace norm sqrt(hg) delta/2, belongs to success and is at most sqrt(h s'), with s' averaging h. Hence the mean of delta^2 is at most 4h/g, while Corollary 4.1a gives delta at least 1/2 for registers of dimension at most N/2. This inference holds, including for unrecorded refinements. I also rechecked stationarity, K^4=D, the isolated third-deadline cancellation, the constant 0.365, both directions of Theorem 6.1 and the budget in Theorem 7.1, and found no error.

The separation is conceptually interesting: the cost arises from compatibility between deadlines, and the minimization is over all strategies rather than one fixed strategy. This suits Quantum. The limits are that it is a worst-case statement for an engineered family starting at d=131072, with a prefactor near 10^-8. I did not check the cited literature, the measurable-selection details in Proposition 3.1 and Theorem 8.5, or any claim by independent numerics.

### Major comments

1. The robustness in Theorem 5.1 is much weaker than the proof allows for the detectors of main interest. For an exact detector with deficits delta_2 and delta_3, the survivor errors are delta_2 and delta_3 times u tensor omega. Thus o is at most delta_2, mu at most y delta_2/2, and f_Q at most w delta_3. Inserting these in the L2 estimate displayed in the proof of Theorem 7.1, I find that delta_2 up to 10^-7 and delta_3 up to 10^-4 still give the stated conclusion, against the quoted 8.75 x 10^-10. Please check this and add such a corollary. It would show that the third optimum need not be met to nearly nine decimal places, and that the bottleneck is the square-root projection loss at collision two.

2. The witness in Section 7 is valid but its practical reading needs work. The penalty 10^4 in (7.1) appears unnecessary: the proof uses only the weaker bound (7.3), which a penalty of 512 already supplies. That change would relax the quoted tolerance of 2.5 x 10^-11 per probability by a factor of about twenty. The reader also cannot tell how far low-memory detectors lie below the threshold. Please give the score of a natural classical policy, or an upper bound for small registers, so that the margin 10^-6 can be judged.

3. The main result is hard to find and its scope should be explicit earlier. The short exact argument preceding Theorem 5.1 is the heart of the paper and deserves its own theorem, stated informally in the introduction, with the perturbative version following. The proof of Theorem 5.1 does not need the measurable tree of Proposition 3.1, so much of Section 3 could move to an appendix. The abstract should say that the quadratic bound concerns a constructed family and give its prefactor. This is an exposition issue, not an error.

### Minor comments

1. Section 2 restates the earlier public-record bound without saying whether its hypotheses hold for a channel with s of order d^2. One sentence on this would clarify what is gained by allowing private outcomes.

2. After Theorem 8.6, state the gap between the qubit-cost coefficients: 9.1 x 10^-8 below and 1/16 above. The persistence statement, nontrivial only for a at most 1.6 x 10^-23, should be presented as secondary.

3. Notation is overloaded. E is both dephasing and expectation, G an isometry and a survivor, H a space, a density and a time separation, and d_i a contrast in Section 7 but a binomial weight in Theorem C.2.

4. In the proof of Theorem 5.1, write out the continuation effect and the contraction that yield the sqrt(o) terms. The step is correct but very compressed.

5. Table 1 uses F_2 and F_3 before they are defined; add a forward reference in the caption.

### Reasons for the recommendation

The central claim survived my attempts to falsify it, and the separation between individually classical and jointly quadratic memory cost is new relative to the results the paper credits to others. The weaknesses are quantitative framing and presentation, and they can be addressed without new machinery. I would support publication once the authors treat robustness for exact detectors, or explain why my estimate fails, justify or reduce the witness penalty and supply a low-memory benchmark, and bring the exact theorem and its constants forward. Sharper constants for the clock model would be welcome but are not a condition.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Accept

### Summary

The manuscript studies the coherent memory required to certify exact equilibration by monitoring successive emissions of a quantum channel. The simultaneous stopping construction and its quadratic upper bound in Theorem 2.3 are credited to Pelissier. The principal new result is a matching lower bound in order for channels that equilibrate after four collisions and admit classical optimal detectors at every deadline considered separately. The optimization allows arbitrary private refinements and ranges over all detector strategies realizing the public operations, extending beyond the fixed-strategy memory problem discussed by Bisio et al. Further results concern the attainable register savings, observable witnesses of memory, and the duration of storage under a random collision clock.

### Assessment

I find the central separation convincing. I examined whether a sufficiently fine classical decomposition could reproduce the cancellation in Theorem 4.3 while also collecting the second success increment. For the isolated third deadline, the two random signs indeed remove different coherences on averaging, and the opposing cross blocks cancel within each paired component. At simultaneous optimality, positivity confines almost every surviving contribution to the graph, excluding the auxiliary sector X. The decisive inference in Section 5 then holds before averaging. Zero pooled failure mass on Q forces the failure cross block to vanish almost everywhere. The squared trace norm of the free cross block is hg times delta squared divided by four, and positivity bounds it by h times the successful P mass. The latter has conditional mean h. This gives the claimed second moment bound on delta, to which Corollary 4.1a applies. The proof of Theorem 5.1 also correctly retains the weights of the projected small-register histories when passing to perturbed survivors. The refinement in Theorem 6.1 usefully quantifies how much dimension can be saved.

The terminal witness in Theorem 7.1 survives an important potential objection. Forgetting the third decision recovers the free contrast because runs stopping at three still contribute to d_2. The discussion appropriately distinguishes this witness from certification of exact reset. For the clock extension, I checked the passage from separate observations to the same runs in Lemma 8.3 and Theorem 8.5. Including intervening successes in the frozen aggregate preserves the mass accounting, and pinching makes its change controllable even with coherent processing of the clock. The first-violation argument consequently supports the persistence claim. In Appendix A the fixed support of each pair makes eventual positivity of its continuation follow from strict positivity on that support. Appendix B correctly distinguishes selectable failure mass from recovery fidelity. In Appendix C the idle P contribution in Theorem C.2 supplies the diagonal mass needed to accommodate the cross block with only quadratic additional Q mass, consistent with the distinct accuracy scales proved there. I did not independently verify the cited literature, every numerical rounding, or all measurable-selection details for continuous private records.

### Minor comments

1. In the discussion following equations (6.1) and (6.2), please clarify that the conditional probability bound 112/1031 also follows from the exact-attainment calculation preceding Theorem 5.1. The additional information in (6.2) is the bound on the whole mean clipped deficit. This distinction would make the gain from the new argument easier to appreciate.

2. In the proof of Theorem C.2, please spell out how the first sector measurement preserves the purification needed at k. One can project onto the combined emission subspace for initial A across the idle and jump alternatives without resolving which occurred. This detail helps explain why the later pairing of the two-count and three-count contributions is available.

3. Sections 4 and 5 repeat substantial parts of the proofs immediately afterward and in the figure captions. I suggest shortening the repeated calculations while retaining the explanation of the two signs and the distinction between actual and projected history probabilities.

### Reasons for the recommendation

The separation answers a substantial quantum information question about the operational cost of timely certification when classical storage is free. The construction and converse together establish a result of sufficient interest for Quantum. The manuscript is candid about the large dimensions, demanding witness precision and extremely small persistence constants. These restrict practical applications while leaving the asymptotic conclusions meaningful. I found no scientific defect requiring revision and regard the suggested clarifications as editorial improvements.

[Author responses to v4](responses.md) · [Verification](../verification/README.md)
