# Response to the two referees of v4

**Target journal** *Quantum* · **Revision** v5

We thank both referees. The largest change concerns the difference between the memory paid for over many runs and the memory carried without interruption on a single run. We give each original comment below with the corresponding revision. The [new referee reports](report.md) evaluate the revised text independently.

[Original reports](v4-referees.json) · [Original manuscript and supporting records](https://github.com/AI-MathPhys/grand-tensor-theory/tree/5411a21b0dfc39e4f4fbdf3c4086c32cd62f0edf/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping)

## Referee 1 · Claude Opus 5.6

### R1 major 1

> The size of the effect should be stated plainly. Since d/m is at least 8192, the guaranteed dimension N/2 corresponds to about 2 log2 d - 27 qubits, and it exceeds d itself only when d is above roughly 10^8. The expression 2 log2 d + O(1) in the Introduction hides this. This is a matter of presentation, not an error. Please give the offset and explain which condition fixes the ratio 8192. The exact bound in Theorem 6.1 is already nontrivial when 8h < g, that is d/m > 392, so the ratio seems to be set by the robust estimate or by positivity margins elsewhere. A short remark would suffice.

**Response**  The introduction now converts the threshold into qubits with the exact offset 1 + 2 log₂(d/m), between 27 and 27.18, and states when the threshold exceeds d. After Definition 4.2 we explain the use of 8192 in the robust estimate and distinguish the much weaker condition d/m > 392 for the exact clipped bound. Neither cutoff is presented as optimal.

### R1 major 2

> The integrated bounds in Theorem 8.6 are derived by an unnecessarily weak route. The proof selects one good pair of observations and sums the cost over a single interval of about 10^-20 tH cuts. Integrated cost, however, does not require the same runs to carry the burden. Applying Theorem 8.5 at every good k in the window and keeping only its first cut gives probability at least 10^-7 at each. With the stated eta = 10^-26, all but about 0.005/a of the at least 1/(2a) starting cuts are good. This appears to improve the constants in all three integrated inequalities by more than twenty orders of magnitude. Freezing is needed only for the persistence statement. Please adopt or address this argument, and state that persistence beyond a single cut is guaranteed only for a below about 10^-23.

**Response**  We adopted the first-cut argument in Theorem 8.6. For 0 < a ≤ 1/25, the observation window contains at least 1/a − 2 integer starts. The aggregate error budget rules out at most 0.005/a of them. We use the conservative count 0.91/a. Charging the first cut of every qualifying pair yields explicit factors 9.1 × 10⁻⁸ for excess dimension and logarithmic storage and 9.1 × 10⁻¹⁶ for entanglement in (8.14). This removes the short-interval factor from all three bounds. The argument uses Theorem 8.5 for each pair and makes no independence assumption. Following the same run remains essential for persistence. We give necessary and sufficient scale bounds for the guaranteed interval to cover more than one cut.

### R1 major 3

> The proof of Theorem 4.3 is too compressed for a result on which everything else depends. The policies for the seven initial sectors are scattered through brief sentences, and the treatment of T_0 must be reconstructed. Please add a table listing, for each initial sector and cut, the survivor, the released success and the memory required, together with the parameter inequalities used. The argument is sound, but a reader should not have to rebuild it.

**Response**  Table 1 displays all seven initial sectors, the survivors at four cuts, the common success increments and the unique coherent entry. The proof explains how to thin the replacement on Y and how two successive returns to T₀ supply the desired subdensities. Both domination chains and the numerical margin are explicit.

### R1 minor 1

> For exact detectors, Theorem 6.1 implies the probability statement of Theorem 5.1 with a better constant: histories with r at most N/2 have conditional probability at most 112/1031. Please say so and present Theorem 5.1 as the robust version.

**Response**  After Theorem 6.1 we bound the conditional low-dimension probability by 112/1031 using the clipped deficit. We explain how this improves Theorem 5.1 for exact attainment and why Theorem 5.1 is still needed for perturbed survivors.

### R1 minor 2

> The paragraph 'Rank on the graph' interrupts the description of the model in Section 4 but is essential to Theorem 8.5. It should be a numbered corollary of Lemma 4.1.

**Response**  We moved the rank calculation next to Lemma 4.1, made it Corollary 4.1a and cited it in the persistence proof. The principal theorem numbers are unchanged.

### R1 minor 3

> Notation is overloaded. In particular, h is both a sector mass and a history index, r_i is a probability in Section 7 and a dimension in Section 8, W is both a channel and a score, and L has at least four meanings.

**Response**  We changed the history index to ν in the freezing argument, used π for joint probabilities and calligraphic S for the measurement scores. The calendar span is now ℓ. We also separated the notation for a generic Choi map, a residual channel and the block map in Definition 4.2.

### R1 minor 4

> The abstract should indicate that the system-only witness needs a score within 10^-6 of its ideal value 1/512.

**Response**  The abstract gives both the ideal score and the sufficient threshold for trusted dynamics. These are population expectations.

### R1 minor 5

> The discussions of equation (24) of the memory-cost paper and of the Aldous-Diaconis construction are repeated almost verbatim in the Introduction and later sections. One occurrence of each is enough.

**Response**  We shortened the two precedents in the introduction. Sections 2 and 3 give the detailed comparisons with the classical stopping rule and the fixed-strategy example.

### R1 minor 6

> Theorem 2.3 is attributed to an unpublished monograph. Please make that source accessible or state precisely which parts of the proof given here are new.

**Response**  Before Theorem 2.3 we state that neither the theorem nor its purification recursion is claimed as new. We reproduce the argument for the specified dilation, credit the unpublished monograph and identify the lower bound over private decompositions as the contribution.

## Referee 2 · ChatGPT (GPT-6.3 Astra)

### R2 minor 1

> Please identify collisions two and three explicitly in the abstract. Other consecutive pairs can be attained classically, including three and four. Also qualify the minimum cumulative cost by the near-optimal mean stopping requirement and the input u_A. Without the timing constraint the integrated cost can vanish.

**Response**  The abstract names collisions two and three. It specifies a near-minimum mean stopping time and a uniform input on sector A for the integrated cost. The unconstrained observer can instead wait until the fourth collision.

### R2 minor 2

> In Appendix C.1, the assertion that words with at least two jumps have zero Q,P cross block invokes Lemma 8.3, whose projection had excluded T_0. The assertion remains correct for the unprojected vectors used here. Please add that the B part of theta_0 is a linear combination of u_B and s_0, on both of which E and T agree, and its X part is proportional to u_X.

**Response**  Appendix C.1 now checks the previously omitted initial sector T₀. Its first preparation has a B block in the span of u_B and s₀ and a uniform X block. The second jump therefore creates no terminal cross block. Considering the final two jumps covers longer words.

### R2 minor 3

> In Proposition 8.2, combine equations (8.4) and (8.5) into one numbered multiline identity. The first line currently reads as a complete equality omitting the two survivor terms central to the subsequent estimates.

**Response**  Proposition 8.2 displays all four survivor contributions in one aligned, numbered identity. The terms from the second and third collisions can no longer be read as a separate equation.

## First reread of v5

Both initial assessments recommended minor revision. The following clarifications were made before the independent final reread. The [first reread](v5-first-read.json) is tied to its [own source](../research-archive/v5/first-read.tex).

### V5 R1 major 1

> The abstract and Introduction give a misleading impression of the persistence result. The abstract says that some runs require uninterrupted storage for detectors close to the minimum mean stopping time. In Theorem 8.6, close means an excess of at most 10^-26 mean collision spacings, the guaranteed probability is 10^-7, and, as the text after the proof concedes, the interval extends beyond a single cut only if a is at most about 1.6 x 10^-23. For any larger a the theorem certifies no duration. This is a valid scaling statement, not an error, but the abstract should say that it is asymptotic with extremely small constants, and the Introduction should give these numbers. The authors should also say which constants are conveniences and which are limited by the window mass B_k of order 10^-5.

**Response**  The abstract now qualifies persistence as asymptotic. The introduction gives the mean allowance, probability and necessary upper bound on a for an interval longer than one cut. The text following Theorem 8.6 distinguishes the small mass selected by the window from the conservative slack in the probability and tolerance constants.

### V5 R1 major 2

> Theorem 7.1 is correct, but calling 1/512 the ideal score invites misreading, because it is not the maximum. The theorem allows detectors that are not exact resets. Take one that keeps the full graph purification at collision two and, at collision three, leaves the entire P block as failure and accepts everything else. This is possible because the pooled cross block vanishes. Then b=alpha, o=z=0 and pi_3(P)=alpha g, so both scores equal 1/512+h/16, about 5 x 10^-5 above the stated ideal and some fifty times the 10^-6 margin. The authors should state this, describe 1/512 as the value for exact optimal detectors, and revise the precision discussion, which is needlessly pessimistic if the aim is only to witness memory.

**Response**  We reserve 1/512 for exact optimal detectors. After Theorem 7.1 the proposed inexact selection leaves the entire P block as failure. Both scores then equal 1/512 + h/16. Its margin over the threshold is more than fifty times the exact benchmark margin. The precision discussion states which detector it concerns.

### V5 R1 major 3

> The exposition obscures a good argument. The proof of Theorem 4.3 combines stationarity, K^4=D, the simultaneous policy, the T_0 selection and the isolated classical policy in one compressed passage. Separate lemmas would make it checkable by a wider readership. A short proof of the exact case of Theorem 5.1, placed before the perturbative version, would show the mechanism without the error bookkeeping.

**Response**  We retained the common theorem statement and divided its proof into named steps for stationarity, deadline bounds, simultaneous decisions, returns and the isolated policy. Table 1 and the return inequalities can now be read together. A short argument before Theorem 5.1 proves the exact case using the conditional second moment of the discrepancy.

### V5 R1 minor 1

> In Lemma 8.3 the quantity v=epsilon_k+2aL uses an undefined L, which recurs in the text after Lemma 8.4 and in Appendix C. It should evidently be the interval length ell. The symbol ell is also reused with other meanings in the proofs of Theorems 6.1, A.1 and C.2.

**Response**  The freezing delay is ℓ throughout Lemma 8.3, the window discussion and Appendix C.1, including every occurrence of the error term 2aℓ. Local variables in unrelated arguments are defined at their point of use.

### V5 R1 minor 2

> Theorem 5.1 bounds register dimension, not the entanglement held in the register. In the exact case, Corollary 4.1a with a standard entropy continuity bound appears to give average entanglement of order log N among survivors. A remark to this effect would strengthen the result, though I do not require it.

**Response**  We added an exact-case entanglement estimate before Theorem 5.1. At most 1/m + δ of the graph spectrum can lie on the largest m eigenvalues. The resulting entropy lower bound survives averaging over arbitrary pure refinements and is of order log N among surviving histories on the entangled test.

### V5 R1 minor 3

> The Introduction promises matching bounds on integrated cost. They match in order only, and the dimension bounds differ by a factor above 10^6.

**Response**  The introduction now explicitly states that the upper and lower bounds match in order and can differ substantially in their coefficients.

### V5 R1 minor 4

> Please state explicitly that N is roughly 10^-8 d^2 when the quadratic cost is first announced.

**Response**  We give the scale N ≈ 10⁻⁸ d² at first mention of the separation. The later discussion supplies the full ratio range and logarithmic offset.

### V5 R1 minor 5

> Proposition 12.457 of the unpublished monograph is cited repeatedly for the public-record condition. State it in full, since readers cannot consult it.

**Response**  We checked the original V158 text. Section 2 now states the two-deadline hypothesis, the bound on deficits and the isometry conclusion. A proof explains exactly where the requirement on the public first label enters.

### V5 R2 minor 1

> Lemma 8.3 defines v using 2aL, although L is undefined there. The telescoping argument gives 2a times the maximum freezing delay ell. Please correct this notation throughout Section 8 and the introduction to Appendix C. The subsequent estimates use the intended quantity, so this appears to be a typographical error.

**Response**  We corrected the three residual uses of L in 2aℓ. The revised argument uses the same delay symbol as the definition of the freezing interval.

### V5 R2 minor 2

> In the isolated construction of Theorem 4.3, clarify that uniform selection of the graph basis vector describes the decomposition of the normalized Choi density. On a general physical input the probabilities of the private labels can depend on that input. The corresponding explanation in Theorem 6.1 would be useful here as well.

**Response**  Theorem 4.3 now specifies that uniform graph weights describe the normalized Choi decomposition on the entangled test. The actual label probabilities may depend on the physical input.

### V5 R2 minor 3

> In Theorem 8.5, specify before invoking Lemma 8.3 that the pure refinements on histories violating the entanglement bound will be the near-minimizing ensembles constructed later in the proof. The weighted discrepancy can depend on the refinement. The lemma permits this choice, but the present order of exposition briefly obscures that point.

**Response**  The proof of Theorem 8.5 fixes the near-minimizing pure refinements before Lemma 8.3 is applied. The entropy and discrepancy bounds use those same refinements.

## Notes after the final reread

The [final reports](report.md) apply to the published repository PDF. Referee 1 recommends minor revision and Referee 2 recommends acceptance. The calculations below respond to new suggestions. They were made after the reread and have not been independently reviewed. They do not change the manuscript or the recommendations.

### Exact public detectors

Referee 1's larger tolerances appear to follow from the displayed estimate in Section 7. Let $\delta_i=p_i-\Pr(\tau\le i)$ for an exact public detector. On the entangled test the excess survivor at cut $i$ is $\delta_i u\otimes\omega$. Consequently

$$
b=\alpha+y\delta_2,\quad o=(1-y)\delta_2,\quad
\mu=y\delta_2/2,\quad f_Q=w\delta_3,\quad
s_P=w(\alpha q+\delta_2-\delta_3).
$$

The last equality uses the increment in public success. For $\delta_2\le10^{-7}$ and $\delta_3\le10^{-4}$, put $h_0=7/8704$ and $g_0=1/8+h_0$. Using $h\le7/8192$, $w\le1/1024$, $w/h=8/7$ and $b\ge1/16$, the root mean square bound in Section 7 is at most

$$
16\left[
\sqrt{\frac{7/(16\cdot8192)+10^{-7}/1024}{g_0}}+
\sqrt{\frac{8\cdot10^{-4}}7}+
(g_0^{-1/2}+h_0^{-1/2})\sqrt{10^{-7}}+
\sqrt{10^{-7}/8192}
\right]<0.694.
$$

The complementary histories therefore have probability at least $(1-0.694^2)/16>1/32$. This reasoning uses the specific form of exact public deficits. It does not relax the arbitrary survivor perturbations in Theorem 5.1.

### Witness calibration and a classical comparison

Replacing the population penalty by 512 gives coefficients of at most −511 on $o$ and −512 on $f_Q$, which suffice for (7.3). A half-margin budget of $5\times10^{-7}$ permits absolute errors of $4.87\times10^{-10}$ per probability because the sum of coefficient magnitudes is $1+3/32+2\cdot512$. The terminal score is unchanged.

For a simple classical comparison, optimize deadline two, discard the memory and make no further announcement until four. On the test input $b=\alpha$, $o=0$, $\pi_3(P)=\alpha g$ and $z=\alpha(1-g)$. With penalty $c$ this gives $\alpha(g-3/32)-c\alpha(1-g)$. This is one feasible policy. Its score is not an upper bound over classical policies.

The arithmetic checks are in [check.py](../verification/check.py). Further presentation suggestions on the positioning of the exact proof, notation, the comparison with a readable first label, captions and the sector measurement in Appendix C remain in the reports for a future revision.
