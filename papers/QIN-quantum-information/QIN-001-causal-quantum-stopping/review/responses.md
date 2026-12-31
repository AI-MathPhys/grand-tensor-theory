# Revision record · GTT-QIN-001 v2

Optimal reset times and the quadratic cost of quantum memory

The seven claims came from checkpoint 20. The project owner ended exploration. The consolidation team used the corrected second repair of that checkpoint, preserving the initial selection and its dependency graph.

## Incoming checkpoint

**0-exposition-opus-1 · REVISE**  In the final sentence of the statement of quadratic_storage, insert the missing minimum. For example: "Consequently, among channels with classical isolated optima and $K^4=D$, the worst case of the minimum peak coherent dimension over simultaneously optimal exact detectors has order $d^2$."

**0-exposition-opus-2 · REVISE**  In the proof of finite_exchange_envelope, replace "with equal signs" by wording that makes the two relative signs equally likely and independent of the other labels. For example: "with the relative sign chosen uniformly and independently."

### Proof and statement corrections

Objections 1, 2, 8–11 and 15 are addressed in the four claim replacements. The remaining objections concern separately assigned prose and figure components. Their individual dispositions follow.

1. Inserted the minimum over simultaneously optimal exact detectors in the concluding sentence of **quadratic storage**. The probability bound, perturbation hypotheses and quantitative estimates are preserved.

2. Specified in **finite exchange envelope** that the relative sign is uniform and independent of all other labels. The separate random sign on the second bit coordinate is also explicit.

3. The declarative abstract opening remains for the abstract writer because the abstract is outside the host-inserted claims.

4. The two declarative replacements in the Introduction and preservation of the intervening reference condition remain for the Introduction writer.

5. The requested Introduction cuts remain with the section writer. The fixed-target distinction, attribution of simultaneous attainment and causal obstacle must survive those cuts. Claim-level attribution and citation locators are unchanged. The registered bibliography identifies [@grandtensor], Theorem 12.456 and Proposition 12.457. The monograph text was unavailable for independent verification.

6. The declarative motivation preceding **reset model** remains for the Section 2 writer. The definition itself requires no replacement.

7. The shorter opening beginning with the full-rank mixture example remains for the Section 3 writer. The continuation requirement must be retained.

8. Condensed the first proof paragraph of **survivor tree** by invoking the preceding measurable density construction. Retained the normalized survivor trace measure, dummy label and zero-density convention. Both directions of the proof and the fixed-strategy comparison remain intact.

9. Divided the opening of **finite exchange model** after the sector dimensions and after the definition of $\omega_0$. Kept the space identifications and tagged maps together immediately before the construction of $L$.

10. Consolidated the balancing identity into one short display using the local abbreviation $H_0$, in accordance with the more specific single-display requirement. All four original contributions remain present. No separate continuation reference occurs in the affected claims. Equation numbering remains with the host.

11. Inserted a paragraph boundary before the signed ensemble at collision two in **finite exchange envelope**. The estimates and proof ending are preserved.

12. The vertical clearance, connector endpoints and cancellation bracket remain for the Figure 1 maker because these are diagram geometry changes.

13. The shortened Figure 1 caption and its equation reference remain for the figure maker. No manual equation number was introduced into a claim.

14. The condensed transition to the entangled test remains for the Section 5 writer. The theorem and its perturbation assumptions are preserved.

15. The balancing identity occupies one short display without an alignment environment. The construction and long proof have shorter paragraphs. All parameters, hypotheses, dependencies and numerical bounds, including $B_0$, are preserved. Physical pagination and figure clearance were not tested.

The remaining prose and diagram objections require changes in their separately assigned components. None identifies an additional scientific gap in the four affected claims.

### Proof and statement corrections

The exchange isometry acts on a vector denoted by $z$. The scalar weight is denoted by $\gamma$ throughout, and $U_S$ denotes the involution. The construction now defines the replacement notation, tests the first four coefficients explicitly, and derives the cross-block and survivor estimates from the two terminal masses. In the last estimate the suggested $0.12$ was too small. The zero-error expression $4\sqrt{h/g}$ is below $0.331$, and the full estimate is below $0.34$. The threshold and probability guarantee are unchanged. The opening sections identify the block before the cancellation argument and distinguish invariance from convergence.

## Consolidated manuscript 1

