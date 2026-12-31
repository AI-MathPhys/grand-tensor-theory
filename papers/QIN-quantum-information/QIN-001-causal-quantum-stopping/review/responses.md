# Responses to earlier referees

**GTT-QIN-001 · Quantum**

The two reports on the prior manuscript motivated a separate exact theorem, a timing corollary and a more tolerant experimental witness. The new reports assess this manuscript independently. The following responses quote the earlier comments in full.

[Archived review inputs](../research-archive/review-inputs.zip) · [Earlier reports](prior-referees.json) · [Earlier responses](prior-responses.md) · [Current reports](report.md) · [Verification](../verification/README.md)

## Referee 1 · Claude Opus

### R1 major 1

> The robustness in Theorem 5.1 is much weaker than the proof allows for the detectors of main interest. For an exact detector with deficits delta_2 and delta_3, the survivor errors are delta_2 and delta_3 times u tensor omega. Thus o is at most delta_2, mu at most y delta_2/2, and f_Q at most w delta_3. Inserting these in the L2 estimate displayed in the proof of Theorem 7.1, I find that delta_2 up to 10^-7 and delta_3 up to 10^-4 still give the stated conclusion, against the quoted 8.75 x 10^-10. Please check this and add such a corollary. It would show that the third optimum need not be met to nearly nine decimal places, and that the bottleneck is the square-root projection loss at collision two.

**Response**  Corollary 5.3 gives the requested guarantee for exact public detectors with deficits at most $10^{-7}$ and $10^{-4}$ at collisions two and three. The five event masses follow from stationarity and the increment in public success. Substitution in (5.5) gives a root mean square below 0.694 and hence probability above $1/32$. The projection loss at two is the more restrictive term. Theorem 5.2 retains the separate guarantee for arbitrary perturbations of the two unnormalized survivors.

### R1 major 2

> The witness in Section 7 is valid but its practical reading needs work. The penalty 10^4 in (7.1) appears unnecessary: the proof uses only the weaker bound (7.3), which a penalty of 512 already supplies. That change would relax the quoted tolerance of 2.5 x 10^-11 per probability by a factor of about twenty. The reader also cannot tell how far low-memory detectors lie below the threshold. Please give the score of a natural classical policy, or an upper bound for small registers, so that the margin 10^-6 can be judged.

**Response**  We reduced the population penalty to 512. The resulting coefficients of the exterior and failure masses are at most −511 and −512, so (7.3) still holds. Carrying the bounds through without separately rounding the two contributions gives probability above 0.0330 at the more permissive score threshold $1/512-10^{-5}$. Theorem 7.1 therefore gives a uniform upper bound for detectors limited to half the register, including classical strategies. We also compute the population score of a classical detector that optimizes at two and waits until four. At exact attainment the sufficient per-probability error is now $4.87\times10^{-9}$ for the population test. The margin accounts for half the score gap. The measurement remains demanding.

### R1 major 3

> The main result is hard to find and its scope should be explicit earlier. The short exact argument preceding Theorem 5.1 is the heart of the paper and deserves its own theorem, stated informally in the introduction, with the perturbative version following. The proof of Theorem 5.1 does not need the measurable tree of Proposition 3.1, so much of Section 3 could move to an appendix. The abstract should say that the quadratic bound concerns a constructed family and give its prefactor. This is an exposition issue, not an error.

**Response**  Theorem 5.1 now states and proves the exact separation independently. Theorem 5.2 treats perturbations. The introduction states the probability, dimension and input explicitly. The abstract gives the starting dimension and prefactor scale for the constructed family. We moved the measurable density and instrument completion arguments to Appendix D and kept the operational criterion in Section 3.

### R1 minor 1

> Section 2 restates the earlier public-record bound without saying whether its hypotheses hold for a channel with s of order d^2. One sentence on this would clarify what is gained by allowing private outcomes.

**Response**  The real dimension of the domain of the two-deadline map is $s^2-1$ and its codomain has real dimension at most $4(d^2-1)$. Injectivity in the stated hypothesis thus precludes $s$ of quadratic order. Section 2 separates that limitation of the public-label comparison from the obstruction across successive emissions.

### R1 minor 2

> After Theorem 8.6, state the gap between the qubit-cost coefficients: 9.1 x 10^-8 below and 1/16 above. The persistence statement, nontrivial only for a at most 1.6 x 10^-23, should be presented as secondary.

**Response**  After Theorem 8.6 we compare $9.1\times10^{-8}\log_2(R_0+1)$ and $(1/16)\log_2 N$ for the scaled cost. The cumulative result leads the interpretation. We specify when the persistence interval reduces to one cut and explain the very small clock scale needed to ensure a second cut.

### R1 minor 3

