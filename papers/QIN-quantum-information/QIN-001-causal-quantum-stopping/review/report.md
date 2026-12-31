# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The manuscript asks how much coherent memory an observer needs to certify, from emitted radiation alone, that a repeatedly applied channel has reset its input to equilibrium. For a constructed family with K^4 = D, every isolated deadline admits an optimal detector with only classical storage, yet attaining the optima at collisions two and three together forces a register of dimension above m^2/2, with m at least d/8704, with probability above 1/32 on the input u_A. The paper then gives near-matching peak bounds, stability estimates, a system-only witness, a random-clock version, and appendices on late compression and accuracy scales.

### Assessment

I tried to break the lower bound by letting private histories pool. The critical inference is in Theorem 5.1: optimality at two confines the pooled survivor to the exchange graph, and optimality at three removes failure mass from Q. Both are support conditions on positive operators, so they pass to almost every private component. The whole Q-P cross block must then sit in success, giving delta^2 at most 4s'/g per component and a mean of at most 4h/g. Corollary 4.1a converts this into rank. Cancellation between histories cannot evade the argument, because it is applied before pooling. The separation also needs the isolated third deadline to be classical. There the partner weight in X must fit within the stationary component, which reduces to g at most 1296 lambda_F^2 x. This holds throughout the stated range, though narrowly at d = 8704m. I also reworked by hand the stationarity and return estimates of Theorem 4.3, the constants in Theorems 5.2 and 7.1 and Corollary 5.3, the two-sided bound of Theorem 6.1, the counting in Theorem 8.6, and the main steps of Appendices A to C. I found no error. I did not check the cited theorem and equation numbers against their sources, nor the measurable selection arguments of Appendix D in detail.

The simultaneously optimal detector, its d^2-1 bound and the optimal mean time (Theorem 2.3) are credited to Aurelien Pelissier, the single-deadline decomposition to Hirche and Raginsky, and incompatibility of successive cuts for a fixed strategy to Bisio et al. The new contribution is that incompatibility survives when the detector may be redesigned freely, with cost matching the general upper bound in order. This is a real conceptual advance and suits Quantum. The example is highly engineered and its constants are extreme, but the authors say so candidly.

### Major comments

1. The scope of the random-clock result needs clarification. The abstract does not say that cumulative storage is evaluated on u_A, or that idle steps emit a sector record (Definition 8.1). Conversely, the lower bound may be more general than stated. With zero delay, I see no essential use of the sector record in Lemma 8.3, whose inequalities appear to hold for identity idles; the record seems necessary only for classical attainability at an isolated calendar deadline in Proposition 8.2. Please state which parts of Theorem 8.6 survive without it. Moreover, omega dominates (m/d)u_A and m/d is at least 1/8704, so the lower bounds on integrated cost should transfer to the equilibrium input with only a constant loss. The text gives only the corresponding upper estimate. This is a question of scope, not an error.

2. The central result is hard to extract. A reader must combine Theorems 4.3, 5.1 and 6.1 while passing many secondary estimates. Please place one self-contained theorem in the introduction giving the family, the classical isolated optima, the simultaneous lower bound and the test input, and separate it explicitly from the credited results. The same passage should give the cost in qubits, about 2 log2 d minus 27, and note that the threshold exceeds d only for d above roughly 1.4 x 10^8. These facts now appear only after Theorem 5.1.

### Minor comments

1. The public-label remark in Section 2 assumes two deadlines and a constant c > 0, but no channel satisfying the hypothesis is exhibited. Add an example or shorten the remark, which the main proof does not use.

2. The entanglement bound after Theorem 5.1 relies on near-minimizing measurable refinements constructed only in the proof of Theorem 8.5. A short preliminary lemma would remove the forward dependence.

3. Notation is overloaded: D_i has different meanings in Appendices A, B and C, H denotes both a graph density and a time separation, and B_k is a mass while B is a sector.

4. Theorem 7.1 should state within the theorem that the channel, dilation and emission access are trusted and that announcements need not be exact resets.

### Reasons for the recommendation