**1-rigor-astra-math-1 · REVISE**  Remove the closing assertion that reducing the width below $N$ remains open. Describe $(N/2,N]$ as the interval supplied by the stated lower bound and construction, without claiming that further reduction is unresolved.

**1-novelty-astra-1 · REVISE**  Remove the unsupported closing open-question assertion. Retain the proved quadratic-order conclusion without adding an extension.

**1-exposition-astra-1 · REVISE**  Delete the unsupported closing assertion that reduction below $N$ remains open. Retain the proved bounds without adding a new result.

**1-exposition-astra-2 · REVISE**  Remove the unregistered paragraph marker preceding the physical interpretation.

### Proof and statement corrections

Removed the claim that any reduction below N remains an open problem. Two Astra sessions identified a private refinement of width N minus one. The article gives the interval obtained by its own construction and estimate and makes no assertion of optimality of the upper endpoint. The seven results and the probability bound are unchanged. The paragraph heading in the article is valid structured markup. The renderer converts it to a LaTeX paragraph heading, and the PDF contains no unresolved marker.

## Consolidated manuscript 2

**2-rigor-neon-1 · REVISE**  In the proof of **quadratic storage** (and the accompanying prose in Section 5), remove the reliance on the uniform dimension bound of **survivor tree** by decomposing the live joint state at cut two directly (measurable spectral decomposition on the finite-dimensional stratum with live register dimension at most $N/2$, and countable spectral decomposition or purification with an untouched spectator on the complementary event of dimension greater than $N/2$, where no rank bound is used) and propagating the actual step-three continuation; clarify in **reset model** if needed that detector live registers are separable Hilbert spaces (or finite-dimensional per classical branch).

**2-rigor-neon-2 · REVISE**  In the proof of **finite exchange envelope**, state explicitly that for the isolated deadline-three detector, on every initial sector other than $A$, step-two successes from the classical simultaneous policy are withheld privately and announced publicly at step three so that $q_2=0$ and $q_3=\lambda_F+\alpha q$ hold uniformly across all sectors; likewise specify that the isolated deadline-two detector discards memory after step two and either stops deterministically at step four or withholds further announcements so exactness holds at every step.

**2-exposition-opus-1 · REVISE**  In the proof of **quadratic storage**, justify the pure refinement at cut two without assuming a bounded live register. State that live registers are separable. Condition on the retained classical label and take a measurable spectral decomposition of the trace class joint density of reference, system and register. Each pure component then has reduced rank on reference and system at most the dimension of the register for that label, which may be infinite. Note that the detector's actual later instrument acts on these components, and that its outcome events are contractions on their direct integral, so the projection estimates apply unchanged. Leave the constants and the rest of the proof as they are.

### Proof and statement corrections

The proof now integrates only on histories of live dimension at most N/2. A measurable square-root decomposition on these finite-dimensional strata suffices. The full mass b stays in the denominator, so the subprobability integral bounds the small-register contribution directly. No decomposition or bound on the other histories is used. The isolated policies now specify when to delay success flags, when to discard memory, and why all sectors give identical public laws including the last announcement.

## Final manuscript

The final twelve scientific votes passed with no scientific tasks left open.

## Diagram and layout review

The incoming diagrams needed more clearance between lines and symbols. The private ensemble and its unpaired stationary remainder needed to be distinguishable. The second caption needed to identify the off-diagonal norm precisely. The layout pass also flagged the split equation for the balancing preparation, repeated questions and overly long paragraphs. The revised claim introduces a local abbreviation for the first two summands of the balancing identity. The section and figure reviews below refer to the revised article.

## Required changes and disposition

The following record groups related requests by location. Each item was checked against the final manuscript. The final panel reviewed the revised proof and the section reviewers rechecked the affected text and displays.