> Notation is overloaded. E is both dephasing and expectation, G an isometry and a survivor, H a space, a density and a time separation, and d_i a contrast in Section 7 but a binomial weight in Theorem C.2.

**Response**  We use $F$ for the external reference, reserve $\beta_i$ for the binomial weights in Theorem C.2 and distinguish calendar indices from collision counts. Section 5 distinguishes the graph isometry from subscripted survivor densities. We keep $E$ for bit dephasing and blackboard $\mathbb E$ for expectation. The window length $H$ is defined locally in the clock analysis.

### R1 minor 4

> In the proof of Theorem 5.1, write out the continuation effect and the contraction that yield the sqrt(o) terms. The step is correct but very compressed.

**Response**  The proof of Theorem 5.2 defines the effect by pulling back each terminal projection through the corresponding trace-nonincreasing continuation. The integrated squared norm of the change after applying its square root is bounded by the exterior mass. The proof then distinguishes projected weight from actual probability.

### R1 minor 5

> Table 1 uses F_2 and F_3 before they are defined; add a forward reference in the caption.

**Response**  The caption of Table 1 gives the page of the definitions of both residuals in the proof.

## Referee 2 · ChatGPT

### R2 minor 1

> In the discussion following equations (6.1) and (6.2), please clarify that the conditional probability bound 112/1031 also follows from the exact-attainment calculation preceding Theorem 5.1. The additional information in (6.2) is the bound on the whole mean clipped deficit. This distinction would make the gain from the new argument easier to appreciate.

**Response**  The discussion immediately following (6.2) credits Theorem 5.1 with the same conditional tail estimate. The gain of (6.2) is control of the mean clipped deficit even on histories retaining more than half the full register.

### R2 minor 2

> In the proof of Theorem C.2, please spell out how the first sector measurement preserves the purification needed at k. One can project onto the combined emission subspace for initial A across the idle and jump alternatives without resolving which occurred. This detail helps explain why the later pairing of the two-count and three-count contributions is available.

**Response**  Theorem C.2 specifies the projection onto the direct sum of the initial-sector emission spaces for both clock alternatives. This coarse measurement leaves the superposition of idle and jump alternatives intact on the distinguished input sector. The complete projected emission remains available until the first observation.

### R2 minor 3

> Sections 4 and 5 repeat substantial parts of the proofs immediately afterward and in the figure captions. I suggest shortening the repeated calculations while retaining the explanation of the two signs and the distinction between actual and projected history probabilities.

**Response**  We shortened the text and captions following the isolated-deadline and stability proofs. Figure 1 distinguishes the relative sign from the bit sign inside the partner vector. Figure 2 identifies the cross block carried by success. The proof retains the passage from projected weights to actual history probabilities.

## First reread of the revision

Both referees recommended minor revision on the [first revised draft](../research-archive/review-inputs.zip). Their [first reports](revision-first-read.json) precede a second, targeted writing pass and the [final independent reports](report.md).

### Revision R1 major 1

> The scope of the clock results should be clearer. In the abstract, detectors 'close to' the minimum mean are those within 10^-26 mean collision spacings, which readers cannot guess. The interval in Theorems 8.5 and 8.6 is a single cut unless a <= 1.6 x 10^-23, so persistence is an asymptotic statement. The cumulative bound in Theorem 8.6 uses only the first cut of each interval, so it needs Lemma 8.3 only with l = 0, where no freezing occurs. I suggest presenting that simpler argument first, then persistence as an asymptotic extension, and stating the tolerance in the abstract. This concerns presentation and scope, not correctness.

**Response**  The abstract states the allowed excess mean of $10^{-26}$ collision spacings. Theorem 8.5 notes the single-cut case explicitly. Section 8.4 gives the zero-delay specialization before the first-cut sum and separates accumulation from the asymptotic persistence claim. The common argument remains in the preceding subsection so both statements use the same estimates.

### Revision R1 major 2

> Section 7 gives tolerances per probability but no sampling cost, and the two tests differ greatly. In S_end each run live after collision two contributes -512(1 - 8 zeta), which nearly averages out but fluctuates strongly. I estimate a single-run standard deviation near 1000 at the exact optimum, hence about 10^16 runs to resolve the 10^-5 margin. For S_pop the penalty events are absent at the optimum, and about 10^8 runs should suffice. The authors should check and report such estimates and qualify the abstract, which advertises only the binary measurement. Theorem 7.1 itself is unaffected.

**Response**  Section 7 derives the sampling variances using the three possible stopping records. At exact optimality a standard error of $10^{-5}$ takes about $8.3\times10^7$ observations per population group and $1.03\times10^{16}$ terminal observations. These are precision estimates under independent sampling. A confidence guarantee also has to control rare penalty events and calibration errors. The abstract flags the high precision requirement.