The main separation is new, and its proof withstood my attempts to circumvent it through private pooling, mixed registers and alternative decompositions. The peak bound and stability results show that it is not an artifact of a crude estimate. My reservations concern the stated scope of the clock result and the accessibility of a long paper, and both can be addressed without new research. I would support publication once the assumptions and input dependence of Theorem 8.6 are clarified, the main theorem and credited results are set out in the introduction, and the minor points are corrected.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Accept

### Summary

The manuscript studies the coherent memory required to certify stationary replacement by monitoring successive emissions from a quantum channel. The fixed-target replacement coefficient specializes a decomposition credited to Hirche, and the simultaneous optimal stopping construction and its general dimension bound in Theorem 2.3 are credited to Pelissier. The principal new contribution is a family of channels for which every isolated deadline admits a classical optimal detector, yet attaining two consecutive optima requires coherent dimension of order d squared. The paper establishes robustness estimates, proposes observable witnesses of this cost and derives cumulative storage bounds for a random collision clock. The appendices develop complementary results on late compression, register loss and the accuracy required at nearby observations.

### Assessment

I find the separation scientifically interesting and substantial enough for Quantum. The freedom to redesign the detector subject only to its public operations makes the converse considerably more demanding than the incompatibility of memory minima for a fixed strategy described by Bisio et al. I tried to circumvent Theorem 5.1 by refining the second survivor into pure contributions and arranging cancellation across private histories. The proof convincingly excludes this possibility. At the second optimum, positivity confines almost every contribution to the exchange graph. At the third optimum, zero pooled failure mass in Q forces the failure cross block to vanish separately on almost every contribution. Consequently success must carry the entire cross block, and its mean available P mass is only h conditional on survival. The resulting second moment bound on the discrepancy, combined with Corollary 4.1a, gives the stated probability estimate. I also checked the complementary construction in Theorem 4.3. The independent bit sign restores the required averaged partner density, while the opposite cross blocks cancel for each paired member individually. This distinction is essential to the separation.

The extensions appear sound. In Section 5.1 the comparison of event amplitudes under projection keeps the actual continuation fixed, addressing the possibility that projection changes the subsequent decision. The determinant argument and coordinatewise interpolation in Theorem 6.1 give complementary bounds on the attainable savings. Theorem 7.1 appropriately limits the interpretation of the scores to trusted dynamics. In Lemma 8.3, pinching the frozen aggregate controls the effect of idles, and retaining the combined Q and P sector preserves the cross block needed for the argument. Theorem 8.6 correctly distinguishes summing costs over different runs from establishing uninterrupted storage. I checked the limiting positive block comparison in Appendix A, the common positive lower bound in Appendix B and the use of idle P mass in Appendix C. The very restrictive accuracy and clock conditions are candidly reported. I did not independently verify the cited literature or recalculate every rounded numerical constant.

### Minor comments

1. In Lemma 8.3, please specify explicitly that X_nu is obtained by tracing out the physical memory after projecting and normalizing the pure vector, with zero-weight terms omitted. This would help readers follow the subsequent argument in Theorem 8.5, where the rank of this generally mixed density matters.

2. In the proof of Theorem C.2, it would help to display the remaining contribution from the returning preparation after transferring the stationary completion to failure. It is the sum of the preparation with weight beta_1 P_k minus eta and the Q preparation with weight eta w, both with reference marginal D_v. This makes positivity and the accounting of the additional Q mass particularly easy to check.

3. Appendix D develops the measurable instrument construction with a fixed register width. Please add a sentence explaining how to separate the next outcomes by their finite output dimensions and combine their trace measures when the widths are unbounded across histories. The countable partition argument in Section 3 appears sufficient, but its application to the instrument densities deserves an explicit connection.

### Reasons for the recommendation

The manuscript establishes a convincing worst-case separation with a matching general upper order, despite unrestricted private classical records and considerable freedom in the detector design. The construction and converse together provide a useful contribution to quantum information theory. The small coefficients and stringent precision requirements limit immediate experimental relevance, but the paper describes those limitations accurately. I found no substantive mathematical error requiring revision. The suggested clarifications could be incorporated during preparation for publication.

[Review history](run.md) · [Literature framing](literature-framing.json) · [Continuity](prose-review.json) · [Verification](../verification/README.md)