| ID | Location | Issue | Resolution and status |
|---|---|---|---|
| S1 | Last theorem | Resource definition | Closed. Minimize peak dimension over admissible detectors before taking the worst case. |
| S2 | Isolated third deadline | Ensemble cancellation | Closed. Specify the independent, uniform signs, averaged state and retained classical label. |
| S3 | Last theorem and outlook | Scope of the hypothesis | Closed. State both deadline optima, derive both survivor identities and restrict the discussion accordingly. |
| S4 | Final proof | Numerical estimate | Closed. Reject the proposed 0.12 upper bound. Bound the zero-error term by 0.331 and check the full interval estimate by integer arithmetic. |
| S5 | Outlook | Unjustified open problem | Removed. Astra reviewers supplied a refinement of dimension N minus one. No claim of exact optimality is made. The paragraph heading was verified in TeX and on the rendered page. |
| S6 | Theorem 5.1 | Unbounded live memory | Closed. Work only on the small-register event, decompose finite conditional states by square roots and integrate with the full mass in the denominator. The complementary registers need no bound. |
| S7 | Theorem 4.3 | Common law across sectors | Closed. Delay successful flags until the third deadline, specify discards for the second deadline and complete each law at four. |
| E1 | Abstract and introduction | Definition of success | Closed. Relate the public announcement to each deadline, identify the survivor and explain the two output sectors. |
| E2 | Sections 2–3 | Memory and convergence | Closed. Specify what crosses a cut, the faithful test and the distinction between invariance and convergence. |
| E3 | Sections 4–5 | Proof readability | Closed. Distinguish the graph vector, leakage weight and involution. Explain both terminal traces and the projection argument. |
| E4 | Figure 1 | Sign, unused stationary mass and arrows | Closed. Account for the remainder, define the cross term and separate both arrows from the labels. |
| E5 | Figure 2 | Displayed subspace | Closed. Mark the missing sectors in the caption, center the zeros and explain positivity before pooling. |

The section and figure checks below are the final decisions. Optional wording suggestions in these assessments are advisory.

### math-2 · PASS

The section works and needs no required change. The opening states the obstacle precisely: a mixture of rank-one Choi matrices can have full rank, so the rank of the pooled residual $R_i$ in **causal envelope** gives no memory lower bound. The next two paragraphs move from network realization, to memory at one cut and then at nested cuts, to the freedom to change the detector on free emission inputs. The reader therefore knows why a tree of refinements is needed before **survivor tree** appears. The strongest connection, which should be preserved, runs from the three-party example (each cut classical separately, but not both together) to the closing paragraph, where the second deadline fixes the pooled survivor and the third constrains its private components.

The mathematics is consistent. The node equality has the correct input-first form, and the root $J(\mathrm{id})$ has rank one. The trace-measure densities exist because positivity bounds every entry of $M_v$ by its trace, and the zero-mass convention agrees with the ratio formula. The block $(A_v^{+}H_v)^{\mathsf T}$ has the correct transpose. Since the node equality gives $A_vA_v^*$ as the successful term plus the integrated surviving terms, the block normalization is $(A_v^{+}A_v)^{\mathsf T}=P_v$, as stated. Routing $I-P_v$ to the discarded success outcome normalizes the instrument on arbitrary inputs without increasing the live rank, which the final step of the converse needs. In the forward direction, resolving private discards while keeping the physical instrument unchanged gives both the rank bound and the node equality. The infinite statement is correctly limited to a consistent tree.

The comparison with [@memory] separates a fixed strategy from operations fixed only after connection to the dilation, and makes no priority claim. I assessed the cited theorem and equation numbers only for consistency with the packet, not against the sources. The section contains no rhetorical questions.

### introduction · PASS

Both outstanding edits are in place, and the central argument now reads continuously. The paragraph beginning 'The decisive conflict in our channels' defines the off-diagonal block before using it. It then explains how a detector built for the third deadline alone cancels two contributions to that block, and it derives the survivor $K^2-p_2D$ from optimality at the second deadline. The next paragraph opens with 'Since this operation', so the support constraint visibly applies to every detector attaining the second optimum. The phrase 'the off-diagonal block introduced above' then returns to the same object at the third collision. This chain from exhausted stationary component to fixed survivor, inherited exchange symmetry and rank bound is the connection to preserve.

The claims agree with the ledger. The word 'average' in the block constraint is correct, because the bound holds after integration over private histories. On $A$ the second survivor is $\alpha V$, and the graph range is fixed by the bit flip combined with the exchange. The third survivor has no mass on $Q$, and the third success mass on $P$ is $\alpha h=(p_3-p_2)w$. The stated range $8192m\le d\le 8704m$ with $m\ge 16$ covers all sufficiently large $d$. The threshold $m^2/2$, the probability $1/32$ and the robustness statement match **quadratic storage**, and the constant $0.34$ in its proof checks numerically. Classical isolated optima, the upper bound $d^2-1$ and memoryless stopping at the fourth collision are stated with the correct scope.