### Revision R1 minor 1

> The entropy bound after Theorem 5.1 loses a factor of about two by cutting at m eigenvalues. The same argument with cutoff K gives (1 - K/N - 2 sqrt(h/g)) log_2(K+1), and K = floor(N/8) has leading term proportional to 2 log_2 m. Please number the resulting statement.

**Response**  Equation (5.2) gives the general cutoff bound on average conditional entanglement of formation. At $L=\lfloor N/8\rfloor$ its coefficient exceeds 0.70 and the logarithm is $2\log_2 m+O(1)$.

### Revision R1 minor 2

> In Theorem C.2, the 2d upper bound lies below the threshold floor(N/8) of Theorem 8.5 only when d exceeds roughly 16(d/m)^2, about 10^9. Please say so beside the sharpness claim.

**Response**  Theorem C.2 now states the necessary inequality $d>16(d/m)^2$ and the associated scale of a billion dimensions. The sharpness conclusion is asymptotic.

### Revision R1 minor 3

> Notation is overloaded. R_0 is both a residual and floor(N/8); l is an interval length in Theorem C.1 and f/w in the proof of Theorem C.2; H is a time separation, a graph density and an eigenoperator. Rename the worst cases and add a symbol table.

**Response**  We use a subscript ‘cut’ for the threshold and $\eta$ for the added stationary mass in Theorem C.2. A notation table in Section 8 separates the time indices, collision count, delay and memory quantities. We keep $H$ as the time separation throughout the clock results, with unrelated earlier and appendix uses defined locally.

### Revision R1 minor 4

> The last paragraph of the proof of Proposition 3.1 compares the result with the fixed-strategy criterion and is not needed for the stated equivalence. Move it to a remark.

**Response**  The comparison is now a separate paragraph following the proof of Proposition 3.1.

### Revision R1 minor 5

> Proposition 6.3 and Appendix B are side results that interrupt the main line. Consider shortening them or placing them together in an appendix.

**Response**  We kept the short sufficient condition in Section 6.2 to distinguish losing a register from saving dimensions and retained the counterexample in Appendix B. The transition and the conclusion now explain the specific limitation of a converse based on fidelity alone.

### Revision R2 minor 1

> The opening sentence of Section 3 refers to a full-rank pooled residual R_i. This is inconsistent with Theorem 2.3, since faithfulness of the target and maximality of p_i make every such residual singular. Replace 'full-rank' with 'high-rank'. The argument about private decompositions is unaffected.

**Response**  The opening of Section 3 now says ‘high-rank’. A residual at the maximal stationary weight is singular. The private decomposition argument needs only a large rank.

### Revision R2 minor 2

> In Theorem C.2, please expand the binomial convolution step for the remaining A and Y terms. For example, the final P mass before the extra stationary failure is p plus alpha e times the sum of beta_2 b_1(k) and beta_3 b_0(k). Displaying this identity and its B counterpart would make it easier to check that the paired construction accounts for exactly the desired survivor.

**Response**  Theorem C.2 now displays the two binomial convolutions for the $B$ and $P$ masses, before addition of the stationary correction. The zero- and one-jump terms are also given.

### Revision R2 minor 3

> Theorem 8.6 establishes the orders of the constrained storage infima. The abstract and the discussion immediately following the theorem sometimes use 'least' or 'minimum' for these costs. Please use 'infimum' or refer to optimal scaling consistently, since matching bounds alone do not establish attainment of the constrained infimum.

**Response**  The abstract, introduction and discussion after Theorem 8.6 now use the infimum for the constrained cumulative cost. The minimum mean stopping time is attained and retains its original description.

## Second reread of the revision

The [next two reports](revision-second-read.json) evaluated the [second draft](../research-archive/review-inputs.zip). Both recommended minor revision. The [publication copy](../paper/main.pdf) incorporates the changes below. Its [referees](report.md) received that copy in fresh sessions.

### Second Revision R1 major 1

> The classical optimum at the isolated third deadline is half of the headline claim, but its proof in Theorem 4.3 is too compressed. This is an exposition issue, not an error. Please display the full Q,P output of one signed pair, with diagonal blocks (alpha h + 9 kappa/16) C_4(vv*) and (alpha g + 7 kappa/16) C_4(vv*) and zero cross block. Then state why the cancellation matters: it makes the P-only failure alpha e C_4(vv*) directly removable while the remaining success stays positive for each member. A separate lemma for this step, apart from the policies on the other sectors, would let readers verify the central contrast with Theorem 5.1.

**Response**  The isolated-deadline part of Theorem 4.3 now displays the entire output on $Q\oplus P$ for each signed vector. The cross block vanishes, and subtracting $\alpha e C_v$ on $P$ preserves positivity since $g=e+h$. This calculation sits immediately before the pooled failure argument so that one can check both levels of the construction in sequence.

