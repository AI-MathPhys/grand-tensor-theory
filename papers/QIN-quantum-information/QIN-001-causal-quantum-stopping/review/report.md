# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 v4 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports. The Gemini 4 Neon report is pending. No recommendation is attributed to it.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The manuscript asks how much emitted radiation an observer must store coherently to certify, as early as possible, that an open system has reset to its stationary state independently of any reference. The simultaneous optimality of one causal detector (Theorem 2.3) is credited to earlier work and reproved. The new contribution is a family of unital channels with K^4 = D for which every isolated deadline has a classical optimal detector, while attaining the second and third optima together forces a register of order d^2 with probability bounded below (Theorems 4.3 and 5.1). Further results bound the possible savings, give reference-free witnesses, treat a random collision clock, and give a sufficient condition for late compression.

### Assessment

I find the central claim correct and of interest to Quantum. It separates memory needed at one deadline from memory needed for consecutive deadlines, and the lower bound ranges over all detectors, including those with private records and discards. The family is highly engineered, so the value is conceptual rather than a statement about typical dynamics, which the authors largely acknowledge. The step I tried hardest to break is the passage from the pooled survivor to individual private histories in Theorem 5.1. A detector might evade the bound by reserving weight in X to cancel the Q,P block, by hiding structure in discarded systems, or by exploiting the projection onto B. None of these works. Exact optimality at the second deadline leaves alpha R, whose support excludes X; discards are resolved into pure columns with the continuation unchanged; and the projection costs only the square root of the exterior mass. The inequality for delta, Lemma 4.1 and the rank comparison then combine as stated, and I reproduce the constant 0.365.

I also checked stationarity and K^4 = D, the cancellation at the isolated third deadline, both directions of Theorem 6.1, the score algebra in Theorem 7.1, and the main estimates of Section 8 and the appendices. I found no error. I read the measurable-selection arguments in Proposition 3.1 and Theorem 8.5 only for plausibility, and did not consult the cited sources, including the unpublished monograph.

### Major comments

1. The size of the effect should be stated plainly. Since d/m is at least 8192, the guaranteed dimension N/2 corresponds to about 2 log2 d - 27 qubits, and it exceeds d itself only when d is above roughly 10^8. The expression 2 log2 d + O(1) in the Introduction hides this. This is a matter of presentation, not an error. Please give the offset and explain which condition fixes the ratio 8192. The exact bound in Theorem 6.1 is already nontrivial when 8h < g, that is d/m > 392, so the ratio seems to be set by the robust estimate or by positivity margins elsewhere. A short remark would suffice.

2. The integrated bounds in Theorem 8.6 are derived by an unnecessarily weak route. The proof selects one good pair of observations and sums the cost over a single interval of about 10^-20 tH cuts. Integrated cost, however, does not require the same runs to carry the burden. Applying Theorem 8.5 at every good k in the window and keeping only its first cut gives probability at least 10^-7 at each. With the stated eta = 10^-26, all but about 0.005/a of the at least 1/(2a) starting cuts are good. This appears to improve the constants in all three integrated inequalities by more than twenty orders of magnitude. Freezing is needed only for the persistence statement. Please adopt or address this argument, and state that persistence beyond a single cut is guaranteed only for a below about 10^-23.

3. The proof of Theorem 4.3 is too compressed for a result on which everything else depends. The policies for the seven initial sectors are scattered through brief sentences, and the treatment of T_0 must be reconstructed. Please add a table listing, for each initial sector and cut, the survivor, the released success and the memory required, together with the parameter inequalities used. The argument is sound, but a reader should not have to rebuild it.

### Minor comments

1. For exact detectors, Theorem 6.1 implies the probability statement of Theorem 5.1 with a better constant: histories with r at most N/2 have conditional probability at most 112/1031. Please say so and present Theorem 5.1 as the robust version.

2. The paragraph 'Rank on the graph' interrupts the description of the model in Section 4 but is essential to Theorem 8.5. It should be a numbered corollary of Lemma 4.1.

3. Notation is overloaded. In particular, h is both a sector mass and a history index, r_i is a probability in Section 7 and a dimension in Section 8, W is both a channel and a score, and L has at least four meanings.

4. The abstract should indicate that the system-only witness needs a score within 10^-6 of its ideal value 1/512.

5. The discussions of equation (24) of the memory-cost paper and of the Aldous-Diaconis construction are repeated almost verbatim in the Introduction and later sections. One occurrence of each is enough.