The opening is accessible, the main result appears in the second paragraph, and inherited results are separated from the new lower bound. The fixed-strategy example of [@memory] is clearly distinguished from the present optimization over detectors. I found no rhetorical questions. I checked the citations only against the supplied packet, not against the cited texts.

### math-1 · PASS

Both outstanding edits are in place. The stopping-law paragraph now opens with the bridge from certificate and memory cost to the timing problem, and the convergence sentence correctly states a failure of implication, which the identity channel confirms.

The section carries one line of argument: certify reset on every reference extension, fix what is charged at a cut, find the earliest admissible stopping law, then explain why a fixed-deadline decomposition does not supply a causal detector. The prose before **causal envelope** gives the reason for the residual. Saved emissions realize one dominated operation, but a decision due at step $i$ must leave a failure branch able to implement the next one. The prose after the proof states what was gained, namely simultaneous optimality and a failure block with $\operatorname{rank}R_{i+1}$ columns. It then explains why this rank is only an upper bound once classical labels are allowed. That last connection leads directly to the refined survivor decompositions and should be preserved.

The mathematics is consistent with the ledger:
- $J(D)=B_\omega$ holds in the input-first convention, and $p_0=0$ follows from rank.
- The identity $(\mathrm{id}\otimes K)R_i=(p_{i+1}-p_i)B_\omega+R_{i+1}$ follows from $K\omega=\omega$, with the correct sign and a nonnegative increment.
- The factorization $AA^*=CC^*$ gives the support isometry with the correct conjugated coordinates, and its extension covers nonminimal dilations. A vanishing residual ends the recursion.
- Maximality of $p_i$ makes each nonzero residual singular, which gives the bound $d^2-1$.
- The remainder channel satisfies $LD=DL=D$, so $1-p_{nj}\le(1-p_j)^n$. With monotonicity this gives a finite mean under convergence.
- The faithful-density argument covers every history event of nonzero probability on some input.

The comparisons distinguish an initial-state-dependent classical law from a common input-independent law, fixed-target domination from optimization over replacement states, and a single dominated operation from a sequence of timely decisions. The residual construction is attributed to its source. I assessed the cited theorem numbers for internal consistency only and did not check them against the source texts. The section contains no rhetorical questions.

### math-3 · PASS

The section works, and I find no material defect in it. The opening tension is that an isolated third-deadline detector may keep the stationary component, while a detector also optimal at the second deadline must release it. This motivates the exchange lemma, the sectors, the cancellation and the closing return to $\alpha R$. Each result marker has prose on both sides that says why it is needed and what it gives, and there are no rhetorical questions.

I rechecked the mathematics by hand.

**exchange graph**: the constants $4\sqrt{\gamma}$ and $2\delta$ are correct, as are $s_0$ and the reference marginal.

**finite exchange model**: the dimensions and traces are consistent, and the equation for $\theta_0$ gives stationarity. The relative losses $1/2$, $3\alpha/2$, $27/32$ and $e/4+21/32$ are right, and $t_0-27/32>0.15$ holds on the whole interval.

**finite exchange envelope**: $WV=D_{q\omega+eu_P}$, $KW=D$ and the formulas for $F_2,F_3,F_4$ are correct, so $K^4=D$ on every sector. The bound $0.15>1.001e$ covers both returning steps because $e>\alpha$. The condition $\kappa\le\lambda_Fj$ is equivalent to $g\le1296\lambda_F^2x$, and numerically $0.12586<0.13087$. The sign cancellation holds for each ensemble member, and the averaged failure is $\alpha e\,u\otimes u_P$ with reference marginal $u$.

The response to the panel is adequate. The isolated policies now state when flags are delayed, when memory is discarded and why the last announcement is a multiple of $D$ on every sector. In **quadratic storage**, restricting to histories of live dimension at most $N/2$ while keeping the full mass $b$ in the denominator is valid. The bounds $0.331$, $0.34$ and $1/32$ check. I did not check the cited theorem and proposition numbers against the sources.

### math-4 · PASS

The flow works and the argument is sound. The section keeps one question in view: whether another private decomposition of the second survivor can reach the third optimum with little quantum storage. The masses $h$ and $g$ and the cross block bound come before the machinery, so the reader knows why $\delta$ must be small before meeting the rank obstruction. The paragraph beginning 'The key is to count small registers' states what the theorem will integrate and why $D'\ge1$ matters. The paragraphs after the theorem explain uniformity, the passage from projected mass to physical probability, and the scope of the stability hypothesis.

