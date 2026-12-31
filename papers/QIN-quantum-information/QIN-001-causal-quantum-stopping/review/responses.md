# Referee comments and author responses

## Journal-style review of v4

The following comments remain open. Only the publication record has changed since this review. The scientific text and bibliography are unchanged.

[Referee reports](report.md) · [Automated technical assessments](assessments.md)

### Referee 1 · Minor revision

**Major comment 1 · Open**

The size of the effect should be stated plainly. Since d/m is at least 8192, the guaranteed dimension N/2 corresponds to about 2 log2 d - 27 qubits, and it exceeds d itself only when d is above roughly 10^8. The expression 2 log2 d + O(1) in the Introduction hides this. This is a matter of presentation, not an error. Please give the offset and explain which condition fixes the ratio 8192. The exact bound in Theorem 6.1 is already nontrivial when 8h < g, that is d/m > 392, so the ratio seems to be set by the robust estimate or by positivity margins elsewhere. A short remark would suffice.

**Major comment 2 · Open**

The integrated bounds in Theorem 8.6 are derived by an unnecessarily weak route. The proof selects one good pair of observations and sums the cost over a single interval of about 10^-20 tH cuts. Integrated cost, however, does not require the same runs to carry the burden. Applying Theorem 8.5 at every good k in the window and keeping only its first cut gives probability at least 10^-7 at each. With the stated eta = 10^-26, all but about 0.005/a of the at least 1/(2a) starting cuts are good. This appears to improve the constants in all three integrated inequalities by more than twenty orders of magnitude. Freezing is needed only for the persistence statement. Please adopt or address this argument, and state that persistence beyond a single cut is guaranteed only for a below about 10^-23.

**Major comment 3 · Open**

The proof of Theorem 4.3 is too compressed for a result on which everything else depends. The policies for the seven initial sectors are scattered through brief sentences, and the treatment of T_0 must be reconstructed. Please add a table listing, for each initial sector and cut, the survivor, the released success and the memory required, together with the parameter inequalities used. The argument is sound, but a reader should not have to rebuild it.

**Minor comment 1 · Open**

For exact detectors, Theorem 6.1 implies the probability statement of Theorem 5.1 with a better constant: histories with r at most N/2 have conditional probability at most 112/1031. Please say so and present Theorem 5.1 as the robust version.

**Minor comment 2 · Open**

The paragraph 'Rank on the graph' interrupts the description of the model in Section 4 but is essential to Theorem 8.5. It should be a numbered corollary of Lemma 4.1.

**Minor comment 3 · Open**

Notation is overloaded. In particular, h is both a sector mass and a history index, r_i is a probability in Section 7 and a dimension in Section 8, W is both a channel and a score, and L has at least four meanings.

**Minor comment 4 · Open**

The abstract should indicate that the system-only witness needs a score within 10^-6 of its ideal value 1/512.

**Minor comment 5 · Open**

The discussions of equation (24) of the memory-cost paper and of the Aldous-Diaconis construction are repeated almost verbatim in the Introduction and later sections. One occurrence of each is enough.

**Minor comment 6 · Open**

Theorem 2.3 is attributed to an unpublished monograph. Please make that source accessible or state precisely which parts of the proof given here are new.

### Referee 2 · Minor revision

**Minor comment 1 · Open**

Please identify collisions two and three explicitly in the abstract. Other consecutive pairs can be attained classically, including three and four. Also qualify the minimum cumulative cost by the near-optimal mean stopping requirement and the input u_A. Without the timing constraint the integrated cost can vanish.

**Minor comment 2 · Open**

In Appendix C.1, the assertion that words with at least two jumps have zero Q,P cross block invokes Lemma 8.3, whose projection had excluded T_0. The assertion remains correct for the unprojected vectors used here. Please add that the B part of theta_0 is a linear combination of u_B and s_0, on both of which E and T agree, and its X part is proportional to u_X.

**Minor comment 3 · Open**

In Proposition 8.2, combine equations (8.4) and (8.5) into one numbered multiline identity. The first line currently reads as a complete equality omitting the two survivor terms central to the subsequent estimates.

## Earlier consolidation decisions

The first audit compared 80 recommendations with manuscript v3. Its ten revision requests overlapped on four changes. We also considered suggestions that did not become mandatory requests.

| Evidence | Treatment in v4 |
|---|---|
| Round 6 | A two-state example shows that arbitrary replacement can have positive weight while stationary replacement has none. |
| Rounds 12 and 15 | A graph-supported rank estimate follows the exchange lemma. It reappears in the argument about lasting storage. |
| Round 14 | The complementary direction of the survivor-tree construction now explicitly respects measurable register caps. The quadratic theorem states the dimension threshold and floor choice together. |
| Round 20 | An identifiable private rejection can be pooled with recoveries. The acceptance map must restore all correlations before the third decision. The threshold is sufficient. Appendix B shows why a small product fidelity alone cannot upper bound selectable mass by a vanishing quantity. |
| Round 8 | We restored the small-increment tolerance with a matching order obstruction. We also recovered the random collision clock, integrated storage and the two accuracy scales, after direct checks of the archived proofs and of the earlier calendar exposition. |

The clock result was initially held because the manuscript lacked its definitions and proof. Two focused proof reviews supported recovery. We retained conservative constants. The proof freezes each history at its first violation. The event concerns the same runs across the interval. Conditional entanglement is evaluated on the entangled test. Counting memory on the maximally mixed sector input uses the identical distribution of private histories.

The first v4 referees suggested clarifying finite dimension per history, measurable choice on each width stratum, the actual conditioning record, the idle operation, the late compression hypotheses and the calendar notation. The final revision also removed a duplicate figure reference and aligned the frozen-history estimate. The substantive numerical examples have no empirical interpretation.

[Initial audit](../research-archive/v4/before.json) · [Proof checks](../research-archive/v4/proof-checks.json) · [First manuscript pass](first-pass.json) · [Technical assessments](votes.json)