### Second Revision R1 major 2

> Section 8 combines two conclusions of very different strength. The cumulative bounds in Theorem 8.6 hold for all a <= 1/25 and, as the authors note, need only the zero-delay case of Lemma 8.3. The variable freezing cuts serve only the persistence statement, whose guaranteed interval exceeds one cut only when a <= 1.6e-23. I recommend proving the zero-delay estimate and the cumulative theorem first, then presenting freezing and persistence as an extension. This needs no new mathematics and would make the more useful result much easier to check.

**Response**  We kept the common proof of the two estimates together. Section 8 now gives a reading path for cumulative cost from the outset. Setting the delay to zero throughout Sections 8.2 and 8.3 yields the single-cut bound summed in Section 8.4. Only the persistence conclusion needs positive delays. Theorem 8.6 also includes an interval statement, so moving it before the persistence estimate would require splitting the theorem or citing that estimate in advance.

### Second Revision R1 minor 1

> The abstract says that cumulative qubit storage scales as the mean spacing times log d. The lower and upper prefactors in Section 8 are 9.1e-8 and 1/16. Please indicate in the abstract that only the order is established.

**Response**  The abstract specifies upper and lower bounds by positive constant multiples. The discussion of Theorem 8.6 reports the gap in the constants.

### Second Revision R1 minor 2

> Theorem 6.1 is more informative than the headline threshold at small sizes. At d = 131072 it places the minimum peak dimension between 243 and 255 out of N = 256, whereas m^2/2 is 128. Quoting this example in the introduction would convey the actual scale.

**Response**  The introduction now gives the interval 243 to 255 out of 256 at the first available dimension, distinguishing minimum peak dimension from the probabilistic threshold.

### Second Revision R1 minor 3

> The sampling estimate in Section 7 takes a standard error equal to the whole 1e-5 margin. With no penalty events observed, bounding a single 512-weighted penalty by 5e-6 at 95 percent confidence already takes about 3e8 runs in that group, more than the quoted 8.3e7. Please add such an estimate.

**Response**  For a single event with penalty 512 and no occurrences, Section 7 inverts the binomial probability of zero occurrences. Approximately 310 million independent trials are needed for its one-sided 95% upper contribution to fall below half the margin. This is only one contribution to the score.

### Second Revision R1 minor 4

> The numerical margin in Corollary 5.3 is thin: I obtain about 0.6934 against 0.694, and a final probability near 0.0324 against 0.03125. Listing the four evaluated terms would help.

**Response**  The proof gives four separate upper bounds after multiplication by 16. Their sum is 0.693456, strictly below 0.694.

### Second Revision R1 minor 5

> Notation is overloaded. The symbol v denotes a history, a graph vector, a residual mass and an error bound, while delta is both a discrepancy and a timing deficit. Please rename some of these or add a table.

**Response**  We changed the two timing deficits in Corollary 5.3 to $\xi_i$ to distinguish them from the discrepancy. The symbols in the clock calculation retain local definitions in the notation table and proof.

### Second Revision R1 minor 6

> The public-label comparison in Section 2 is not used in the lower bound. Marking it as a remark would clarify that the main theorem does not depend on the unpublished source.

**Response**  Section 2 now marks the public comparison as a remark and states explicitly that the lower bound does not depend on it.

### Second Revision R2 minor 1

> Please qualify the sentence about resolving the third success increment to fixed relative accuracy following Corollary 6.2. Taken alone, accuracy of that increment is insufficient. A classical detector can withhold all earlier announcements, thin the isolated third-deadline optimum to success probability alpha/N and announce the remaining runs at four. It reproduces the increment exactly. The ensuing calculation correctly imposes small errors at both observations. State that joint requirement in the introductory sentence as well.

**Response**  Section 6.1 now distinguishes control of both survivors from resolution of the third increment alone. The latter leaves the earlier decision unconstrained.

### Second Revision R2 minor 2

> In Section 8.3, please specify whether the classical history conditioning the entanglement of formation includes earlier classical outcomes subsequently erased by the detector. The first-violation argument in Theorem 8.5 works with the full sequence of actual classical outcomes. Conditioning only on a currently retained record can mix histories that differed at earlier cuts, and a low-entanglement decomposition of that mixture need not apply to the subset reaching its first violation. Clarifying the conditioning convention would remove an ambiguity in the physical interpretation.

**Response**  Section 8.1 conditions on the entire sequence of actual outcomes, including erased outcomes, throughout the clock argument. This gives no extra information to the detector. Auxiliary decomposition labels are excluded. Section 8.3 repeats the full history convention when interpreting the bound.