I checked the following steps.
- Mass bounds: $b\ge\alpha-\epsilon$, $o,\mu,f_Q\le\epsilon$ and $s_P\le\alpha g+\epsilon-(\alpha e-\epsilon)=\alpha h+2\epsilon$.
- Cross block: the bound $\sqrt{hg}\,\delta/2\le\sqrt{hs'}+\sqrt{gf'}$ gives the stated estimate for $\delta$.
- Projection: the amplitude comparison and the $L^2$ triangle inequality reproduce $B_0$ exactly.
- Numerics: $4\sqrt{7/1031}\approx0.3296$, and at $\epsilon=10^{-12}$ the bound is about $0.331<0.34$. Then $b(1-0.34^2)\approx0.055>1/32$.
- Rank: dephasing gives rank at most $N$ in dimension $2N$, hence $D'\ge1$ without the factor $1/2$.
- Dimension choice: $m=\lfloor d/8192\rfloor$ satisfies $d\le8704m$ once $m\ge16$.

The revision answers the panel's concern. The integral covers only histories of live dimension at most $N/2$, the full mass $b$ stays in the denominator, and the other histories need no decomposition. The isolated policies agree with the physical interpretation, including the cancellation that uses part of the stationary component at collision two. The closing claims match what is proved: sharpness in order in the worst case, the interval $(N/2,N]$ for the family, and no assertion for conditional errors or incomplete emission access. I found no rhetorical questions. I did not check the cited theorem and version numbers against the sources.

### abstract · PASS

Both outstanding edits are in place. The sentence on Pélissier's construction now defines the optimized quantity as the probability of an announcement by a given deadline before any sharpness claim uses it. The fourth sentence ends at 'uncorrelated with any external reference', and the deleted marginal condition does follow from the input-independent stopping law.

The claims agree with the ledger.
- The upper bound $d^2-1$ matches causal_envelope, where maximality makes each nonzero residual singular.
- The unital channel, equilibration in four collisions and a classical optimum at each isolated deadline match finite_exchange_envelope.
- The restriction to 'both the second and third deadlines' is justified, although quadratic_storage is stated for simultaneously optimal detectors. Since $p_1=0$, optimality at deadlines two and three already forces the survivors $G_2=\alpha R$ and $G_3=\alpha e\,u\otimes u_P$, and the lower bound uses only these.
- The probability is sound: $b(1-0.34^2)$ with $b\ge\alpha-\epsilon$ is about $0.055$, which exceeds $1/32$.
- The dimension bound $N/2=m^2/2$ with $m=\lfloor d/8192\rfloor$ gives a uniform positive constant times $d^2$. The condition $d\le8704m$ holds once $m\ge16$, consistent with 'for every sufficiently large $d$'.
- 'On a specified input' correctly limits the probability statement to $u_A$, and 'even with unlimited classical storage' matches the reset model.

The flow works. The abstract moves from the monitoring task to the known simultaneous optimum and its memory bound, then to the source of the quadratic cost, and finally to the channel that demonstrates it. The connection to preserve is the sentence 'We show that the quadratic cost can arise entirely from meeting several deadlines', followed directly by the contrast between separate classical optima and the joint requirement at deadlines two and three. The abstract contains no rhetorical questions, citations, undefined symbols or overstated scope, and it is within the word range.

### alignment · PASS

Opening: The introduction poses one question, how much emitted radiation must be kept coherently to announce equilibrium as early as possible. It states the theorem, framework, prior upper bound and decisive hypothesis (joint optimality at deadlines two and three) before any machinery. Pooling into private histories is identified as the proof obstacle before the exchange symmetry appears. The blind reader's account matches **finite exchange envelope** and **quadratic storage** in quantifiers, input, probability and dimension range, and correctly treats the $d^2-1$ upper bound as prior work.

Claims and placement: The central claims match the thesis, and both are stated and proved in the body. At 17 pages the paper is just under the planning range, but the argument is complete, so length calls for no change.

Mathematical consistency: I rechecked these steps by hand and found no error.
- Channel: trace preservation, stationarity and positivity of $\theta_0$, the coefficients $0,0,\lambda_F,\lambda_F+\alpha q,1$, and $K^4=D$.
- Isolated third deadline: the cancellation $\kappa\sqrt{63}/16=\alpha\sqrt{hg}$ and the condition $\kappa\le\lambda_Fj$.
- Lower bound: the exchange estimate, the bound $s_P\le\alpha h+2\epsilon$, the constant $0.34$ and the final probability $1/32$.