6. Theorem 2.3 is attributed to an unpublished monograph. Please make that source accessible or state precisely which parts of the proof given here are new.

### Reasons for the recommendation

The main separation is new relative to the results the paper credits to others, holds against all detectors, and survived my attempts to find a counterexample or a gap. My requests concern the quantitative reading of the asymptotic claims, a simple strengthening of Theorem 8.6, and the readability of the key construction. None calls the principal theorems into question or requires a new line of research. I would support publication once the constants are stated openly, the integrated bound is revised or the present route justified, and the proof of Theorem 4.3 is laid out so that it can be checked directly.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Minor revision

### Summary

The manuscript studies the coherent memory needed to certify exact equilibration by monitoring successive emissions of a quantum channel. It credits Pelissier with the simultaneous stopping optimum and the upper bound of d^2-1 on register dimension, reproduced in Theorem 2.3. The principal new result is a family of unital channels that equilibrate in four collisions and admit classical optimal detectors at every isolated deadline, yet require quadratic register dimension to attain the second and third optima together. Further results quantify the savings from private records, give a terminal measurement witnessing the memory requirement, and establish lower bounds on uninterrupted storage under a random collision clock.

### Assessment

I find the separation significant for Quantum. The incompatibility of memory minima for a fixed strategy credited to Bisio et al. leaves considerable freedom here, since even the strategy can change provided the public operations remain correct. I tried to defeat Theorem 5.1 by splitting the second survivor into low-rank contributions whose terminal coherences cancel. Theorem 4.3 shows precisely how this works at the isolated third deadline. The two independent signs reproduce the required ensemble average while preserving cancellation within each pair. At joint optimality, positivity confines almost every survivor to the graph and excludes the compensating X contribution. Moreover, zero pooled failure mass in Q forces the failure cross block to vanish almost everywhere. Consequently the conditional mean of delta squared is at most 4h/g. Lemma 4.1 and the kernel test then bound the fraction of survivors using dimension at most N/2 by 16h/g, already sufficient for the exact claim. The perturbation argument correctly keeps the continuation fixed when comparing projected and original event amplitudes. I also checked the two contractions leading to the stronger deficit estimate in Theorem 6.1.

The terminal witness in Theorem 7.1 uses the stopping record effectively. Including runs stopped at three in d_2 permits the free channel contrast to be used there. The limitations concerning trusted dynamics and precision are clearly stated. In Section 8 the crucial inference is from storage at individual cuts to storage on the same runs. Lemma 8.3 justifies selecting the first violation because pinching the aggregate leaves a change bounded by twice the jump probability per step, and the selected histories still have a common final observation. Theorem 8.5 then charges the discarded Schmidt weight against the entropy bound. In Appendix A the strictly positive limiting difference on each four-direction support supplies the continuation condition that separate rank bounds would miss. The selectable mass in Appendix B follows from the common lower bound A_i/2. In Appendix C.2 the two-dimensional reference support explains the 2d storage bound, and the returning preparation completes the excess failure to a stationary multiple. I did not independently verify the cited priority claims, including the unpublished monograph, or recompute every numerical tolerance.

### Minor comments

1. Please identify collisions two and three explicitly in the abstract. Other consecutive pairs can be attained classically, including three and four. Also qualify the minimum cumulative cost by the near-optimal mean stopping requirement and the input u_A. Without the timing constraint the integrated cost can vanish.

2. In Appendix C.1, the assertion that words with at least two jumps have zero Q,P cross block invokes Lemma 8.3, whose projection had excluded T_0. The assertion remains correct for the unprojected vectors used here. Please add that the B part of theta_0 is a linear combination of u_B and s_0, on both of which E and T agree, and its X part is proportional to u_X.

3. In Proposition 8.2, combine equations (8.4) and (8.5) into one numbered multiline identity. The first line currently reads as a complete equality omitting the two survivor terms central to the subsequent estimates.

### Reasons for the recommendation

The manuscript establishes a substantial worst-case separation under generous allowances for private processing. The explicit classical policies and the lower bound over all compatible refinements make the result particularly convincing. The clock extension adds a meaningful duration statement, with appropriately candid discussion of its small constants. I found no substantive error requiring a change to the conclusions. I recommend publication after the limited clarifications above.

[Response log](responses.md) · [Technical assessments](assessments.md) · [Verification](../verification/README.md)
