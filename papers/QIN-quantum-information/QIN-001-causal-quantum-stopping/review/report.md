# Referee reports

Optimal reset times and the quadratic cost of quantum memory

GTT-QIN-001 · Target journal *Quantum*

These automated reports were prepared in separate sessions on the same manuscript. No referee saw the other reports or earlier verdicts. Some models also contributed to the work. The journal did not commission these reports.

## Referee 1 · Claude Opus 5.6

**Recommendation**  Minor revision

### Summary

The manuscript asks how much coherent memory an observer of successive collision emissions needs in order to certify exact equilibrium as early as possible, when classical records are free. The causal optimal detector with register at most d^2-1 (Theorem 2.3) and the public-label comparison in Section 2 are credited to Pelissier. The new contribution is a unital channel with K^4=D that has a classical optimal detector at every isolated deadline, yet forces a register above m^2/2 with probability above 1/32 on u_A when the second and third optima are both attained (Theorems 4.3 and 5.1). Further results treat stability, peak dimension, a witness on the system alone and a random collision clock.

### Assessment

I concentrated on the passage from pooled optimality to a constraint on every private decomposition, where such a converse is most likely to fail. Optimality at two fixes the pooled survivor to alpha R, so positivity places almost every pure component on the range of G. Zero pooled failure in Q then sends the whole Q,P block to success. Its norm sqrt(hg) delta/2 is at most sqrt(h s'), and averaging s' to h gives a mean of delta^2 at most 4h/g, whereas a register of dimension at most N/2 forces delta at least 1/2 by Corollary 4.1a. The inference holds, also for labels the detector never records, because the continuation is unchanged. I tried to defeat it with the isolated-deadline strategy, but the cancelling partner needs weight in X, which G_2 = alpha R excludes. I also checked stationarity, positivity of theta_0 and the pairing condition on kappa, and recomputed the margins in Theorem 5.2, Corollary 5.3, Theorem 7.1 and Lemma 8.4. I found no error.

The result merits publication in Quantum. The detector may be redesigned freely, and the cost still matches the general upper bound in order. The channel is engineered, the coefficient is about 10^-8, and the cost disappears if the observer forgoes the third optimum. These limits are disclosed and do not weaken the existence claim. I did not check the measurable-selection arguments in Appendix D and Theorem 8.5 in detail, nor consult the cited works, so my view of novelty relies on the manuscript's account.

### Major comments

1. The entanglement statements need a clearer resource interpretation. Section 8.1 conditions the entanglement of formation on all outcomes produced, including those the detector has erased. By convexity this average is at least the entanglement conditional on the retained record, so the stated lower bound concerns the larger quantity and does not directly bound what the detector holds given its own record. This is a question of scope, not an error. At a single cut the proof appears to work with the retained record alone, since any pure refinement of that state has the same continuation. Please state this stronger version for equation (5.2) and the last bound of Theorem 8.6 if you agree, and explain that the first-violation argument in Theorem 8.5 uses the full nested history.

2. Section 7 quantifies errors in the measured probabilities but not in the dynamics, although the witness assumes the channel and its dilation exactly. With tolerances near 10^-9 per quantity, this assumption carries much of the conclusion. Please add a short contraction estimate converting an error per collision into a change of each score. It should be stated for the dilation, not only for K, because the detector acts on the emissions. Otherwise, say explicitly that the theorem is a certification result for exactly known dynamics.

3. The proof of Theorem 5.1 is correct but too compressed for the central result, while secondary material receives much more space. Please display the free Q,P block of one normalized component, identify its norm with delta, and separate the componentwise statements from the averaged ones. The persistence interval in Theorem 8.5 exceeds one cut only for a below about 10^-23. Moving that part to an appendix and keeping the cumulative bound in the main text would make the argument easier to follow.

### Minor comments

1. Theorem 2.3 and the public-label remark are credited to Pelissier without a bibliographic entry. Please give a reference or state that the material is unpublished.

2. The public-label remark in Section 2 opens with two nearly identical sentences and is not used in the lower bound. It would fit better in an appendix.

3. Several symbols are overloaded, notably G and G_i, H as a density and as a number of steps, v as a vector, history and error, and q and q_i. A notation table covering Sections 4 to 8 would help.

4. The abstract should mention that a classical detector can attain the second optimum at a cost of only 7/128 of a collision in mean waiting time on u_A.

5. In Definition 4.2, state immediately that E-T vanishes on the output of V. This fact underlies both K^4=D and the pooled cancellation.

6. Section 7 evaluates the classical comparison policy only for the population score. Please give its terminal score as well.

### Reasons for the recommendation

The central lower bound withstood my attempts to break it, and the separation between isolated and consecutive deadlines is a clear conceptual advance with appropriately qualified claims. The requested changes concern the meaning of the entanglement bounds, the trusted-dynamics assumption and the presentation of the main proof. None requires a new construction or alters the principal theorems. I would support publication once the conditioning convention is clarified, the witness is given either a dilation-error estimate or an explicit restriction, and the proof of Theorem 5.1 is expanded.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

**Recommendation**  Accept

### Summary

The manuscript studies the coherent memory needed by an observer of successive channel emissions to certify exact equilibrium at optimal stopping times. For every system dimension d >= 131072, it constructs a unital channel that resets in four collisions and admits a classical optimal detector for each deadline separately. Attaining the second and third optima together requires a register of dimension quadratic in d with positive probability on a specified input. The paper also bounds the savings obtainable through private classical records, derives experimentally accessible memory witnesses under trusted dynamics, and establishes cumulative storage bounds for a random collision clock.

### Assessment

The main contribution is the separation between isolated and simultaneous optimality. The manuscript credits the fixed-target decomposition to the framework of Hirche, the realization of dominated operations to Raginsky, and the causal construction and general upper bound in Theorem 2.3 to Aurelien Pelissier. The distinction from the fixed-strategy memory problem of Bisio et al. is substantial. Here the observer can redesign the entire strategy subject to its induced public operations. I find the resulting converse interesting and sufficiently important for Quantum. I checked in particular whether private labels could preserve the cancellation used in Theorem 4.3 after an optimal second announcement. In the isolated construction the two independent signs reproduce the desired ensemble while the equality kappa sqrt(63)/16 = alpha sqrt(hg) cancels the cross block within each member. At simultaneous optimality, positivity of the decomposition of G_2 in equation (5.1) excludes any X mass almost everywhere. Likewise, zero pooled failure mass in Q forces each failure cross block to vanish. Positivity then gives the mean square discrepancy bound 4h/g in Theorem 5.1. Corollary 4.1a converts this into the claimed dimension bound without imposing reset on individual private outcomes. This is the decisive inference, and it holds.

I also checked the potential difficulty that projection onto B changes subsequent decisions. The use of the same continuation effect before and after projection in Theorem 5.2 controls precisely this change and justifies the reuse of equation (5.5) in Section 7. The missing-direction estimate and the complementary construction in Theorem 6.1 are convincing. In Section 8 the important point is that Lemma 8.3 bounds cross norms before summing over private components. Conditioning the detector on a measured collision count would have left a serious gap here. The pinched aggregate argument avoids that assumption, and the counting of good starting cuts in Theorem 8.6 does not require independence. I checked the eventual positivity on each fixed label in Appendix A, the selectable failure calculation in Appendix B, and the stationary completion of the extra failure in Theorem C.2. The latter establishes sharpness for two observations with unrestricted earlier storage, as claimed. Appendix D supplies the measurable instrument completion needed in Proposition 3.1. I did not independently verify the cited literature or recompute every rounded numerical estimate.

### Minor comments

1. In the sampling discussion in Section 7, qualify the statement that the penalty events have zero probability at optimality by specifying the population test. For the terminal test the quantity t_2 - 8d_2 vanishes in expectation but its empirical contribution fluctuates considerably. Making this distinction explicit would help explain the striking difference in sample requirements. The subsequent variance calculation already treats this correctly.

2. In the opening paragraph of the proof of Theorem C.2, specify that both dilation alternatives distinguish A from its orthogonal complement. The statement that both record the initial sector in orthogonal subspaces could suggest that the idle also distinguishes Q from P. Definition 8.1 deliberately combines them. The coarser distinction suffices for the projection used here.

### Reasons for the recommendation

The construction and converse establish a substantial worst-case separation despite unrestricted private classical storage. The paper is unusually candid about the large dimensions, small coefficients, stringent accuracy requirements and distinction between cumulative and uninterrupted storage. These qualifications matter for interpreting the physical significance of the results and leave the mathematical contribution intact. The two suggested clarifications concern exposition and require no change to the results. I see no scientific obstacle to publication.

[Review history](run.md) · [Section assessments](literature-framing.json) · [Verification](../verification/README.md)