Response to the panel: Both announced repairs are present in the proofs. The lower bound now integrates only over histories of live dimension at most $N/2$ and keeps the full mass $b$ in the denominator. Hence $\mathbb E1\le\mathbb E[(D')^2]$ bounds the small-register share, and nothing is needed on the complementary histories. The isolated policies now specify the delayed flags, the discarded memory and the final announcement at four, which gives the same public law on every initial sector.

Joins: The supplied closing and opening paragraphs contain no rhetorical questions, and each closing leaves a definite unresolved step. The joins into the channel construction and into the lower bound are the strongest, because each names the stationary component whose release changes the problem. The join from 'Exact reset from successive emissions' to 'Quantum memory with private classical records' repeats one conclusion but does not lose the thread.

Interpretation: The discussion answers the opening question without enlarging the theorem. It limits the result to complete emission access, exact certification and the stated survivor tolerances, and it places the minimum peak dimension for this family in $(N/2,N]$.

Limit of this check: the packet omits the exposition inside the mathematical sections, so I assessed the claims, proofs, introduction, discussion and section boundaries only.

### figure-2 · PASS

Readers see three aligned two-by-two arrays joined by an equals sign and a plus sign, with sectors ordered $Q,P$. The free output has diagonal traces $h,g$, success has $h,s'$ and failure has $0,g-s'$, so the diagonal entries add correctly. The two cross blocks are shaded in the free output and in success, and both are marked zero in failure. This matches the exact case of the proof: zero pooled failure mass on $Q$ gives zero failure mass there for almost every private continuation, and positivity then removes the failure cross blocks. The displayed inequality $\sqrt{hg}\,\delta/2\le\sqrt{hs'}$ agrees with the free cross norm and the positive block bound for success. The outstanding objection is resolved. The caption now says that each array shows only the restriction to $Q,P$, that the remaining sectors are omitted and that $h+g<1$, consistent with $g=1/8+h$ and $h\le7/8192$. It also defines $s'$, identifies the source of $\delta$, places the bound before pooling and states that failure cross blocks may persist under the allowed perturbations. The figure contains no arrows whose direction needs checking. All labels are legible and clear of the rules, including $g-s'$ in the narrowest fit. Nothing is cropped, the cross-references resolve, and the figure and caption contain no rhetorical questions.

### figure-1 · PASS

The figure reads correctly from top to bottom. The common density $\alpha R+\lambda_F u\otimes\omega$ branches into two policies. On the left, the isolated policy allocates $\kappa u\otimes u_X$ to the signed ensemble, and an arrow leads to the single boxed vector $\sqrt{\alpha}v\pm\sqrt{\kappa}v_X$. Two connectors lead from the box to the contributions $\alpha\sqrt{hg}\Delta_v$ and $-\kappa\sqrt{63}\Delta_v/16$, and a bracket joins these to the statement that the $Q,P$ block vanishes. On the right, the joint policy releases $\lambda_F u\otimes\omega$, and an arrow leads to the survivor $\alpha R$ in $F\otimes B$. Both arrows point in the direction of the argument. The signs and coefficients agree with $\kappa=16\alpha\sqrt{hg}/\sqrt{63}$ and with the cancellation in the proof.

Both previous objections are resolved. The caption now defines $\Delta_v$, including the reference and the uniform output tag, consistently with the display that follows the figure. The two vertical arrows have matching open heads. The connectors below the box end above the radicals, the bracket is clear of both labels, and nothing is cropped or overlapping. The labels are legible at the printed size. The caption identifies the boxed vector as an unnormalized coherent superposition with a classically recorded relative sign, and it states why simultaneous optimality removes the $X$ partners. The lead sentence accounts for the unpaired stationary remainder, which the diagram omits. The caption and lead contain no rhetorical questions.

## Attribution and verification

The review agents received the attributed statements. A separate source check compared Theorem 12.456 and Proposition 12.457 against the actual V158 text (labels gt156m:reset and gt156m:visible). The theorem supplies simultaneous optimality and the upper bound. The proposition imposes reset conditional on a refined outcome. The new lower bound addresses the weaker public condition after private pooling. The paper reproduces the relevant reasoning so readers do not need access to the unpublished monograph.

See the [scalar checks](../verification/README.md) for the scope of the arithmetic verification. No human or Lean verification has been reported.
