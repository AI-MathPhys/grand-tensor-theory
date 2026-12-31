# Scientific assessments · GTT-QIN-001 v2

Optimal reset times and the quadratic cost of quantum memory

Each reviewer received the seven selected claims, their proofs, the structured article and the source comparisons. Each review used a separate session. Multiple sessions of the same model do not constitute independent replication. The records below are automated opinions.

## Incoming checkpoint

| Review | Astra | Gemini | Claude |
|---|---|---|---|
| Mathematical rigor | PASS | PASS | PASS |
| Physical interpretation | PASS | PASS | PASS |
| Prior work and novelty | PASS | PASS | PASS |
| Exposition | PASS | PASS | REVISE |

### Mathematical rigor · GPT-6.3 Astra · PASS

The separation is rigorously established. The decisive lower bound controls individual private continuations before averaging, avoiding the invalid inference from pooled Choi rank to memory cost. The projection argument preserves the actual continuation and controls both outcome probabilities by amplitude contraction. The numerical estimate is uniform throughout the stated dimension interval. The signed ensemble supplies a valid classical construction for the isolated third deadline, and the compensating preparation remains positive with sufficient returning mass. The figures correctly distinguish exact cancellation from the perturbative estimate. The comparisons with [@memory], Theorem 3 and equation (24), and [@raginsky], Theorem 3.3, correctly identify their respective fixed-strategy and single-decomposition hypotheses. The attribution to [@grandtensor], Theorem 12.456 and Proposition 12.457, agrees with the supplied attribution, although independent verification of the monograph text is unavailable. The article makes no unsupported priority assertion.

- **reset model** — PASS. The public operation, private pooling, reference protection and memory convention are consistent.

- **causal envelope** — PASS. The residual recursion, support isometry, singular-rank bound and geometric tail argument are valid.

- **survivor tree** — PASS. Measurable refinements and support completion establish both directions. The infinite statement requires a consistent tree.

- **exchange graph** — PASS. Choi normalization, exchange symmetry and the trace norm estimate are correct.

- **finite exchange model** — PASS. Sector dimensions, trace multipliers and preparation parameters are consistent.

- **finite exchange envelope** — PASS. Stationarity, four-step replacement, deadline witnesses, returning masses and signed cancellation all check.

- **quadratic storage** — PASS. The cross-block inequalities, projection estimates and rank obstruction yield the stated probability and quadratic order uniformly.

### Mathematical rigor · Gemini 4 Neon · PASS

All seven results and their proofs are rigorous, self-contained, and consistent with the prose and figures. In **causal envelope**, the Choi domination bound, purifying support isometry (including the coordinatewise conjugate convention and nonminimal dilation extension), width bound $d^2-1$, geometric tail convergence, and faithful-test invariance are verified without gaps. In **survivor tree**, the finite-dimensional effective emission span ($\le d^2$), martingale Radon–Nikodym densities on standard Borel spaces, measurable rank-$\le r$ spectral factorizations, and Moore–Penrose isometry completion $(A_v^+ H_v)^{\mathsf T}$ with orthogonal support routing $I-P_v$ rigorously handle measurability and zero-mass nodes without any horizon limit interchange. In **exchange graph**, **finite exchange model**, and **finite exchange envelope**, complete positivity of $L(a,b,\varepsilon)$, stationarity, uniform positivity $t_0\theta_0\succeq 0.15\omega$, $K^4=D$ across all seven sectors, returning-preparation splits ($0.15>1.001e$), and the isolated deadline-three signed ensemble ($\kappa\le\lambda_F j$ uniformly on $8192m\le d\le 8704m$) hold exactly. In **quadratic storage**, the stacked contraction bounds, $L^2$ estimate ($4B_0/\sqrt{b}<0.332<0.34$), rank doubling under bit dephasing, physical probability conversion ($b(1-0.34^2)>0.055>1/32$), and scaling $m=\lfloor d/8192\rfloor$ for $d\ge 131072$ are verified. Both figures match the proofs and caveats, and attributions to [@grandtensor] and cited antecedents are accurately scoped.

- **reset model** — PASS: Well-posed finite-dimensional open-system monitoring model with clear standard Borel measurability, input-first Choi conventions, exact pooled certification, and faithful-test peak coherent dimension.

- **causal envelope** — PASS: Upper bound, eigenvalue formula, monotonicity, simultaneous purifying recursion, nonminimal dilation extension, $d^2-1$ width bound, mean stopping time, geometric tail equivalence, and faithful-test invariance are all rigorously proved and properly attributed.

- **survivor tree** — PASS: Both directions are rigorously proved, including jointly measurable martingale densities, Kraus refinement on the effective emission span, measurable rank-bounded factorizations, and Moore–Penrose instrument completion without horizon limit exchange.

- **exchange graph** — PASS: Channel existence from $R=GG^*/N$, exact dephased and replacement outputs, $s_0=(I_2+X_2/m)\otimes u/2\preceq 3u_B/2$, positive block trace-norm inequality, and symmetry bound $\|\rho-u_F\otimes u_B\otimes\xi_L\|_1\le 2\delta+4\sqrt{v}$ are verified.

- **finite exchange model** — PASS: Orthogonal sector dimensions sum to $d$ uniformly for $m\ge 16$ and $8192m\le d\le 8704m$; all maps, parameters, and the compensating preparation $\theta_0$ are unambiguously specified.

- **finite exchange envelope** — PASS: Complete positivity of $L$, unitality, stationarity, uniform positivity $t_0\theta_0\succeq 0.15\omega$, $K^4=D$, optimal weights, simultaneous $N=m^2$ detector, returning-preparation splits on $T_0$, and isolated classical deadline-three cancellation ($\kappa\le\lambda_F j$) are verified.

- **quadratic storage** — PASS: Perturbed survivor bounds, projected cross-block inequality, direct-integral stacking contractions, numerical $L^2$ bound below $0.34$, rank-doubling kernel test, physical probability exceeding $1/32$ on $u_A$, and $\Theta(d^2)$ scaling for $m=\lfloor d/8192\rfloor$ are verified.

### Mathematical rigor · Claude Opus 5.6 · PASS

I re-derived the seven results by hand and found no consequential error.

**Envelope.** The recursion, support isometry and geometric tail hold, including for nonminimal dilations.

**Model.** Sector weights sum to one. Positivity of $\theta_0$ is tightest on $Q$, where $1-33x-27/32>0.15$. The deviations of $K^i\theta_0$ from $\omega$ vanish at $i=3$, so $K^4=D$ on every sector.

**Isolated third deadline.** The bound $\kappa\le\lambda_F j$ is equivalent to $g\le1296\lambda_F^2x$. Numerically $0.12586<0.1308$ at the worst endpoints. The cross blocks cancel for each private vector, and $g>e$ makes the selected failure admissible.

**Lower bound.** The weakest step is passing from pooled survivors to private histories. Applying the actual continuation as a contraction to the stacked amplitudes handles this without assuming a uniform error per history. The mean square bound evaluates to about $0.331<0.34$, including the $10^{-12}$ errors. The large register probability is at least about $0.055>1/32$. The proof uses only $G_2$ and $G_3$, which supports the claim about the second and third optima. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$. No infinite horizon limit is exchanged with a minimum.

**Attribution.** The envelope, dimension bound and mean are credited to [@grandtensor] and proved here. The monograph text was not supplied, so I checked its locators only against the attribution statement. Other comparisons agree with the supplied readings, and no priority is asserted.

**Optional.** The three-party example appears almost verbatim twice, and $J$ denotes both the Choi map and the exchange involution. Neither affects correctness.

- **reset model** — Sound. Public certification, free classical resources, charged registers and the faithful test are specified. Pooling is clearly distinguished from public-record certification.

- **causal envelope** — Correct. $KD=D$ gives the upper bound and the residual recursion. Maximality makes each nonzero residual singular, giving $d^2-1$. The mean formula, convergence equivalence and geometric tail are justified. The inherited result is credited.

- **survivor tree** — Correct in both directions. Kraus refinement bounds the rank, and the support isometry gives the converse. The text supplies measurable densities and completion off the occupied support. The infinite statement is properly limited to one consistent tree.

- **exchange graph** — Correct. The range of $G$ is the positive eigenspace of the exchange involution. The off-diagonal estimate gives $4\sqrt{v(1-v)}$, and two uses of $\delta$ give the stated bound with any spectator.

- **finite exchange model** — Well defined. Dimensions and traces match, $W$ and $W_X$ are channels, and $\theta_0$ has unit trace. Its positivity is proved in the next theorem.

- **finite exchange envelope** — Correct. The mass on $Q$ from initial $A$ gives matching upper witnesses. The policies on all sectors attain the coefficients. The simultaneous detector needs dimension $N$ only at cut two on $A$. The classical construction at deadline three has enough stationary mass and the required pooled failure.

- **quadratic storage** — Correct. The bounds on $s_P$, $f_Q$, $o$ and $\mu$ follow from the hypotheses. The estimate for $\delta$, the projection argument, the numerical constant and the rank test are valid. The result covers all private refinements and transfers to $u_A$ and the faithful test. The order $d^2$ conclusion follows.

### Physical interpretation · GPT-6.3 Astra · PASS

The physical distinction between unconditional equilibration and timely certification is sound. Complete emission access, absence of feedback and certification after private pooling are explicit throughout. The lower bound addresses the essential difficulty that pooled Choi rank alone cannot establish quantum memory cost. Projection onto $B$ is handled using the actual continuation before averaging, preserving the operational meaning of the probability estimate. The numerical bounds hold uniformly over the stated dimension interval. Both figures accurately represent the relevant mechanisms and distinguish exact cancellation from the perturbed case.

The comparison with [@memory], arXiv 1112.3853v1, pp. 5–6, Proposition 3, Theorem 3 and equation (24), correctly identifies the additional freedom to vary the detector strategy. The classical stopping result and fixed-target domination antecedents are appropriately distinguished from causal quantum realization. The attribution to [@grandtensor], Theorem 12.456 and Proposition 12.457, agrees with the supplied attribution. Independent verification of the monograph text and broader priority remains unresolved. Neither is needed for the self-contained mathematical argument presented here.

- **reset model** — PASS. The operational assumptions and public certification condition preserve arbitrary reference marginals while allowing private pooling.

- **causal envelope** — PASS. Stationarity, purification, support completion and geometric survival estimates establish the stated causal and mean-time conclusions.

- **survivor tree** — PASS. Measurable refinements and support extensions establish both directions. The infinite assertion appropriately requires consistency.

- **exchange graph** — PASS. The exchange symmetry, marginal estimates and trace norm constants are correct, including the spectator extension.

- **finite exchange model** — PASS. Sector dimensions, channel domains, tag operations and compensating preparation are consistent.

- **finite exchange envelope** — PASS. Stationarity, preparation positivity, deadline witnesses, returning-sector allocations and signed-ensemble cancellation establish the claimed implementations.

- **quadratic storage** — PASS. The contraction estimates, uniform numerical bound, dephasing rank obstruction and conversion to physical history probabilities establish the robust quadratic lower bound.

### Physical interpretation · Gemini 4 Neon · PASS

From a mathematical physics perspective, the manuscript is physically well-posed, rigorous, and ready for consolidation. The operational model of repeated collisions with complete emission access, no feedback, reference preservation, free classical storage, and private discards is clearly formulated and physically meaningful, and its independence from the chosen faithful test state and nonminimal dilation is properly established. The main physical contrast—between unconditional equilibration after four collisions, classical optimality at every isolated deadline, and quadratic coherent memory forced by simultaneous optimality at cuts two and three with probability exceeding 1/32—is accurately interpreted without overstatement. The stability hypothesis in the lower bound is transparently stated for unnormalized surviving Choi states, avoiding confusion with conditional-state errors. All seven results and their proofs verify: Choi-order optimality, residual purification, measurable survivor-tree factorization and instrument completion, the symmetry-based exchange inequality, uniform positivity and stationarity of the sector channel across the dimension interval, the signed-ensemble classical cancellation for isolated deadline three, and the projection-contraction rank bound. Both vector figures accurately depict the cancellation mechanism and the exact third-decision block obstruction. Antecedents and the background results of Pélissier (Theorem 12.456 and Proposition 12.457) are properly credited and distinguished from private pooling without unsupported priority claims.

- **reset model** — PASS. Physically clear repeated-collision monitoring model with well-defined exact reset certification, reference preservation, private pooling, and faithful peak-dimension convention.

- **causal envelope** — PASS. Self-contained proof of the Choi-order upper bound, residual purification construction (appropriately attributed to Pélissier, Theorem 12.456), coherent width d^2-1, mean stopping time, geometric tail under convergence, and faithful-test invariance.

- **survivor tree** — PASS. Valid equivalence between bounded coherent memory and measurable rank-bounded survivor trees, with rigorous Radon-Nikodym densities, Moore-Penrose support-isometry completion, and accurate comparison to fixed-strategy comb bounds.

- **exchange graph** — PASS. Verified channel construction, bit-dephasing replacement, state bound s_0 <= 3 u_B / 2, and exact trace-norm inequality 2 delta + 4 sqrt(v) from the flip-exchange symmetry and positive block estimate.

- **finite exchange model** — PASS. Well-defined sectorized collision model with consistent dimensions, weights, and trace-preserving block maps across the stated interval of m and d.

- **finite exchange envelope** — PASS. Verified unitality, uniform positivity t_0 theta_0 >= 0.15 omega, K^4 = D, optimal schedule (0, 0, lambda_F, lambda_F + alpha q, 1), simultaneous detector using dimension m^2 only at cut two on A, and classical signed-ensemble cancellation for isolated deadline three.

- **quadratic storage** — PASS. Verified unnormalized survivor perturbation estimates, L^2 projection-contraction bounds, uniform numerical bound below 0.34, dephasing rank argument yielding probability > 1/32 on u_A, and order-d^2 scaling for all sufficiently large d.

### Physical interpretation · Claude Opus 5.6 · PASS

I rederived the equations by hand and found no material defect.

Physics. Equality of the pooled operation to $q_iD$ gives $q_i\omega\otimes\rho_H$, so the certificate protects every reference. Private pooling is separated from the stronger public-record condition. Emission access, absence of feedback and charged memory are explicit.

Model. The dimensions, trace preservation and stationarity equation agree. The worst sector gives $t_0-27/32>0.152$, so $t_0\theta_0\succeq0.15\omega$ holds.

Isolated third deadline. Here $\kappa^2=hg/63$ and $h=7x$, so $\kappa\le\lambda_Fj$ is exactly $g\le1296\lambda_F^2x$. At the worst endpoints this reads $0.1259\le0.1309$. The $Q,P$ block cancels and the pooled failure has reference marginal $u$.

Lower bound. The root mean square bound is about $0.331$, below $0.34$. The large register therefore has probability at least about $0.055$, above $1/32$. The argument covers all private refinements and uses only the second and third survivors, as the prose says.

Interpretation. The text correctly separates certain equilibration at four from certification at earlier optima. The cost is consistently stated as a dimension.

Attribution. Simultaneous attainment, the $d^2-1$ bound and the optimal mean are credited to [@grandtensor], Theorem 12.456. This matches the supplied attribution. The monograph text was not supplied, so I could not check its wording. Other locators agree with the source readings.

Nonblocking observations. The three-party example appears almost verbatim in the Introduction and the memory section. In the isolated third policy, sectors other than $A$ must delay earlier successes until three. The stated stationarity of withheld replacements covers this.

- **reset model** — Sound. The operational assumptions, public variable, charged resources and norm conventions are explicit. The definition makes certification input independent and valid on all reference extensions while allowing private pooling.

- **causal envelope** — Correct. The upper bound follows from $KD=D$ and complete positivity of the survivor. The residual recursion, support isometry for nonminimal dilations, singularity of each nonzero residual, mean formula and geometric tail all check. Credit to [@grandtensor] is given in the proof and prose.

- **survivor tree** — Correct in both directions. Purification coordinates bound the rank of refined histories, and the node equality gives the converse isometry. The surrounding text supplies joint measurability and completion off the support. The infinite statement is properly limited to a consistent tree.

- **exchange graph** — Correct. The marginals, $s_0$ and the exchange symmetry check. The block estimate gives $4\sqrt{v(1-v)}$, and the triangle inequality gives $2\delta+4\sqrt v$ with an arbitrary spectator.

- **finite exchange model** — Consistent. The sector dimensions sum to $d$, and $W,W_X$ preserve trace. The equation for $\theta_0$ is exactly the stationarity condition. Positivity is proved in the following theorem.

- **finite exchange envelope** — Correct. The witnesses on $A$ match the lower bounds on every sector. The formulas for $F_2,F_3,F_4$ and the available returning mass check, as does $K^4=D$. The signed ensemble is feasible throughout the dimension interval and gives a classical detector for the isolated third deadline. The simultaneous detector uses dimension $m^2$ only at the stated cut.

- **quadratic storage** — Correct. The survivor errors give the stated bounds on $b,o,\mu,s_P,f_Q$. The amplitude projection, cross block and rank arguments hold for each refinement before averaging. The numerical bound is uniform, and $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$. The probability, robustness and order $d^2$ conclusions follow as stated.

### Prior work and novelty · GPT-6.3 Astra · PASS

The manuscript correctly identifies the substantive advance as the quadratic memory separation under private pooling. It attributes simultaneous attainment, the coherent upper bound and the optimal mean to [@grandtensor], Theorem 12.456, and distinguishes Proposition 12.457's stronger disclosure condition. These attributions agree with the supplied description, although the monograph text was unavailable for independent verification. The closest reviewed antecedent is [@memory], preprint pp. 5–6, Proposition 3, Theorem 3 and equation (24). Its counterexample establishes incompatibility of separately minimized costs for a fixed strategy. The present construction establishes a quantitative obstruction across all detectors compatible with the prescribed public operations, despite classical attainment at every isolated deadline. The distinction is mathematically consequential and supported by the proofs. The comparisons with classical stopping, replacement coefficients, environmental realization and Schmidt number accurately delimit their contributions. The signed ensemble and the lower bound address the same freedom to refine private outcomes. The numerical estimates hold uniformly over the specified dimension interval. No unsupported priority assertion or material attribution defect was found. Broader literature priority remains unresolved.

- **reset model** — PASS. The public operation, complete emission access and coherent storage convention specify the resource problem precisely.

- **causal envelope** — PASS. Correctly attributed background. The residual recursion, support extension, uniform dimension bound and mean follow from the stated argument.

- **survivor tree** — PASS. Both directions justify optimizing over compatible detectors beyond the fixed-strategy criterion of [@memory]. The infinite assertion requires a consistent tree.

- **exchange graph** — PASS. The exchange symmetry and marginal estimates establish the stated quantitative constraint independently of the Schmidt number antecedent.

- **finite exchange model** — PASS. Sector dimensions, trace multipliers and compensating preparation are consistent with the subsequent verification.

- **finite exchange envelope** — PASS. The stationary balance, deadline witnesses and signed ensemble cancellation establish the required isolated and simultaneous constructions.

- **quadratic storage** — PASS. The continuation estimates control arbitrary private refinements. The dephasing rank obstruction and uniform numerical bound establish the claimed probability and quadratic order.

### Prior work and novelty · Gemini 4 Neon · PASS

Through the novelty and attribution lens, the manuscript passes consolidation without material defects. Background results—simultaneous deadline optimality by purifying the surviving operation, the $d^2-1$ coherent dimension bound, and the optimal mean stopping time—are accurately credited to A. Pélissier [@grandtensor], Theorem 12.456, and proved self-containedly in **causal envelope**. The private-pooling certification rule is cleanly distinguished from the stronger public-record condition of [@grandtensor], Proposition 12.457. Comparisons with supplied antecedents match their actual hypotheses, editions, and scope: fixed-start strong uniform times in [@aldous] (1986 technical report, Proposition (3.2)), fixed-target vs free-target Doeblin decompositions in [@doeblin] (v2, Proposition III.3 and Section V.A, equation (V.10)) and [@exclusion] (v3, Definition 7), non-causal Radon–Nikodym dilations in [@raginsky] (preprint v3, Theorems 3.1, 3.3, 4.2), sequential realization in [@lite07f2e6c24] (v2, Theorem 3), fixed-strategy memory cost and the two-cut incompatibility example in [@memory] (v1, Proposition 3, Theorem 3, equation (24)), and ensemble Schmidt-number witnesses in [@schmidt] (v4, Definition 1, Lemma 1). The genuine advances—the channel-connected Borel tree criterion in **survivor tree** and the explicit $\Theta(d^2)$ simultaneous-vs-isolated coherent memory separation with $10^{-12}$ survivor stability in **exchange graph**, **finite exchange model**, **finite exchange envelope**, and **quadratic storage**—are rigorously established, uniformly verified for all sufficiently large $d$, and accurately illustrated by both figures. No overbroad priority claims appear.

- **reset model** — PASS. Well-posed framework specifying private pooling, standard Borel kernels, faithful stationary state, and peak coherent dimension; clearly separates private pooling from the public-record condition of [@grandtensor], Proposition 12.457.

- **causal envelope** — PASS. Properly treated as self-contained background attributed to [@grandtensor], Theorem 12.456, and accurately contrasted with [@aldous], [@doeblin], [@exclusion], and [@raginsky]; all proofs, bounds, and convergence equivalences hold.

- **survivor tree** — PASS. Genuine extension from the fixed-strategy finite-cut criterion of [@memory] (Proposition 3, Theorem 3) and [@lite07f2e6c24] (Theorem 3) to channel-connected strategy optimization and Borel kernels; infinite-horizon claim stays restricted to a single consistent tree.

- **exchange graph** — PASS. Self-contained quantitative symmetry and trace-norm estimate ($2\delta+4\sqrt{v}$) with verified constants and complete proof, introducing the core mechanism for the rank lower bound.

- **finite exchange model** — PASS. Explicitly defined family uniformly parameterized over $m\ge16$ and $8192m\le d\le8704m$ with consistent sector dimensions, channel maps, and compensating preparation.

- **finite exchange envelope** — PASS. Complete, verified proof of unitality, $K^4=D$, exact deadline coefficients, simultaneous $N=m^2$ realization, and classical isolated realizations including the signed-ensemble cross-block cancellation; Figure 1 matches the proof.

- **quadratic storage** — PASS. Rigorously proves the main novel $\Theta(d^2)$ separation with probability $>1/32$ and $10^{-12}$ survivor-perturbation stability, contextualizing the ensemble obstruction against [@schmidt] without overclaiming; Figure 2 accurately depicts the exact case.

### Prior work and novelty · Claude Opus 5.6 · PASS

I found no material defect in proof or attribution.

Antecedents. Simultaneous attainment, the bound $d^2-1$ and the optimal mean are credited to [@grandtensor], Theorem 12.456, and the public-record condition of Proposition 12.457 is separated from private pooling. The monograph text was unavailable, so I confirmed only agreement with the supplied description. The fixed-start theorem of [@aldous], the singleton case of [@doeblin] (V.10), $\alpha_+$ in [@exclusion] and the single-deadline measurement of [@raginsky] are given their correct scope. The closest memory antecedent, [@memory], Theorem 3 and equation (24), already shows incompatible cuts for a fixed strategy. The article says so and identifies the difference: the detector may vary, and the forced dimension is quadratic. No unsupported priority is asserted.

Proof checks. I rederived stationarity, $t_0\theta_0\succeq0.15\omega$, $K^4=D$ and all five coefficients. The classical cancellation needs $g\le1296\lambda_F^2x$. Here $g\le0.1259$ and the right side is at least $0.1308$. In the lower bound $4B_0/\sqrt b\approx0.331<0.34$, so the large-width probability exceeds $0.055>1/32$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$. Attaining deadlines two and three alone gives both survivor identities, which supports the abstract.

Nonblocking remarks. The tail estimate $1-p_{nj}\le(1-p_j)^n$ has close antecedents in [@doeblin], Lemma III.8(3), and [@exclusion], Corollary 4. It is proved in full as background without a novelty claim. In the signed ensemble, "equal signs" means equally likely signs, as the figure caption confirms.

- **reset model** — Sound. The target is fixed, certification applies to the pooled public operation, and every quantum system crossing a cut is charged. The distinction from the stronger public-record condition is explicit.

- **causal envelope** — Correct and properly presented as background credited to [@grandtensor], Theorem 12.456. The recursion, support isometry, singular residual, mean formula and convergence criterion all check. The geometric tail is elementary and is not claimed as new.

- **survivor tree** — Correct in both directions, with measurability and completion off the support supplied in the surrounding text. The relation to the fixed-strategy criterion of [@memory] is accurate, including the freedom to change the detector on free inputs. The infinite statement is limited to a consistent tree.

- **exchange graph** — Correct. $R$ has reference marginal $u$, dephasing gives $u\otimes u_B$, and the positive eigenspace of $J$ is the range of $G$. The constants $2\delta+4\sqrt v$ follow from the block inequality and the triangle inequality.

- **finite exchange model** — Consistent. The sector dimensions sum to $d$, $W$ and $W_X$ preserve trace, and the equation for $\theta_0$ is exactly the stationarity condition. Positivity is proved in the following theorem.

- **finite exchange envelope** — Correct. The coefficients $0,0,\lambda_F,\lambda_F+\alpha q,1$ have matching witnesses and policies. The return through $T_0$ satisfies $0.15>1.001e$. The isolated third-deadline construction is classical and its pooled failure is $\alpha e u\otimes u_P$.

- **quadratic storage** — Correct and supported as the main advance over the cited antecedents. The projection, contraction and mean square estimates hold for every private refinement. The numerical margin is uniform in the allowed range, and the robustness claim is limited to the two stated unnormalized errors.

### Exposition · GPT-6.3 Astra · PASS

The article gives a clear route from exact equilibration to the obstruction created by consecutive optimal decisions. It explains why pooled Choi rank cannot establish a memory lower bound before introducing the refinement criterion. The exchange construction, signed ensemble and positivity argument then address that obstruction directly. Both figures accurately represent the corresponding proofs, including the distinction between exact and perturbed survivors.

The comparisons appropriately distinguish classical simultaneous attainment, fixed-target domination, environmental realization and memory minimization for a fixed strategy. The example following Theorem 3 of [@memory] receives explicit credit. The attribution of simultaneous attainment, the coherent upper bound and the optimal mean to [@grandtensor], Theorem 12.456, agrees with the supplied attribution. Proposition 12.457 is correctly distinguished by its stronger disclosure condition. Independent verification of the monograph remains unavailable. The article makes no unsupported priority assertion.

The dimension-dependent estimates are uniform over the stated interval. The measurable refinement argument includes normalization, zero-mass histories and completion outside occupied supports. The infinite construction uses consistent instruments directly. The robustness conclusion is restricted to the two specified unnormalized survivor errors. No material exposition or proof defect requires correction.

- **reset model** — PASS. The operational assumptions, public certification rule, Choi normalization and memory convention are explicit and consistent.

- **causal envelope** — PASS. The residual recursion, support isometry, uniform dimension bound and extended mean are justified. The geometric estimate establishes summability under the stated hypothesis.

- **survivor tree** — PASS. Both realization directions are explained, including measurable densities, discarded refinements and support completion. The distinction from fixed-strategy optimization is accurate.

- **exchange graph** — PASS. The Choi normalization, exchange symmetry and trace norm estimate follow from the displayed calculations, including the spectator case.

- **finite exchange model** — PASS. Sector dimensions, transition rules and compensating preparation are specified consistently.

- **finite exchange envelope** — PASS. The positivity bounds, stationary compensation, deadline witnesses and returning-sector construction check out. The signed ensemble supplies the claimed classical isolated optimum with sufficient stationary mass.

- **quadratic storage** — PASS. The componentwise coherence inequality, projection estimates, uniform numerical bound and rank obstruction support the claimed probability and quadratic scaling.

### Exposition · Gemini 4 Neon · PASS

The manuscript gives a clear, self-contained exposition suitable for mathematical physics, opening with an accessible physical formulation of heralded exact reset and tracing a concise route from the simultaneous envelope **causal envelope** through the private-refinement characterization **survivor tree** to the finite-dimensional separation **finite exchange envelope** and **quadratic storage**. Proof obstacles are motivated before the formal machinery in every section, and the concluding discussion ties the quadratic storage cost back to the physics of recognizing every earlier reset opportunity rather than waiting for deterministic equilibration at $K^4=D$. Attribution is accurate and disciplined: simultaneous optimality, the $d^2-1$ upper bound and the optimal mean are credited to A. Pélissier [@grandtensor], Theorem 12.456, while private pooling is explicitly distinguished from the stronger public-record condition of Proposition 12.457; antecedents [@aldous], [@doeblin], [@exclusion], [@raginsky], [@lite07f2e6c24], [@memory] and [@schmidt] are cited with exact preprint editions and locators without overstated priority. Prose, proofs and both figures are mathematically consistent across trace-norm conventions, uniform dimension intervals ($8192m\le d\le 8704m$), measurable selection details and stability hypotheses. Two minor non-consequential preferences were noted: the local reuse of $v$ as a dummy vector and then a scalar in **exchange graph**, and brief repetition of the [@memory] counterexample between the Introduction and Section 2; neither introduces ambiguity or warrants revision.

- **reset model** — PASS. Clear, self-contained operational definitions and Choi conventions; surrounding prose properly explains reference preservation, trace-norm normalization and the distinction from [@grandtensor], Proposition 12.457.

- **causal envelope** — PASS. Clean self-contained proof properly crediting [@grandtensor], Theorem 12.456, and [@raginsky]; the post-proof remark clearly explains the $d^2-1$ column count for nonminimal dilations.

- **survivor tree** — PASS. Well-motivated transition from pooled rank to compatible trees; surrounding prose explicitly supplies the Borel martingale-density construction and measurable Moore–Penrose completion without assuming an infinite-horizon limit exchange.

- **exchange graph** — PASS. Concise symmetry-based estimate clearly motivated before the statement; the local reuse of $v$ as a dummy input vector and then a scalar error is harmless and unambiguous in context.

- **finite exchange model** — PASS. Sector roles, tag identifications and parameter choices (including distinguishing channel parameter $q$ from stopping probabilities $q_i$) are clearly signposted before the formal specification.

- **finite exchange envelope** — PASS. Uniform estimates, $K^4=D$, simultaneous $N$-dimensional construction and isolated classical cancellation are all consistent with the prose and Figure 1.

- **quadratic storage** — PASS. Reader route cleanly links the exact Figure 2 picture to the perturbed stability argument, uniform numerical bound, rank-doubling test and $m=\lfloor d/8192\rfloor$ scaling.

### Exposition · Claude Opus 5.6 · REVISE

The route from the physical question through exact reset, private refinements, the exchange estimate and the two consecutive optima is clear and agrees with the proofs. I rechecked the main equations by hand and found no scientific gap. The abstract's claim about the second and third optima alone is supported by the zero-error case of the survivor hypotheses, since $p_1=0$. Both figures match the exact calculations, and their captions correctly separate private components from pooled certification. Inherited results are credited to [@grandtensor], and the stronger public-record condition is distinguished. The monograph text was not supplied, so its theorem locators rest on the attribution provided.

Two statements need local wording repairs.

First, the last sentence of **quadratic storage** omits a minimum. Peak coherent dimension is defined for a detector, and a simultaneously optimal detector may store superfluous quantum systems of any dimension. The bound $d^2-1$ therefore controls the minimum over simultaneously optimal detectors. As written, the quantity said to have order $d^2$ is undefined for a channel.

Second, the isolated construction in **finite exchange envelope** uses $\sqrt\alpha v\pm\sqrt\kappa v_X$ "with equal signs". The argument needs the two relative signs to be equally likely. Read literally, the phrase fixes one sign and leaves the $B,X$ cross terms in the mean outer product. The surrounding text and first figure caption give the correct meaning, but the proof should state it.

Repeating the fixed-strategy counterexample in the Introduction and the memory section is a matter of preference and needs no change.

- **reset model** — Pass. Access, charging of quantum systems, private pooling and the peak convention are explicit. Peak dimension is defined for a detector, so statements about a channel must minimize over detectors.

- **causal envelope** — Pass. The bound, residual recursion, support isometry, singular residual, mean formula and geometric tail are correct. The simultaneous construction, dimension bound and mean are credited to [@grandtensor].

- **survivor tree** — Pass. Both directions are argued. The text supplies measurable densities, the pseudoinverse form of the isometry and completion off the occupied support. The infinite statement is properly restricted to one consistent tree.

- **exchange graph** — Pass. The reference marginal, $s_0$, the invariance of the graph range and the estimate $2\delta+4\sqrt v$ all check. The text explains the role of the symmetry before the lemma.

- **finite exchange model** — Pass. The dimensions, trace multipliers and compensating preparation are consistent, and the sector weights sum to one. The surrounding text explains the function of each sector.

- **finite exchange envelope** — Revise wording only. Positivity, the coefficients, $K^4=D$, the simultaneous detector, the $T_0$ schedule and $\kappa\le\lambda_Fj$ check. The phrase "with equal signs" must say that the two relative signs are equally likely.

- **quadratic storage** — Revise the statement only. The cross block, projection and rank arguments check. The root mean square bound is about $0.331$, below $0.34$, and the resulting probability is about $0.055$, above $1/32$. The final sentence must minimize peak dimension over simultaneously optimal detectors.

## Consolidated manuscript 1

| Review | Astra | Gemini | Claude |
|---|---|---|---|
| Mathematical rigor | REVISE | PASS | PASS |
| Physical interpretation | PASS | PASS | PASS |
| Prior work and novelty | REVISE | PASS | PASS |
| Exposition | REVISE | PASS | PASS |

### Mathematical rigor · GPT-6.3 Astra · REVISE

All seven numbered results withstand the rigor checks. The closing assertion that reducing the simultaneous width below $N$ remains open is incorrect. Let $z_j$ form a maximally entangled orthonormal basis of $F\otimes O$. The rank-$N-1$ densities $\xi_j=G(I-z_jz_j^*)G^*/(N-1)$ average to $R$ and have uniform reference marginal. Retain their purifications as private alternatives using **survivor tree**. Suppressing the uniform tag, put $A_j=(\mathrm{id}_F\otimes E)\xi_j$ and $U=I/(2N)$. Then $A_j$ is a rank-$2(N-1)$ projection divided by $2(N-1)$, while replacement gives $U$. Assign $eA_j$ to failure on $P$. The Schur complement of the successful $Q$ block is $$2gA_jU(A_j+U)^{-1}-eA_j=\left(\frac{2g(N-1)}{2N-1}-e\right)A_j.$$ This is positive semidefinite because $2(N-1)h\ge510\cdot7/8704>e$. Restoring the tag and survivor weight gives averaged failure $\alpha e u\otimes u_P$. These failures reset at four. Thus width $N-1$ already preserves both announcements. The quadratic separation remains valid. The attribution to [@grandtensor] distinguishes the inherited simultaneous construction from the stronger public-record condition correctly.

- **reset model** — PASS. The certification, private pooling, dilation access and faithful dimension test are consistent.

- **causal envelope** — PASS. The propagated residual, support isometry, singular-rank bound and geometric tail establish the stated conclusions, with appropriate credit to [@grandtensor], Theorem 12.456.

- **survivor tree** — PASS. Measurable refinement, normalization on unused supports and continuation of discarded labels justify both directions. The infinite assertion requires a consistent tree.

- **exchange graph** — PASS. The Choi normalization, exchange symmetry and marginal trace-norm estimates hold with the stated constants.

- **finite exchange model** — PASS. Sector dimensions, trace multipliers and compensating preparation are consistent.

- **finite exchange envelope** — PASS. The stationary balance, returning-sector inequalities, deadline bounds and signed cancellation construction hold uniformly. Width $N$ is a sufficient bound.

- **quadratic storage** — PASS. The contraction estimates, projected rank obstruction, numerical margin and conversion to unconditional probability establish the quadratic lower bound, including the stated perturbation tolerance.

### Mathematical rigor · Gemini 4 Neon · PASS

All seven results and their standalone proofs are mathematically rigorous and consistent with the surrounding exposition and figures. The monitoring model in **reset model** is well posed, and **causal envelope** establishes the sharp cumulative bounds, simultaneous residual-purification construction (properly attributed to [@grandtensor], Theorem 12.456), peak dimension bound $d^2-1$, extended mean formula, and convergence equivalence via a valid eigenvalue-norm estimate and geometric tail decay. In **survivor tree**, both directions hold for finite horizons: martingale Radon-Nikodym differentiation yields jointly measurable densities on standard Borel spaces, while eigenvalue-stratified Gram-Schmidt and the Moore-Penrose formula $(A_v^+ H_v)^{\mathsf T}$ verify support normalization $P_v=(A_v^+ A_v)^{\mathsf T}$ and measurable completion without exchanging an infinite-horizon limit with a minimum. The exchange estimate in **exchange graph** is exact, including the block-matrix Cauchy-Schwarz bound and constant $4$. For **finite exchange model** and **finite exchange envelope**, complete positivity, trace preservation, unitality, $t_0\theta_0\succeq 0.15\omega$, $K^4=D$, the $T_0$ returning-mass recursion, and the isolated classical signed-ensemble cancellation ($\kappa\le\lambda_F j$) all check out uniformly over $m\ge 16$ and $8192m\le d\le 8704m$. In **quadratic storage**, the stacked-component contraction, $L^2$ triangle inequality, numerical bound $4B_0/\sqrt{b}<0.34$ at $\epsilon=10^{-12}$, dephasing rank-doubling test, and probability bound $>1/32$ on $u_A$ are verified, with $m=\lfloor d/8192\rfloor$ covering every $d\ge 131072$. Attribution and scope comparisons with [@grandtensor], [@aldous], [@doeblin], [@exclusion], [@raginsky], [@lite07f2e6c24], [@memory], and [@schmidt] match the supplied readings.

- **reset model** — PASS. Well-posed definition of the collision monitoring experiment, private pooling vs public announcement, Choi convention, fixed-target coefficients $p_i$, and faithful-test peak coherent dimension.

- **causal envelope** — PASS. Complete proof of upper bounds, exact eigenvalue formula, support isometry (with correct coordinatewise conjugation) for nonminimal dilations, rank bound $d^2-1$, extended mean, geometric tail decay under $p_j>0$, and faithfulness independence; properly credited to [@grandtensor], Theorem 12.456.

- **survivor tree** — PASS. Both finite-horizon directions are rigorously proved, including measurable density selection via martingale convergence, measurable Kraus factorization, exact Moore-Penrose support completion $(A_v^+ H_v)^{\mathsf T}$ with $(A_v^+ A_v)^{\mathsf T}$ projection, and accurate distinction from fixed-strategy bounds in [@memory] and infinite-horizon limits.

- **exchange graph** — PASS. Exact verification of $V$ as a channel, $EV=TV=D_{u_B}$, $s_0=(I_2+X_2/m)\otimes u/2\preceq 3u_B/2$ for $m\ge 16$, block-matrix trace-norm bound $\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B')}$, and $\|\rho-u_F\otimes u_B\otimes\xi_L\|_1\le 2\delta+4\sqrt{\gamma}$.

- **finite exchange model** — PASS. Sector dimensions sum to $d$, equilibrium weights sum to $1$, maps $L(a,b,\varepsilon)$, $W$, $W_X$, and compensating operator $\theta_0$ are well defined over $m\ge 16$ and $8192m\le d\le 8704m$.

- **finite exchange envelope** — PASS. Verified complete positivity and trace preservation of $L,W,W_X$, unitality, uniform positivity $t_0\theta_0\succeq 0.15\omega$, $K^4=D$, exact $Q$-sector upper bounds, simultaneous $N=m^2$ construction including $T_0$ returning-mass bounds ($0.15>1.001e$), and isolated classical third-deadline signed-ensemble cancellation ($\kappa\le\lambda_F j$ uniformly).

- **quadratic storage** — PASS. Verified error bounds on $b,o,\mu,f_Q,s_P$, componentwise cross-block bound on $\delta$, stacked contraction reverse triangle inequalities, $L^2$ estimate $4B_0/\sqrt{b}<0.34$ at $\epsilon=10^{-12}$, rank-doubling lower bound $D'\ge 1$, probability $>1/32$ on $u_A$, and $\Theta(d^2)$ scaling via $m=\lfloor d/8192\rfloor$ for $d\ge 131072$.

### Mathematical rigor · Claude Opus 5.6 · PASS

I rechecked every equation and limiting step by hand and found no material defect.

Envelope. The recursion follows from $K\omega=\omega$, maximality makes each nonzero residual singular, and the tail bound needs only one positive $p_j$. No limit is exchanged with a minimum.

Model. The sector masses sum to one. Stationarity cancels exactly, using $W(u_B)=WV(u)=q\omega+eu_P$. The least coefficient of $t_0\theta_0$ relative to $\omega$ is $1-19.625x-27/32>0.15$. The formulas for $F_2,F_3,F_4$ follow by substitution.

Isolated third deadline. The condition $\kappa\le\lambda_Fj$ is equivalent to $g\le1296\lambda_F^2x$. At the worst endpoints this reads $0.1259<0.1308$. The cross blocks cancel for each ensemble member, so the selected failure is dominated before pooling.

Lower bound. The projection is applied to amplitudes with the continuation held fixed, so no uniform conditional error is assumed. The zero-error constant is $4\sqrt{7/1031}<0.33$. At $\epsilon=10^{-12}$ the bound is about $0.331<0.34$. Histories with large or unbounded registers already count toward the conclusion, so the rank bound is needed only at width at most $N/2$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$.

Attribution. Simultaneous optimality, the dimension bound and the mean are credited to [@grandtensor], Theorem 12.456. The public-record condition of Proposition 12.457 is kept distinct. I could not inspect the monograph, so this check covers consistency with the supplied attribution only. The other comparisons agree with the supplied readings and editions. No unsupported priority claim appears.

The figures and prose agree with the proofs. Robustness is limited to the unnormalized survivors, and the gap between $N/2$ and $N$ is stated as open.

- **reset model** — Pass. The certificate, public record, charged registers and faithful test are specified. Requiring the operation of $\tau=i$ to equal $q_iD$ protects every reference extension and permits private pooling.

- **causal envelope** — Pass. The upper bound, recursion, support isometry for nonminimal dilations, termination, width $d^2-1$, mean formula and convergence equivalence are all proved. Background results are credited to [@grandtensor] and [@raginsky].

- **survivor tree** — Pass. Both directions hold. The text supplies measurable densities, factors and the completion $(A_v^{+}H_v)^{\mathsf T}$, whose squared sum is the support projection. The infinite statement is restricted to a consistent tree, and the possible change of detector on free inputs is stated.

- **exchange graph** — Pass. The range of $G$ is exactly the positive eigenspace of the bit flip combined with the exchange. The block estimate gives $4\sqrt{\gamma(1-\gamma)}$, and two uses of $\delta$ give the stated bound. The bound on $s_0$ holds since $1+1/m\le3/2$.

- **finite exchange model** — Pass. Dimensions and trace multipliers are consistent, $L$ is completely positive by the two sector vectors, and $\theta_0$ is defined by the stationarity equation. Its positivity is proved in the following theorem.

- **finite exchange envelope** — Pass. The $Q$ mass bounds match the constructed schedule, all initial sectors including $T_0$ are covered, and $K^4=D$ holds. The isolated third detector uses only classical records, and its pooled failure is $\alpha e\,u\otimes u_P$.

- **quadratic storage** — Pass. The survivor masses, cross block inequality, amplitude projection, $L^2$ estimate and rank test are correct. The physical probability is at least $b(1-0.34^2)>1/32$, uniformly over the dimension interval. The quadratic order follows for all sufficiently large $d$.

### Physical interpretation · GPT-6.3 Astra · PASS

The physical distinction between unconditional equilibration and heralded exact reset is sound. Complete emission access, fresh dilations, absence of feedback and private pooling are essential hypotheses and are stated explicitly. The isolated third-deadline construction uses a coherent superposition within a collision while transmitting only a classical label across the cut. The simultaneous lower bound correctly considers every compatible private refinement. Its probability estimate concerns all runs on $u_A$, and faithfulness transfers the obstruction to the peak convention.

The compensating preparation, cancellation coefficient, terminal block estimates and numerical margins hold uniformly over the stated dimension interval. The robustness claim controls unnormalized survivors and correctly avoids inference from conditional errors alone. No unjustified infinite-horizon optimization or exchange of limits is required.

The attribution to [@grandtensor], Theorem 12.456 and Proposition 12.457, matches the supplied attribution. The comparison with [@memory], Proposition 3, Theorem 3 and equation (24), correctly distinguishes incompatibility for a fixed strategy from the quadratic obstruction across all compatible detectors. The manuscript makes no unsupported priority claim. Both figures accurately represent the corresponding physical operations.

- **reset model** — PASS. The public operation criterion ensures reference-independent certification while permitting private pooling. The memory convention is operationally meaningful.

- **causal envelope** — PASS. Stationarity propagates successes, the support isometry implements the residual recursion, and the geometric estimate establishes finite mean under convergence.

- **survivor tree** — PASS. Measurable refinements preserve the actual continuation. The support completion gives normalized instruments without additional live storage.

- **exchange graph** — PASS. The Choi normalization, exchange symmetry, marginal comparison and trace-norm constants are correct.

- **finite exchange model** — PASS. Sector dimensions, preparation rules and tagged completely positive maps consistently specify the collision channel.

- **finite exchange envelope** — PASS. Stationarity, four-step replacement, returning-sector feasibility and signed-ensemble cancellation establish both simultaneous and isolated attainability.

- **quadratic storage** — PASS. The projection estimate, positive-block inequalities, uniform numerical bound and rank obstruction yield the claimed unconditional probability and quadratic scaling.

### Physical interpretation · Gemini 4 Neon · PASS

Through the physics lens, the manuscript presents a rigorous, well-motivated analysis of the coherent memory cost of certifying exact equilibration from complete emissions of a finite-dimensional collision model without feedback. The physical assumptions—fresh copies of a fixed isometric dilation, complete emission access, faithful invariant state, no feedback, free classical records and private discards, and public announcement of the first reset time only—are stated transparently and never overstated. The operational meaning of exact reset as reference-preserving decoupling is accurately connected to open-system monitoring and strong uniform times, and the Choi exchange symmetry is carefully distinguished from any action on the inaccessible reference. The physical significance is clear: even for unital channels that equilibrate completely in four collisions and admit classical optimal monitors at every isolated deadline, attaining the second and third optima simultaneously forces coherent memory of order $d^2$ with probability exceeding $1/32$ on $u_A$, proving order-sharpness of the $d^2-1$ upper bound of [@grandtensor], Theorem 12.456, under private pooling rather than the stronger public-record condition of Proposition 12.457. Robustness is appropriately qualified as holding for trace-norm perturbations of the unnormalized surviving states, which control both survival probabilities and correlations, without overclaiming under weaker conditional-state bounds. All seven claims, numerical estimates, limits, attributions, and figures are physically consistent and mathematically sound, with no material defects requiring revision.

- **reset model** — PASS. Well-posed collision-model monitoring setup with clear operational definitions of reference-decoupling exact reset, private pooling, and faithful-state peak coherent dimension.

- **causal envelope** — PASS. Rigorous proof of the optimal cumulative reset envelope, residual-purification construction with width at most $d^2-1$ (properly attributed to [@grandtensor], Theorem 12.456), finite-mean equivalence to $K^i\to D$, and invariance to nonminimal dilations and faithful test choice.

- **survivor tree** — PASS. Sound finite-horizon tree characterization of bounded coherent memory with free classical records and private pooling, accurately contrasting variable detectors against fixed-comb criteria in [@memory] and avoiding unproved infinite-horizon limit exchanges.

- **exchange graph** — PASS. Verified Choi construction, uniform dephasing property, $s_0\preceq 3u_B/2$, and quantitative exchange-symmetry bound $2\delta+4\sqrt{\gamma}$, clearly framed as a Choi-state correlation rather than a reference operation.

- **finite exchange model** — PASS. Consistent seven-sector unital collision model with well-defined sector dimensions, parameters, and compensating preparation uniformly over $m\ge 16$ and $8192m\le d\le 8704m$.

- **finite exchange envelope** — PASS. Verified complete positivity, unitality, $K^4=D$, exact deadline optima, simultaneous $m^2$-dimensional monitor, and classical isolated-deadline constructions including the signed cross-block cancellation at deadline three.

- **quadratic storage** — PASS. Rigorous lower bound showing coherent dimension above $N/2$ with probability exceeding $1/32$ on $u_A$, uniform numerical bounds under $10^{-12}$ unnormalized survivor perturbations, appropriate physical qualification of the stability hypothesis, and order-$d^2$ worst-case scaling.

### Physical interpretation · Claude Opus 5.6 · PASS

No consequential defect found. I rederived the main steps by hand.

Model: stationarity balances sector by sector. $W$ and $W_X$ preserve trace. Since $33x<0.0041$ and the largest negative term is $27/32$, $t_0\theta_0\succeq0.15\omega$ holds. $K^4=D$ holds on every sector.

Isolated third deadline: $\kappa\le\lambda_Fj$ is equivalent to $g\le1296\lambda_F^2x$, which holds at both ends of the interval. The $Q,P$ block cancels for either relative sign, and the pooled failure is $\alpha e\,u\otimes u_P$.

Lower bound: the actual continuation is kept on each refinement, and the projection error is controlled before conditioning. At $\epsilon=10^{-12}$ I obtain about $0.331$, below $0.34$. The resulting probability is about $0.055$, above $1/32$.

Physics: the certificate protects arbitrary references. The memory convention charges the correct cut, and the bound does not depend on the chosen dilation. The text correctly contrasts certain reset at collision four with the cost of meeting deadlines two and three together. Full emission access, unnormalized error tolerance and the gap between $N/2$ and $N$ are stated as limits.

Attribution: Theorem 12.456 is credited for simultaneous optimality, the upper bound and the mean. Proposition 12.457 is kept distinct as the public-record condition. This matches the supplied attribution, but the monograph text was not available for direct checking. No priority is claimed.

Preferences only: the proved quadratic coefficient is small, about $6.6\times10^{-9}$, and could be called unoptimized. The lower limit on $d/m$ also makes $h/g$ small, which the model discussion could mention.

- **reset model** — Sound. The access, feedback, public record and memory conventions are explicit. Equality of the pooled operation to $q_iD$ gives input-independent probability and decoupling from every reference. Private refinements are correctly exempt.

- **causal envelope** — Correct. The recursion, support isometry for nonminimal dilations, singular residual bound $d^2-1$, mean formula and geometric tail all check. The simultaneous construction, dimension bound and mean are credited to Theorem 12.456.

- **survivor tree** — Correct in both directions. Private discards become refinements with the same physical continuation, and retained purifications realize the converse. The infinite statement is properly limited to a consistent tree. The distinction from the fixed-strategy criterion is accurate.

- **exchange graph** — Correct. The range of $G$ is the full positive eigenspace of the bit flip combined with the exchange. The block estimate gives $4\sqrt{\gamma}$, and the marginal comparison adds the second $\delta$. The spectator is handled properly.

- **finite exchange model** — Consistent. The dimensions sum to $d$, the masses match the uniform state, and all sector maps are completely positive and trace preserving once $\theta_0$ is shown positive in the next theorem. The physical role of each sector is explained.

- **finite exchange envelope** — Correct. The $Q$ probabilities from $u_A$ give matching upper bounds. The policies on all sectors attain them, including the returning preparation on $T_0$. The signed ensemble gives a classical isolated third optimum. Memory $N$ is needed by this detector only on $A$ at cut two.

- **quadratic storage** — Correct. The cross-block bound, stacked projection estimate, mean-square exchange bound and kernel test give the stated probability and tolerance. The choice $m=\lfloor d/8192\rfloor$ covers every $d\ge131072$. With the $d^2-1$ upper bound this proves worst-case order $d^2$.

### Prior work and novelty · GPT-6.3 Astra · REVISE

The quadratic separation survives scrutiny. The comparison with [@memory], arXiv 1112.3853v1, p. 6, Theorem 3 and equation (24), correctly distinguishes incompatible cuts of a fixed strategy from optimization over all compatible detectors. Attribution to [@grandtensor] matches the supplied attribution, although the monograph text was unavailable for independent verification.

The closing assertion that reducing width below $N$ remains open is incorrect. Choose an orthonormal maximally entangled basis $z_j$ of $F\otimes O$, put $v_j=Gz_j$, and uniformly mix $\xi_j=(GG^*-v_jv_j^*)/(N-1)$. Their average is $R$, and each has rank $N-1$. Suppress the uniform output tag. Dephasing gives $\rho_j$ uniform on a subspace of dimension $2(N-1)$, while replacement gives $U=I/(2N)$. Select failure $e\rho_j$ in $P$. With $C_j=(\rho_j+U)/2$ and $Z_j=(\rho_j-U)/2$, positivity of the remaining success follows by the Schur complement from $$g(C_j-Z_jC_j^{-1}Z_j)\succeq e\rho_j.$$ This reduces to $2g(N-1)/(2N-1)\ge e$, which holds throughout the stated interval. The averaged failure is the required replacement. The tree realization therefore permits width $N-1$. This affects the outlook alone and leaves all seven assigned results intact.

- **reset model** — PASS. The public certificate and private pooling convention are precise.

- **causal envelope** — PASS. The residual recursion, support extension, uniform width and mean are justified and appropriately attributed.

- **survivor tree** — PASS. Measurable refinements and support completions establish both directions. The fixed-strategy antecedent is distinguished correctly.

- **exchange graph** — PASS. The exchange symmetry and trace-norm estimates follow from the stated block inequality.

- **finite exchange model** — PASS. Sector dimensions, normalization and compensating preparation are consistent.

- **finite exchange envelope** — PASS. Stationarity, deadline coefficients, returning preparations and signed-ensemble cancellation check out uniformly.

- **quadratic storage** — PASS. The projection estimate, rank obstruction and probability conversion establish the claimed order and robustness. The subsequent open-question assertion requires removal.

### Prior work and novelty · Gemini 4 Neon · PASS

The manuscript accurately separates inherited background from its genuine advance and makes no unsupported priority claims. Simultaneous exact optimality by residual purification, the $d^2-1$ coherent dimension bound, and the optimal extended mean are properly attributed to A. Pélissier [@grandtensor], V158, Theorem 12.456, with **causal envelope** given as a self-contained background proof. Private pooling with public stopping time only is consistently distinguished from the stronger public-record condition of [@grandtensor], Proposition 12.457. Comparisons with antecedents match the cited preprint and report editions accurately: fixed-start classical strong uniform times in [@aldous] (1986 report, Proposition (3.2)), fixed-target versus variable-target replacement weights in [@doeblin] (v2, Section V.A, equation (V.10); Proposition III.3) and [@exclusion] (v3, Definition 7), untimed environment realization in [@raginsky] (v3, Theorems 3.1, 3.3, 4.2), fixed-strategy memory in [@lite07f2e6c24] (v2, Theorem 3) and [@memory] (v1, Proposition 3, Theorem 3, equation (24)), and ensemble Schmidt-rank obstructions in [@schmidt] (v4, Definition 1, Lemma 1). The genuine advance lies in **survivor tree**, which characterizes bounded memory over all compatible channel-connected detectors with Borel kernels, and **exchange graph**–**quadratic storage**, which establish a robust $\Omega(d^2)$ multi-deadline memory separation on four-step-mixing unital channels whose isolated optima are classical, showing order-sharpness of Theorem 12.456. Journal-edition differences, broader external priority, incomplete emissions, and the $N/2$-to-$N$ factor remain open without overclaiming.

- **reset model** — PASS: Cleanly formulates emission-only exact reset monitoring, free classical storage, private pooling versus [@grandtensor] Proposition 12.457, and fixed-target weights specializing [@doeblin] equation (V.10).

- **causal envelope** — PASS: Properly treated as background attributed to [@grandtensor] Theorem 12.456, accurately contrasted with [@aldous] Proposition (3.2) and [@raginsky] Theorems 3.1, 3.3, and 4.2, with a complete self-contained proof.

- **survivor tree** — PASS: Genuinely extends the fixed-strategy multi-cut criterion of [@memory] Proposition 3 and Theorem 3 (and [@lite07f2e6c24] Theorem 3) to strategy-free channel-connected operations with Borel measurable kernels and consistent infinite trees; proof and comparison are accurate.

- **exchange graph** — PASS: New quantitative symmetry-to-uniformity estimate cleanly tailored to the multi-deadline obstruction; all bounds and constants are verified.

- **finite exchange model** — PASS: Explicit seven-sector unital channel family parameterizing $8192m\le d\le 8704m$; completely specified and uniform across the stated regime.

- **finite exchange envelope** — PASS: Establishes $K^4=D$, exact deadline coefficients, classical isolated optima via $X$-sector cross-block cancellation, and an $m^2$-dimensional simultaneous detector; accurately explains how private pooling differs from [@grandtensor] Proposition 12.457.

- **quadratic storage** — PASS: Main new advance, going beyond the fixed-strategy counterexample of [@memory] equation (24) and single-cut witness of [@schmidt] Lemma 1 to prove a robust $\Omega(d^2)$ simultaneous-optimality memory lower bound with probability exceeding $1/32$ under private pooling.

### Prior work and novelty · Claude Opus 5.6 · PASS

The new content is the separation: classical optima at each isolated deadline, but quantum memory of order $d^2$ once the second and third optima are imposed together under private pooling. The paper credits simultaneous optimality, the bound $d^2-1$ and the optimal mean to [@grandtensor], Theorem 12.456, in the abstract, Introduction, Section 2 and the proof.

The comparisons match the identified editions. [@aldous], Proposition (3.2), concerns a fixed classical start. [@doeblin], equation (V.10), specializes to $\{\omega\}$. [@raginsky], Theorems 3.3 and 4.2, leave decision timing open. [@memory], Theorem 3 and equation (24), already give nested refinements and incompatible cuts for a fixed strategy, and the paper says so. Its advance over [@memory] is the optimization over detectors with prescribed connected operations, together with an explicit channel family.

I rechecked the equations carrying the new claims: stationarity, $F_2,F_3,F_4$, the condition $g\le1296\lambda_F^2x$, cancellation at $\kappa\sqrt{63}/16=\alpha\sqrt{hg}$, the cross block estimate and the rank test. The perturbed bound is about $0.331$, below $0.34$. I found no material error.

Two limits do not block acceptance. The monograph text was unavailable, so its attribution agrees with the supplied description but is not independently verified. The article describes the condition in Proposition 12.457 but not its conclusion. It attributes no memory theorem to that proposition, and the present lower bound applies a fortiori to detectors meeting the stronger condition. The article makes no priority claim, and this review does not establish priority.

- **reset model** — Pass. The definition fixes the prescribed stationary target, the public stopping time and the charged memory. It separates private pooling from the stronger public-record condition. No novelty is claimed.

- **causal envelope** — Pass as credited background. The recursion, dimension bound and optimal mean are attributed to [@grandtensor], Theorem 12.456, and the splitting step to [@raginsky]. The upper bound, support isometry, singular residual and geometric tail are correct. The Choi criterion is proved in place and not presented as new.

- **survivor tree** — Pass. The nested refinement criterion of [@memory], Theorem 3, is credited. The stated difference is accurate: only the operations after connection are fixed, so the detector may change on free inputs. The infinite statement is limited to a consistent tree.

- **exchange graph** — Pass. The marginals, $s_0=(I_2+X_2/m)\otimes u/2$ and the bound $2\delta+4\sqrt{\gamma}$ check, including the spectator. The lemma is proved directly and makes no priority claim.

- **finite exchange model** — Pass. Sector dimensions and masses sum correctly, $W$ and $W_X$ preserve trace, and the definition of $\theta_0$ is exactly the stationarity equation. The construction is explicit and specific to this paper.

- **finite exchange envelope** — Pass. Positivity of $\theta_0$, the coefficients $0,0,\lambda_F,\lambda_F+\alpha q,1$ and $K^4=D$ check on every sector. The signed ensemble gives a classical optimum at the isolated third deadline, which distinguishes this example from the fixed-strategy counterexample in [@memory].

- **quadratic storage** — Pass. The cross block, projection and $L^2$ estimates give $D'$ a mean square below $0.34^2$, while width at most $N/2$ forces $D'\ge1$. The probability exceeds $1/32$. The order $d^2$ follows for all sufficiently large $d$, with the upper bound credited to [@grandtensor]. The relation to [@schmidt] is stated accurately.

### Exposition · GPT-6.3 Astra · REVISE

The seven results support the advertised quadratic separation. The exposition identifies the physical obstacle early, distinguishes private pooling from public certification, and correctly attributes the simultaneous construction to [@grandtensor], Theorem 12.456. The comparison with [@memory], Theorem 3 and equation (24), accurately identifies the additional freedom in the detector strategy.

The concluding assertion that reduction below $N$ remains open is incorrect. Choose a maximally entangled orthonormal basis $z_j$ of $F\otimes O$, put $v_j=Gz_j$, and decompose $R$ uniformly into densities $R_j=(GG^*-v_jv_j^*)/(N-1)$. Each has rank $N-1$ and reference marginal $u$. Write $H_j=(\mathrm{id}\otimes E)R_j$ and $U=u\otimes u_B$. At collision three select failure $eH_j$ in $P$, appending the uniform tag. In the common eigenbasis of $H_j,U$, the ratios of their eigenvalues are $t=0$ or $N/(N-1)$. After removing the common uniform factors, the successful block determinant is $ht[g-e(t+1)/2]$, nonnegative since $2h(N-1)\ge e$. The diagonal entries are nonnegative as well. Averaging gives the prescribed failure. Thus the existing realization argument permits width $N-1$. This affects only the closing open-question assertion and leaves the quadratic lower bound intact.

- **reset model** — PASS. The public operation, faithful test and accounting of retained quantum systems are clear.

- **causal envelope** — PASS. The support isometry, singular residual bound, geometric tail and extended mean are justified and correctly attributed.

- **survivor tree** — PASS. The measurable density construction and support completion establish both directions. The infinite statement requires consistency explicitly.

- **exchange graph** — PASS. The exchange symmetry and marginal estimates give the stated constants.

- **finite exchange model** — PASS. Sector dimensions, tags, block maps and compensating preparation are consistently specified.

- **finite exchange envelope** — PASS. The uniform positivity bounds, returning preparations, signed ensemble and cancellation establish the claimed attainability. The stated width is sufficient without being asserted minimal.

- **quadratic storage** — PASS. The projection estimate, mean-square bound, rank obstruction and conversion to physical probability hold uniformly. The concluding open-question assertion outside the theorem requires removal.

### Exposition · Gemini 4 Neon · PASS

Through the exposition lens, the manuscript is clear, self-contained, and ready for consolidation. The introduction opens with the physical problem of certifying equilibration from emitted radiation in accessible terms, states the main separation early, identifies private history splitting as the central proof obstacle before introducing machinery, and clearly distinguishes proved results from open questions in the concluding outlook. The route from **causal envelope** through **survivor tree** to **finite exchange envelope** and **quadratic storage** is concise and well-motivated, with uniform parameter bounds, standard Borel measurability, finite-versus-infinite horizon distinctions, and unnormalized perturbation tolerances stated transparently. Attribution to A. Pélissier [@grandtensor] (Theorem 12.456 and Proposition 12.457) and comparisons with [@aldous], [@doeblin], [@exclusion], [@raginsky], [@lite07f2e6c24], [@memory], and [@schmidt] match the verified editions without unsupported priority claims. Prose, definitions, proofs, and both figures are mutually consistent: Figure 1 accurately depicts the isolated cancellation versus simultaneous exhaustion of stationary mass, and Figure 2 accurately illustrates the exact third-collision $Q,P$ block constraint and its perturbation caveat (a single centered spaced label is used for the two top zeros in the third array, which remains readable and non-consequential). No material expository, notational, or logical defects require revision.

- **reset model** — PASS. Clear, self-contained specification of the collision model, exact certification, private pooling, input-first Choi convention, faithful test for peak coherent dimension, and norm conventions; matches all subsequent sections.

- **causal envelope** — PASS. Statement, self-contained residual-purification proof, and surrounding prose are consistent; properly attributes simultaneous optimality, the $d^2-1$ bound, and the optimal mean to Pélissier [@grandtensor], Theorem 12.456, and accurately compares [@aldous], [@doeblin], [@exclusion], and [@raginsky].

- **survivor tree** — PASS. Clearly motivates private-history refinement, explains measurable Radon-Nikodym densities and Moore-Penrose isometry completion in prose, cleanly distinguishes finite-horizon characterization from consistent infinite trees, and accurately contrasts fixed-strategy results in [@lite07f2e6c24] and [@memory].

- **exchange graph** — PASS. Concisely stated and proved before embedding; prose clarifies that the exchange symmetry governs the joint Choi density rather than a physical operation on the reference and sets up the discrepancy $\delta$.

- **finite exchange model** — PASS. Sector dimensions, equilibrium weights, parameters, and collision rules are well organized, and surrounding prose clearly explains the roles of $B$, $X$, $Q$, $P$, $T_0$, and the $d/m$ interval.

- **finite exchange envelope** — PASS. Proof and prose align cleanly across all initial sectors, uniform positivity and returning-mass bounds, the $Q$-sector upper bound, and the isolated signed-ensemble cancellation illustrated in Figure 1.

- **quadratic storage** — PASS. Exposition smoothly bridges the $Q,P$ cross-block bound (Figure 2), the relation to [@schmidt], rank doubling under bit dephasing, unnormalized stability tolerances, uniform numerical bounds, and the physical interpretation.

### Exposition · Claude Opus 5.6 · PASS

I read the article with the proofs inserted and recomputed the decisive steps by hand. The reader's route is sound. The introduction states the certification problem, the inherited envelope and the new separation, then the obstacle that pooled rank does not bound memory under private refinement. Each section supplies what the next one uses.

The main chain is consistent with the proofs. Stationarity and $K^4=D$ follow by substitution. The bound $\kappa\le\lambda_F j$ holds because $1296\lambda_F^2/8704>0.130$ while $g<0.126$. The isolated detector cancels the cross blocks for each private vector. At zero error $4\sqrt{h/g}\le4\sqrt{7/1031}<0.33$. At tolerance $10^{-12}$ the bound is about $0.331$, below $0.34$. The surviving probability is then above $0.055$, which exceeds $1/32$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$.

The prose matches the theorems in scope. It limits robustness to unnormalized survivors, restricts infinite horizons to a consistent tree, and leaves the gap between $N/2$ and $N$ unresolved. Both captions agree with the formulas, and the second correctly confines vanishing failure cross blocks to the exact case.

The envelope, dimension bound and optimal mean are credited to [@grandtensor], and the public-record condition is kept separate from private pooling. The monograph text was not supplied, so I checked only that its locators are used consistently. The proof given here does not depend on it. Comparisons with the other antecedents agree with the supplied readings. The article makes no priority claim. Some symbols are reused, but context resolves them. I found no material defect.

- **reset model** — Pass. Certification, pooling, charged registers and the faithful test are defined before use. The surrounding text explains reference protection and distinguishes the stronger public-record condition.

- **causal envelope** — Pass. The upper bound, residual recursion, support isometry, singular residual, mean formula and geometric tail are complete. Credit to [@grandtensor] is explicit and the argument is self-contained.

- **survivor tree** — Pass. Both directions are proved. The preceding and following paragraphs supply measurable densities, zero mass conventions and instrument completion. The formula $(A_v^{+}H_v)^{\mathsf T}$ gives the stated support projection. The infinite case is limited to a consistent tree.

- **exchange graph** — Pass. The marginals, $s_0$, the invariant subspace and the constants in $2\delta+4\sqrt{\gamma}$ check. The text correctly says that the exchange concerns the Choi density and is not a physical operation on the reference.

- **finite exchange model** — Pass. Sector dimensions, masses and trace multipliers agree. The preparation $\theta_0$ is well defined, with positivity proved in the next theorem. The text explains the role of each sector and of both dimension restrictions.

- **finite exchange envelope** — Pass. Stationarity, the formulas for $F_2,F_3,F_4$, the sector $Q$ upper bounds and all sector policies check. The signed ensemble has the correct average, cancels each cross block and crosses the second cut with classical labels only.

- **quadratic storage** — Pass. The cross block bound, the stacked projection estimate, the $L^2$ average, the rank test and the numerical margins are valid uniformly in the stated interval. The robustness statement and the order $d^2$ conclusion match the proof.

## Consolidated manuscript 2

| Review | Astra | Gemini | Claude |
|---|---|---|---|
| Mathematical rigor | PASS | REVISE | PASS |
| Physical interpretation | PASS | PASS | PASS |
| Prior work and novelty | PASS | PASS | PASS |
| Exposition | PASS | PASS | REVISE |

### Mathematical rigor · GPT-6.3 Astra · PASS

The separation follows from the stated collision model. The compensating preparation is positive uniformly over the dimension interval, the returning preparation supplies both prescribed survivors, and the signed ensemble cancels the terminal cross block before pooling. The isolated and simultaneous policies therefore establish the required distinct attainability statements.

The lower bound correctly retains the actual continuation after private refinement. Projection costs at most $\sqrt{o}$ in amplitude. The numerical estimate is uniform, and testing the kernel and its complement gives the necessary factor of two in trace norm. The probability conclusion also covers detectors without a uniform memory bound. Restricting the integrated estimates to histories of width at most $N/2$ gives projected mass at most $16B_0^2$, using the same global error bounds. Larger histories need no rank restriction.

The attribution of simultaneous attainment, coherent storage sufficiency and optimal mean agrees with the supplied identification of [@grandtensor], Theorem 12.456. The monograph text was unavailable for independent verification. The comparison with [@memory], arXiv 1112.3853v1, pp. 5–6, Proposition 3, Theorem 3 and equation (24), correctly distinguishes fixed-strategy incompatibility from the quantitative obstruction over all compatible detectors. No unsupported priority assertion is needed.

- **reset model** — PASS. The public operation, private pooling, reference protection and charged memory are consistently defined.

- **causal envelope** — PASS. The residual recursion, support isometry, singular-rank bound and geometric tail argument establish all conclusions.

- **survivor tree** — PASS. Measurable densities, rank factorizations and support completion establish both directions. The infinite statement requires a consistent tree.

- **exchange graph** — PASS. The Choi normalization, exchange symmetry and trace-norm estimate are correct, including the spectator.

- **finite exchange model** — PASS. Sector dimensions, channel parameters and compensating preparation are consistent.

- **finite exchange envelope** — PASS. Stationarity, four-step replacement, deadline bounds and both detector constructions check out.

- **quadratic storage** — PASS. The continuation estimates, uniform constants, rank obstruction and conversion to physical probability establish the claimed robust quadratic lower bound.

### Mathematical rigor · Gemini 4 Neon · REVISE

The core mathematics, algebraic and numerical bounds, measurability arguments, and source attributions are sound, but two material proof gaps require targeted revision. First, **quadratic storage** quantifies over every exact detector (and any detector satisfying the tolerances on $G_2, G_3$) and proves that coherent dimension exceeds $N/2$ at cut two with probability above $1/32$. Its proof invokes **survivor tree** to refine the surviving instrument into pure contributions, yet **survivor tree** and its preceding measurability proof assume a uniform finite bound $r$ on live register dimension across all cuts. Detectors using unbounded or infinite memory at cut one, or on a cut-two event of probability at most $1/32$, are therefore not covered. Repair this locally by decomposing the live joint state on $F\otimes S\otimes M_2$ directly at cut two—measurably on the finite-dimensional stratum of dimension at most $N/2$, and via countable spectral decomposition or purification with an untouched spectator on its complement—and propagating the actual step-three instrument. Second, in **finite exchange envelope**, combining the isolated deadline-three policy on $A$ ($q_2=0$, $q_3=\lambda_F+\alpha q$) with the simultaneous policies on other sectors ($q_2=\lambda_F$, $q_3=\alpha q$) violates input-independent exactness at step two ($q_2 D$). State explicitly that on sectors other than $A$, step-two successes are withheld classically and announced at step three (and clarify post-deadline stopping for isolated deadline two).

- **reset model** — PASS (minor clarification recommended with **quadratic storage**): Well-posed framework, norms, Choi convention, and peak-dimension definition; specifying separable or per-branch finite-dimensional detector registers would align cleanly with the cut-two decomposition repair.

- **causal envelope** — PASS: Complete and rigorous. Upper bound, eigenvalue formula, monotonicity, support isometry (including complex conjugation of $v_j, w_j$ and nonminimal dilations), $d^2-1$ rank bound, extended mean, geometric tail convergence, and faithful-test equivalence all verify.

- **survivor tree** — PASS: Complete and rigorous for fixed finite bound $r$. The martingale Radon-Nikodym construction, active emission span bound $\le d^2$, measurable eigenspace factorization, and Moore-Penrose transpose completion $(A_v^+ H_v)^{\mathsf T}$ with $(I-P_v)$ routing all verify, and the comparison with [@memory] is accurate.

- **exchange graph** — PASS: Complete and rigorous. Channel validity of $V$, $EV=TV=D_{u_B}$, $s_0=(I_2+X_2/m)\otimes u/2\preceq 3u_B/2$, positive block trace-norm bound, eigenspace flip estimate $\|\xi-U\xi U\|_1\le 4\sqrt{\gamma(1-\gamma)}$, and triangle inequality giving $2\delta+4\sqrt{\gamma}$ all verify.

- **finite exchange model** — PASS: Well-defined. Sector dimensions sum to $d$ with $t_0>0$, parameters are mutually consistent, and $W, W_X, \theta_0$ are unambiguously specified.

- **finite exchange envelope** — REVISE: Unitality, CP/TP of $L, W, W_X$, stationarity, $t_0\theta_0\succeq 0.15\omega$, $K^4=D$, optimal coefficients, simultaneous $N$-dimensional policy (including $T_0$ returning masses and $0.15>1.001e$), and the $A$-sector signed ensemble ($\kappa\le\lambda_F j$ and $Q,P$ cross-block cancellation) all verify. However, combining the isolated deadline-three policy on $A$ ($q_2=0$) with the simultaneous policies on other sectors ($q_2=\lambda_F$) breaks exactness at step two unless earlier successes on $A^\perp$ are explicitly withheld until step three.

- **quadratic storage** — REVISE: All quantitative steps verify (error bounds on $b, o, \mu, f_Q, s_P$, cross-block inequality $\delta\le 2(\sqrt{s'/g}+\sqrt{f'/h})$, direct-integral contraction inequality, $4B_0/\sqrt{b}<0.34$ uniformly over $8192m\le d\le 8704m$ at $\epsilon=10^{-12}$, dephasing rank doubling, $D'\ge 1$, $b(1-0.34^2)>1/32$, and $m=\lfloor d/8192\rfloor$ for $d\ge 131072$). However, invoking **survivor tree** assumes a uniform finite dimension bound $r$ across cuts and thus fails to cover detectors with unbounded or infinite memory at cut one or on a cut-two event of probability at most $1/32$; prove the pure decomposition directly at cut two instead.

### Mathematical rigor · Claude Opus 5.6 · PASS

I found no material defect in the seven results or the article's use of them.

Envelope: the residual recursion, support isometry, singularity bound, mean formula and geometric tail are correct.

Tree: the block $(A_v^{+}H_v)^{\mathsf T}$ and its completion give a normalized instrument. The infinite statement needs no exchange of limits.

Exchange estimate: the constants in $2\delta+4\sqrt{\gamma}$ are correct without a factor $1/2$.

Model: trace preservation, stationarity and $t_0\theta_0\succeq0.15\omega$ hold on the whole interval. The formulas for $F_2,F_3,F_4$ follow by substitution, and $0.15>1.001e$ suffices.

Isolated third deadline: $\kappa\le\lambda_Fj$ holds, since $1296\lambda_F^2/8704>0.1308$ exceeds $g<0.1259$. The cross blocks cancel for either sign, and the pooled failure is $\alpha e\,u\otimes u_P$.

Lower bound: the survivor estimates, cross-block inequality and $L^2$ step are valid. I obtain $4B_0/\sqrt b\approx0.331<0.34$ and projected wide mass above $0.055>1/32$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$.

Quantifier check: the measurability discussion treats bounded registers, while the theorem covers every detector. This does not limit the result. Diagonalizing the conditional trace-class density at cut two supplies the pure refinement, and each estimate is componentwise. This routine step is implicit.

Attribution: comparisons agree with the supplied readings and name the editions. The monograph's text was not supplied, so I checked only that its citations match the registered description. No proof relies on it. The article makes no unsupported priority claim, and both figures agree with the proofs.

- **reset model** — Sound. The certificate, charged cuts, free resources and faithful test are specified. The condition applies to the pooled public operation, so private refinements need not reset.

- **causal envelope** — Correct. Domination gives the upper bound and the residual recursion attains it at every deadline. Maximality gives rank at most $d^2-1$. The convergence equivalence and finite mean follow from the eigenvalue bound and geometric tail. Attribution is explicit and the proof is self-contained.

- **survivor tree** — Correct in both directions. Kraus refinement gives the rank bound, and the support isometry with measurable factors gives the converse. Zero mass and unused supports are handled. The infinite case is limited to a consistent tree.

- **exchange graph** — Correct. The marginals give the channel $V$, and $s_0\preceq(1+1/m)u_B$ implies the stated bound. The symmetry estimate, marginal comparison and triangle inequality give $2\delta+4\sqrt{\gamma}$, including with a spectator.

- **finite exchange model** — Consistent. Sector dimensions sum to $d$, $W$ and $W_X$ have trace multiplier one, and the $\theta_0$ equation is exactly the stationarity condition. Positivity is proved in the envelope theorem.

- **finite exchange envelope** — Correct. The $Q$ test gives the upper coefficients and the sector policies attain them. Returning mass suffices on $T_0$, $K^4=D$ holds on every sector, the simultaneous width is $N$, and the signed ensemble gives a classical isolated third optimum.

- **quadratic storage** — Correct. Survivor errors, projection loss, cross-block bounds and the $L^2$ estimate combine as stated. Rank at most $N$ after dephasing gives $D'\ge1$. The probability bound, perturbation tolerance and quadratic order follow uniformly over the stated dimensions.

### Physical interpretation · GPT-6.3 Astra · PASS

The physical separation is established under the stated assumptions of complete emission access, fresh dilations, absence of feedback and private pooling. The construction distinguishes unconditional equilibration from early heralded certification and correctly charges only quantum registers crossing observation cuts. The isolated detector exploits a coherent superposition selected through the emission while retaining only its classical label. The simultaneous detector loses this freedom when the second announcement exhausts the stationary contribution. The lower bound applies to private refinements and controls actual storage probabilities, including under the specified perturbations of unnormalized survivors. The dimension estimates are uniform throughout the stated parameter interval. Both figures accurately represent the corresponding exact constructions and distinguish the perturbed case. The attribution to [@grandtensor], Theorem 12.456 and Proposition 12.457, agrees with the supplied attribution, although the monograph text was unavailable for independent verification. The comparisons with [@memory], Proposition 3 and Theorem 3, correctly distinguish fixed strategies from optimization over compatible detectors. The manuscript makes no unsupported general priority claim. No material physical or mathematical defect was identified.

- **reset model** — PASS. The operational certificate protects arbitrary references and permits private pooling. The memory convention is physically explicit.

- **causal envelope** — PASS. Stationarity propagates earlier successes, and purification realizes successive optimal splits. The singular residual bound and geometric tail justify the stated memory and mean conclusions.

- **survivor tree** — PASS. Measurable refinements, support completion and unchanged continuations justify both directions. The infinite statement requires an already consistent tree.

- **exchange graph** — PASS. The exchange symmetry, Choi normalization and trace-norm estimates hold with the stated constants and arbitrary spectator.

- **finite exchange model** — PASS. Sector dimensions, tag spaces, preparation rules and compensation terms are consistent.

- **finite exchange envelope** — PASS. Positivity, stationarity, four-step replacement, returning preparation masses and signed-ensemble cancellation support the claimed simultaneous and isolated policies.

- **quadratic storage** — PASS. The projection estimates control actual continuation probabilities. The rank obstruction, uniform numerical margin and conversion to physical probability establish the quadratic separation within the stated robustness regime.

### Physical interpretation · Gemini 4 Neon · PASS

Through the physics lens, the manuscript presents a physically coherent, mathematically rigorous, and sharply interpreted study of exact equilibration certification from sequential emissions of a finite-dimensional open quantum system. The collision-model assumptions—fresh copies of a fixed isometric dilation, complete emission access, no feedback, input-independent stopping law, and exact decoupling from arbitrary external references—are clearly formulated and consistently honored. The distinction between public-record certification and private pooling with unlimited classical storage is well articulated, and the physical mechanism of the quadratic memory separation is transparent: waiting four collisions resets deterministically with no storage, each isolated deadline admits a classical optimum via a signed ensemble in an auxiliary sector that cancels coherence between terminal sectors, whereas optimal announcement at collision two exhausts the stationary mass needed for cancellation and traps the survivor in an exchange-symmetric Choi support. All quantitative bounds, uniformity over the dimension window, non-feedback stationarity arguments, perturbation tolerances on unnormalized survivors, and both schematic figures match the proofs. Scope limitations (complete emission access, exact certification, and unnormalized survivor perturbations rather than conditional-state errors alone) are stated honestly without overclaiming. Inherited background results and classical and quantum antecedents are accurately attributed and distinguished.

- **reset model** — PASS: Operational collision model, exact reference-preserving reset certificate, free classical resources, and faithful-state peak coherent dimension convention are physically well-posed and unambiguous.

- **causal envelope** — PASS: Upper bound, simultaneous causal attainment by residual purification, d^2-1 coherent dimension bound, optimal mean stopping time, convergence equivalence, and faithful-test null-set independence are rigorously proved and properly attributed.

- **survivor tree** — PASS: Both directions of the measurable survivor-tree characterization, including measurable Radon-Nikodym densities, rank-bounded factors, support isometry completion, and distinction from fixed-strategy memory cost, are complete and consistent.

- **exchange graph** — PASS: Channel construction, bit-dephasing and replacement identities, output bound s_0 <= 3 u_B / 2, and the trace-norm stability bound with an arbitrary inaccessible spectator are exact.

- **finite exchange model** — PASS: Seven-sector collision channel, uniform dimension window, sector identifications, and compensating preparation equation are explicitly and consistently specified.

- **finite exchange envelope** — PASS: Complete positivity, unitality, uniform positivity of the compensating state, K^4 = D, deadline optima, simultaneous N = m^2 detector, and isolated classical detector at deadline three are verified without gaps.

- **quadratic storage** — PASS: Direct-integral projection bounds, cross-block estimates, uniform numerical constants at error 10^{-12}, dephasing rank obstruction, probability lower bound > 1/32 on u_A, and order-d^2 scaling are sound and accurately interpreted.

### Physical interpretation · Claude Opus 5.6 · PASS

I recomputed the constructions and estimates by hand and found no material defect.

**Interpretation.** Certification is imposed on the public operation, so it covers all inputs and reference extensions. Private pooling is kept distinct from the public-record condition. The exchange symmetry is correctly assigned to the test state, not to a physical action on the reference.

**Channel.** Sector masses sum to one, the stationary deviations cancel, and $t_0\theta_0\succeq0.15\omega$. On $A$ the third residual is $\alpha e=1/128$. The formulas for $F_2,F_3,F_4$ follow by substitution. Partner mass suffices because $g\le0.12586<0.13087\le1296\lambda_F^2x$.

**Lower bound.** Second optimality fixes the pooled survivor $\alpha R$, which excludes $X$ partners from almost every history. The cross block, projection and $L^2$ estimates are consistent. At the stated tolerance $4B_0/\sqrt b\approx0.331<0.34$. The rank test gives $D'\ge1$, and the resulting probability is about $0.055>1/32$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$.

**Scope.** Robustness is asserted only for the unnormalized survivors. Incomplete emission access and general approximate reset are excluded. No infinite-horizon limit is exchanged with a minimum.

**Attribution.** Simultaneous optimality, the $d^2-1$ bound and the optimal mean are credited to [@grandtensor], and the text makes no priority claim. The monograph itself was not supplied, so I checked this attribution only against the stated instructions. Comparisons with the other cited antecedents agree with the supplied readings of the identified editions. Journal wording remains unverified. The Choi source was unavailable, but the facts needed from it are proved directly.

- **reset model** — Sound. Input independence, reference decoupling, free resources and charged registers are specified. Testing the peak on $\omega$ is justified by faithfulness. The prescribed success operations $(p_i-p_{i-1})D$ follow from cumulative optimality because $KD=D$.

- **causal envelope** — Correct. The recursion, support isometry with conjugated coordinates, nonminimal extension and termination are valid. Singularity of each nonzero residual gives $d^2-1$. The geometric tail proves a finite mean under convergence. The inherited results are credited to [@grandtensor], Theorem 12.456.

- **survivor tree** — Correct in both directions. Pure refinements bound the Choi rank by the register dimension, and the node equality supplies the converse isometry. The text covers measurable densities, zero mass and completion off the support. The infinite statement is properly restricted to a consistent tree. The comparison with the fixed-strategy criterion of [@memory] is accurate.

- **exchange graph** — Correct. $GG^*$ is the positive eigenprojection of the bit flip combined with the exchange. The eigenspace cross block gives $4\sqrt{\gamma(1-\gamma)}$, and marginalization with the triangle inequality gives $2\delta+4\sqrt{\gamma}$. The bound $s_0\preceq3u_B/2$ holds with ample margin.

- **finite exchange model** — Well defined. The sector dimensions match the tagged identifications. $L$, $W$ and $W_X$ have the required positivity and trace multipliers. The equation for $\theta_0$ is exactly the stationarity condition. Its positivity is proved in the following theorem.

- **finite exchange envelope** — Correct. The $Q$ mass on $u_A$ bounds the coefficients from above, and the sector policies attain them. The returning $T_0$ mass supplies $F_2$ and $F_3$. The signed ensemble cancels the $Q,P$ block for each label, has the required average and passes only classical labels across the second cut. $K^4=D$ holds on every sector.

- **quadratic storage** — Correct. The survivor errors give the stated bounds on $b,o,\mu,f_Q,s_P$. Stacking controls the projection without uniform bounds on individual histories. The numerical bound is uniform over the dimension interval. Dephasing at most doubles rank, so small registers carry less than $0.34^2$ of the projected mass. The order $d^2$ follows with the upper bound in **causal envelope**.

### Prior work and novelty · GPT-6.3 Astra · PASS

The manuscript identifies the substantive advance as a quadratic memory separation between isolated and simultaneous optimal reset deadlines. It correctly attributes simultaneous attainment, the coherent upper bound and the optimal mean to [@grandtensor], Theorem 12.456, and distinguishes the stronger disclosure condition of Proposition 12.457. The closest reviewed antecedent, [@memory], arXiv 1112.3853v1, p. 6, Theorem 3 and equation (24), establishes incompatible memory minima for a fixed strategy. The present construction permits different detector strategies and proves a quantitative obstruction across all compatible private refinements. The distinction is consequential and supported by the proof. The fixed-target and environmental realization comparisons accurately delimit the contributions of [@doeblin], [@exclusion] and [@raginsky]. The classical precedent is appropriately credited. The exchange construction, signed cancellation and probability estimate establish the stated separation independently of any priority assertion. The supplied attribution identifies the monograph results, although their original text was unavailable for independent verification. No broader priority conclusion is needed or asserted.

- **reset model** — PASS. The public certificate, private pooling and charged memory are specified consistently.

- **causal envelope** — PASS. Correctly attributed background with a self-contained causal realization and uniform dimension bound.

- **survivor tree** — PASS. The support construction justifies optimization over compatible detectors beyond the fixed-strategy criterion of [@memory].

- **exchange graph** — PASS. The exchange symmetry and trace-norm estimate follow directly from the stated construction.

- **finite exchange model** — PASS. Sector dimensions and compensating preparation are consistent with the subsequent channel verification.

- **finite exchange envelope** — PASS. The stationary compensation, deadline coefficients and signed classical ensemble establish the claimed isolated and simultaneous constructions.

- **quadratic storage** — PASS. The continuation estimates constrain every private refinement. The rank obstruction and uniform probability bound establish the quadratic separation without relying on pooled rank or an unproved novelty claim.

### Prior work and novelty · Gemini 4 Neon · PASS

Through the novelty lens, the manuscript accurately separates inherited background from its new advance and cites antecedents with precise edition-specific locators without overclaiming priority. Simultaneous optimality by residual purification, the $d^2-1$ coherent dimension bound, and the minimum extended mean stopping time are properly credited to A. Pélissier [@grandtensor], V158, Theorem 12.456, while private pooling is consistently distinguished from the stronger public-record condition of Proposition 12.457. Comparisons with [@aldous] (1986 technical report, Proposition (3.2)), fixed-target versus state-optimized decompositions in [@doeblin] (version 2, Section V.A, equation (V.10); Proposition III.3) and [@exclusion] (version 3, Definition 7), single-deadline and untimed realizations in [@raginsky] (arXiv math-ph/0303056v3, Theorems 3.1, 3.3 and 4.2), fixed-network and fixed-strategy memory criteria and the two-cut counterexample in [@lite07f2e6c24] (version 2, Theorem 3) and [@memory] (arXiv 1112.3853v1, Proposition 3, Theorem 3 and equation (24)), and ensemble Schmidt rank in [@schmidt] (arXiv quant-ph/9911117v4, Definition 1 and Lemma 1) match each antecedent's actual hypotheses and limits. The genuinely new contribution—the measurable connected-detector tree characterization in **survivor tree** and the four-collision unital family establishing a classical-isolated versus order-$d^2$ simultaneous coherent memory separation under private pooling with explicit stability in **finite exchange envelope** and **quadratic storage**—is rigorously proved and accurately scoped.

- **reset model** — PASS. Clearly defines exact emission-based reset under private pooling, distinguishing it from the public-record condition of [@grandtensor], Proposition 12.457, and from variable-target Doeblin coefficients in [@doeblin] and [@exclusion].

- **causal envelope** — PASS. Properly credited as background to [@grandtensor], Theorem 12.456, with accurate antecedent comparisons to [@aldous], [@doeblin], [@exclusion], and [@raginsky], and a complete self-contained proof.

- **survivor tree** — PASS. Genuinely extends the fixed-strategy memory criterion of [@memory] (Proposition 3 and Theorem 3) and [@lite07f2e6c24] (Theorem 3) to varying channel-connected detectors with measurable private labels; both finite-horizon directions and the consistent infinite-tree statement are rigorously proved.

- **exchange graph** — PASS. New quantitative exchange-symmetry trace-norm lemma with arbitrary spectator; proof and constants ($2\delta+4\sqrt{\gamma}$, $s_0\preceq 3u_B/2$) are complete and verified.

- **finite exchange model** — PASS. Well-posed seven-sector unital channel family over $m\ge 16$ and $8192m\le d\le 8704m$, tailored to separate isolated classical cancellation from simultaneous coherent storage.

- **finite exchange envelope** — PASS. Rigorously establishes $K^4=D$, exact deadline optima, classical isolated detectors via signed $X$-sector cancellation, and an $m^2$-dimensional simultaneous detector; cleanly notes how publishing the private label relates to [@grandtensor], Proposition 12.457.

- **quadratic storage** — PASS. Genuinely new $\Theta(d^2)$ simultaneous coherent memory lower bound over all privately pooled causal detectors, advancing beyond the fixed-strategy dimension-one incompatibility of [@memory], equation (24), and the single-state witness of [@schmidt], Lemma 1; all uniform numerical estimates and $10^{-12}$ stability bounds are verified.

### Prior work and novelty · Claude Opus 5.6 · PASS

No material defect found through the novelty lens. Source comparisons rest on the supplied readings.

Inherited results are credited. Simultaneous optimality, the $d^2-1$ bound and the optimal mean are assigned to [@grandtensor], Theorem 12.456. The fixed-start classical antecedent is [@aldous], Proposition (3.2). Fixed-target domination is identified as the singleton case of [@doeblin], (V.10), and separated from optimization over replacement states in [@exclusion], Definition 7. Single-deadline realization is credited to [@raginsky]. Incompatibility of separately minimized memory costs for a fixed strategy is credited to [@memory], equation (24).

The remaining contribution is precise. Two consecutive optimal deadlines force order $d^2$ coherent memory under private pooling, while each isolated deadline has a classical optimum. None of the supplied readings states this. The lower bound covers every compatible detector, so it is not a restatement of the fixed-strategy criterion or of the Schmidt number bound.

I rechecked the decisive estimates by hand. Stationarity, $K^4=D$, the $0.15\omega$ positivity margin, the partner condition $g\le1296\lambda_F^2x$, the cancellation at collision three, the bound $4B_0/\sqrt b<0.34$ and the probability $1/32$ all hold over the stated dimension interval.

One limit remains. No reading of [@grandtensor] was supplied, so its theorem numbers and the conclusion of Proposition 12.457 are unverified here. The article uses that proposition only to name a stronger certification condition and asserts no priority over its conclusion. The statement that the quadratic cost persists under private pooling follows from **quadratic storage** itself. No correction is required.

- **reset model** — Pass. The public certification condition, private pooling and charged registers are explicit. The definition separates this model from the stronger public-record condition and from optimization over replacement states.

- **causal envelope** — Pass. Correctly presented as background due to [@grandtensor], Theorem 12.456, with the domination step credited to [@raginsky]. The recursion, support isometry, singular residual, eigenvalue formula and geometric tail are correct. The monograph text itself was not available for comparison.

- **survivor tree** — Pass. The relation to [@memory], Proposition 3 and Theorem 3, is stated accurately, including that the detector may change on free inputs while the connected public operations stay fixed. Both directions are proved, and the infinite statement is limited to a consistent tree.

- **exchange graph** — Pass. The marginals, the bound $s_0\preceq3u_B/2$, the block estimate $4\sqrt{\gamma(1-\gamma)}$ and the final constant are correct with an arbitrary spectator. No priority is claimed for the lemma.

- **finite exchange model** — Pass. Sector dimensions sum to $d$, trace multipliers sum to one and the compensating preparation cancels every stationary deviation. Positivity is correctly deferred to the next theorem.

- **finite exchange envelope** — Pass. The coefficients, $K^4=D$, the returning mass estimates and the simultaneous detector of dimension $m^2$ are verified. The isolated third-deadline construction is classical, since each signed ensemble member is pure and the terminal cross blocks cancel. This supplies the classical half of the separation.

- **quadratic storage** — Pass. The projection, contraction and mean-square estimates apply to every private refinement. The error constants, rank test and probability bound are correct. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$. The result is distinguished from [@schmidt] and [@memory], and its order claim is limited to the worst case.

### Exposition · GPT-6.3 Astra · PASS

The article establishes a clear route from exact certification to the quadratic memory obstruction. The introduction identifies the physical question, inherited simultaneous construction and new separation before introducing the exchange machinery. The comparison with [@memory], arXiv 1112.3853v1, Theorem 3 and equation (24), correctly distinguishes incompatibility for a fixed strategy from the lower bound over all compatible detectors. The fixed-target and environmental realization comparisons accurately describe the supplied editions. Attribution to [@grandtensor], Theorem 12.456 and Proposition 12.457, matches the supplied attribution, although independent verification of the monograph text remains unavailable. No unsupported priority assertion is needed. The proofs distinguish pooled operations from private refinements, justify measurable realization and support completion, and avoid exchanging finite-horizon optimization with an infinite limit. The numerical estimates hold uniformly over the stated dimension interval. Both figures faithfully represent the relevant operations and distinguish exact cancellation from the perturbed lower bound. The concluding physical interpretation preserves the distinction between unconditional equilibration and timely certification.

- **reset model** — PASS. The public certificate, private pooling, reference protection and charged memory are specified consistently.

- **causal envelope** — PASS. The residual recursion, support isometry, singular-rank bound and geometric tail argument establish the stated conclusions.

- **survivor tree** — PASS. Both directions are justified, including measurable densities, zero-mass histories and completion outside occupied supports.

- **exchange graph** — PASS. The Choi normalization, exchange symmetry and trace-norm estimates are correct.

- **finite exchange model** — PASS. Sector dimensions, channel domains, tag identifications and compensating preparation are consistent.

- **finite exchange envelope** — PASS. Stationarity, four-step replacement, deadline coefficients and the distinct classical cancellation construction are established.

- **quadratic storage** — PASS. The projection estimates, uniform numerical margin, rank obstruction and conversion to actual history probability support the quadratic lower bound and its stated robustness.

### Exposition · Gemini 4 Neon · PASS

The manuscript provides a clear, well-structured, and self-contained exposition suitable for Communications in Mathematical Physics. The Introduction opens with the physical certification problem in accessible language, states the main separation early, identifies private pooling as the central proof obstacle, and traces a concise route through the conflict between the second and third collisions before entering the technical sections. Attribution is accurate and properly scoped: simultaneous optimality, the $d^2-1$ coherent dimension bound, and the optimal mean are credited to Pélissier [@grandtensor], Theorem 12.456, while private pooling is consistently distinguished from the stronger public-record condition of Proposition 12.457; all other antecedents ([@aldous], [@doeblin], [@exclusion], [@raginsky], [@lite07f2e6c24], [@memory], [@schmidt]) are cited with precise edition-anchored locators and without overclaiming priority. Notation is well managed across sections, including explicit disambiguation of the channel parameter $q$ from stopping probabilities $q_i$ and uniform trace-norm conventions without a factor of $1/2$. The prose explanations of measurable density extraction, measurable support-isometry completion, sector policies, the two independent signs in the isolated construction, and the dephasing-rank obstruction match the verbatim claim proofs throughout. Both figures align with the text and equations, and the closing discussion cleanly reconnects the theorem to physics and delineates the scope of the exact and perturbative hypotheses.

- **reset model** — Clear, complete definition of the monitoring framework, exact certification, Choi convention, optimal coefficients, and peak coherent dimension; immediate post-definition prose cleanly clarifies cuts, reference preservation, and trace-norm normalization.

- **causal envelope** — Self-contained proof of Pélissier's simultaneous construction, $d^2-1$ width bound, mean stopping time, convergence equivalence, and faithful-test independence; prose motivates each step and accurately frames the relation to classical and quantum antecedents.

- **survivor tree** — Well-motivated characterization of bounded coherent storage under detector freedom; surrounding prose rigorously supplies the martingale measurable-density argument and measurable completion of the support isometry while keeping the infinite-horizon claim appropriately restricted.

- **exchange graph** — Clean statement and proof of the auxiliary channel properties and exchange-symmetry trace-norm bound; prose clearly explains that the symmetry lives on the joint test density while the physical channel acts only on the system.

- **finite exchange model** — Explicit, unambiguous construction of the seven-sector unital collision channel; prose clarifies sector roles, parameter meanings, the uniform dimension window, and the distinction between $q$ and $q_i$.

- **finite exchange envelope** — Complete verification of unitality, $K^4=D$, optimal deadline coefficients, simultaneous $m^2$-dimensional realization, and isolated classical realizations; post-theorem prose and Figure 1 clearly explain the two signs and cancellation mechanism.

- **quadratic storage** — Tight, consistent exposition of the cross-block constraint, stacking contraction bound, uniform numerical estimate, and dephasing-rank obstruction; Figure 2 and closing remarks accurately distinguish exact and perturbed hypotheses and connect back to physics.

### Exposition · Claude Opus 5.6 · REVISE

I found one gap, and it is narrow. The conclusion it affects appears correct.

The probability clause of **quadratic storage**, repeated in the abstract, covers every exact detector optimal at deadlines two and three. Its proof takes the pure refinement from **survivor tree**. The measurable Kraus refinement in Section 3 is justified only "with a bounded live register", and **reset model** imposes no such bound. A detector that stores an infinite-dimensional register on rare histories is therefore not covered. The peak-dimension conclusion is unaffected, since a peak of at most $N/2$ is itself a bound. A short argument at cut two closes the gap.

I rechecked the remaining mathematics by hand and found no error. This covered stationarity and positivity of $\theta_0$, the coefficients, the $T_0$ policy, the signed cancellation, $\kappa\le\lambda_Fj$, the exchange estimate, the $L^2$ bound (about $0.331$ at $\epsilon=10^{-12}$), the rank test and the choice of $m$.

The reader's route is sound. The introduction states the result, the obstacle and the role of the second deadline before the machinery. The prose and both figures agree with the proofs. Private pooling is kept distinct from public-record certification, and the robustness claim is limited to unnormalized survivors.

Attribution of simultaneous optimality, the $d^2-1$ bound and the optimal mean to [@grandtensor], Theorem 12.456, matches the supplied description. The monograph text was not supplied, so its wording and the conclusion of Proposition 12.457 remain unchecked. Other antecedent comparisons agree with the supplied readings.

The repeated account of the example in [@memory] is a matter of preference and needs no change.

- **reset model** — Clear and adequate for the exactness criterion, private pooling and the memory charge. It places no finiteness or separability condition on live registers, which matters only for the task on quadratic_storage.

- **causal envelope** — Correct. The upper bound, residual recursion, support isometry with conjugated coordinates, singularity of nonzero residuals, mean formula, geometric tail and faithful test all check. Credit to the monograph and to Raginsky is placed at the relevant steps.

- **survivor tree** — Correct for the stated bound $r$. Both directions, zero mass, measurable factors and completion off the support are handled together with the surrounding text. The comparison with the fixed strategy criterion is accurate. Its bounded-register scope is narrower than the later use in quadratic_storage.

- **exchange graph** — Correct. The positive eigenspace of the bit flip with exchange is the range of $G$, the block estimate gives $4\sqrt{\gamma(1-\gamma)}$, and the marginal and triangle steps give the stated constants.

- **finite exchange model** — Consistent. Sector dimensions sum to $d$, the maps on $B$ and $X$ have unit trace multiplier, and the preparation equation is exactly the stationarity condition. The surrounding prose explains the role of each sector and of both bounds on $d/m$.

- **finite exchange envelope** — Correct. The upper bounds from sector $Q$, positivity of $\theta_0$, formulas for $F_2$ and $F_3$, returning masses, fourth collision identity and classical third-deadline ensemble all check. The simultaneous detector uses dimension $N$ only at cut two on sector $A$.

- **quadratic storage** — The estimates, numerical constants, rank obstruction and order $d^2$ conclusion are correct. The probability clause for every exact detector needs a refinement argument that does not assume bounded live registers. The peak-dimension conclusion does not depend on this repair.

## Final manuscript

| Review | Astra | Gemini | Claude |
|---|---|---|---|
| Mathematical rigor | PASS | PASS | PASS |
| Physical interpretation | PASS | PASS | PASS |
| Prior work and novelty | PASS | PASS | PASS |
| Exposition | PASS | PASS | PASS |

### Mathematical rigor · GPT-6.3 Astra · PASS

The seven claims form a complete argument for the stated separation. The decisive lower bound controls private refinements through their actual continuations, avoiding any inference from pooled Choi rank alone. The projection estimates retain the full event masses and correctly accommodate private discards. The numerical bounds hold uniformly throughout the stated dimension interval. The isolated detector’s signed ensemble reproduces the required operation and cancels the terminal cross block before pooling. Both figures agree with the proofs. The comparison with [@memory], preprint p. 6, Theorem 3 and equation (24), correctly distinguishes incompatibility for a fixed strategy from the present optimization over compatible detectors. The attribution to [@grandtensor], Theorem 12.456 and Proposition 12.457, matches the supplied attribution, although the monograph text was unavailable for independent verification. The proofs are self-contained and make no unsupported priority claim.

- **reset model** — PASS. The operational certificate, private pooling and memory accounting are consistent.

- **causal envelope** — PASS. The support isometry, residual recursion, rank bound and extended mean argument are valid.

- **survivor tree** — PASS. Both directions are justified, including measurable densities, support completion and consistent infinite realization.

- **exchange graph** — PASS. The Choi normalization, exchange symmetry and trace-norm estimates are correct.

- **finite exchange model** — PASS. Sector dimensions, maps and compensating preparation are consistently specified.

- **finite exchange envelope** — PASS. Positivity, stationarity, four-step replacement, deadline coefficients and both detector constructions check out.

- **quadratic storage** — PASS. The continuation estimates, rank obstruction, uniform error tolerance and conversion to physical probability establish the claimed quadratic lower bound.

### Mathematical rigor · Gemini 4 Neon · PASS

All seven claims and their proofs are mathematically rigorous, complete, and self-contained. In **causal envelope**, the Choi domination bound, residual purification recursion (properly attributed to Pélissier [@grandtensor], Theorem 12.456), support isometry with coordinatewise conjugation for nonminimal dilations, rank bound $d^2-1$, mean stopping time, geometric tail under $p_j>0$, and faithful-test independence are verified without gaps. In **survivor tree**, the standard Borel martingale density construction, measurable spectral Gram-Schmidt factorization, and Moore-Penrose completion $(A_v^+H_v)^{\mathsf T}$ rigorously establish both finite-horizon directions and direct implementation for a consistent infinite tree, without interchanging limits and minima. In **exchange graph**, the $U_S$-eigenspace identification $\operatorname{ran}(G)$, positive block trace-norm inequality, and estimate $2\delta+4\sqrt{\gamma}$ hold with exact constants. In **finite exchange model** and **finite exchange envelope**, complete positivity, trace preservation, unitality, $K^4=D$, uniform bounds ($t_0\theta_0\succeq 0.15\omega$, $1.001e<0.15$, $\kappa\le\lambda_Fj$ on $8192m\le d\le 8704m$), the classical $T_0$ and isolated deadline-three signed-ensemble policies (after measuring the independent first tag), and synchronization across sectors all verify. In **quadratic storage**, the measurable square-root refinement on width $\le N/2$, contraction bounds $\sqrt{b\mathbb E s'}\le\sqrt{s_P}+\sqrt o$ and $\sqrt{b\mathbb E f'}\le\sqrt{f_Q}+\sqrt o$, uniform numerical margin $4B_0/\sqrt b<0.34$ at $\epsilon=10^{-12}$, rank-doubling dephasing bound $D'\ge 1$, and conversion to probability $>1/32$ on $u_A$ (with $m=\lfloor d/8192\rfloor$ for $d\ge 131072$) are exact. Both figures and all attributions match the verified sources.

- **reset model** — PASS. Formalizes finite-dimensional channel monitoring, faithful invariant target, standard Borel measurable kernels, exact certification with private pooling, and peak coherent dimension cleanly and consistently.

- **causal envelope** — PASS. Cumulative upper bound, eigenvalue formula, residual recursion, purifying support isometry for nonminimal dilations, width bound $d^2-1$, extended mean, equivalence of almost sure stopping with $K^i\to D$ and $p_j>0$, and faithful-test independence are all rigorously proved.

- **survivor tree** — PASS. Both directions over finite horizons follow rigorously from the jointly measurable martingale Radon-Nikodym density, spectral Gram-Schmidt factorization, and Moore-Penrose instrument completion; the infinite statement properly requires a consistent tree.

- **exchange graph** — PASS. Channel normalization, $EV=TV=D_{u_B}$, $s_0=(I_2+X_2/m)\otimes u/2\preceq 3u_B/2$, positive block Cauchy-Schwarz inequality, $U_S$-eigenspace identification, and the spectator estimate $\|\rho-u_F\otimes u_B\otimes\xi_L\|_1\le 2\delta+4\sqrt{\gamma}$ are exact.

- **finite exchange model** — PASS. Sector dimensions sum to $d$, parameters satisfy all identities uniformly on $m\ge 16$ and $8192m\le d\le 8704m$, and $W$, $W_X$, and the sector rules are well-defined.

- **finite exchange envelope** — PASS. Verified complete positivity of $L$, unitality, $t_0\theta_0\succeq 0.15\omega$, $K^4=D$, upper bounds via sector $Q$, simultaneous dimension-$m^2$ policy including $T_0$ returns, classical isolated deadline-three signed ensemble ($\kappa\le\lambda_Fj$, exact $Q,P$ cancellation), and sector synchronization.

- **quadratic storage** — PASS. Verified global mass bounds, measurable square-root refinement on width $\le N/2$, contraction estimates for projection onto $B$, $L^2$ bound $4B_0/\sqrt{b}<0.34$ at $\epsilon=10^{-12}$, dephasing rank obstruction $D'\ge 1$, probability $>1/32$ on $u_A$, and order-$d^2$ scaling via $m=\lfloor d/8192\rfloor$.

### Mathematical rigor · Claude Opus 5.6 · PASS

I checked every proof and constant by hand and found no consequential error. No editor objection was supplied.

Upper half: stationarity balances exactly, and $t_0-27/32>0.152$ gives $t_0\theta_0\succeq0.15\omega$. Substitution reproduces $F_2,F_3,F_4$. The returning mass suffices because $0.15>1.001e$. The $Q$ mass on input $u_A$ bounds all coefficients. At the isolated third deadline, $\kappa^2=xg/9$ gives the condition $g\le1296\lambda_F^2x$. It holds at the weakest endpoint, $0.1309>0.1259$. Both cross blocks cancel for each sign, and the averaged failure is $\alpha e\,u\otimes u_P$.

Lower half: the weakest step is replacing private components by their projections onto $B$ while keeping the actual continuation. The integrated contraction estimate justifies this without a dimension bound on complementary histories. The $L^2$ bound gives about $0.3296$ at zero error and $0.3309$ at $\epsilon=10^{-12}$, both below $0.34$. The kernel test gives $D'\ge1$, so the large-register probability is at least about $0.055>1/32$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$.

Quantifiers are correct. The bound covers every detector attaining deadlines two and three, including those with unrecorded discards. The infinite statement assumes a consistent tree, so no limit is exchanged with a minimum. Robustness is limited to unnormalized survivors.

Background results are credited to [@grandtensor] and proved here. The monograph text was not supplied, so its theorem numbering is unverified. The proofs do not depend on it. Preprint editions are identified, and no unsupported priority is asserted.

- **reset model** — Sound. The public operation, private pooling, charged registers, free resources and test state are specified. Equality to $q_iD$ protects every reference extension. The faithful test is justified in the next theorem.

- **causal envelope** — Correct. The upper bound, monotonicity, residual recursion and conjugate support isometry hold, including for nonminimal dilations. Singularity of each nonzero residual gives width at most $d^2-1$. The convergence equivalence and geometric tail are complete. The result is attributed as background.

- **survivor tree** — Correct. Kraus refinement gives the rank bound and node equality. The converse follows from measurable factors, the support isometry and routing the unused support to a discarded success outcome. The accompanying text supplies the measurable densities. The infinite case assumes a consistent tree.

- **exchange graph** — Correct. The reference marginal, dephasing identity and $s_0$ are verified. The range of $G$ is the positive eigenspace of the exchange. The off-diagonal bound gives $4\sqrt{\gamma}$, and two uses of $\delta$ give the stated constant with an arbitrary spectator.

- **finite exchange model** — Well defined. Sector dimensions sum to $d$, and $W$, $W_X$ and $L$ have the required trace multipliers. The compensating equation fixes a trace-one $\theta_0$. Its positivity is proved in the following theorem.

- **finite exchange envelope** — Correct. Unitality, $K^4=D$, the coefficients and the $N$-dimensional simultaneous detector are verified on every initial sector. The classical third-deadline ensemble has sufficient stationary mass, exact cancellation and the correct pooled failure. Synchronization across sectors is valid.

- **quadratic storage** — Correct. The mass bounds, cross-block inequality, projection estimate and $L^2$ averaging hold with the stated errors. The rank test gives probability above $1/32$ for dimension greater than $N/2$. The transfer to the faithful test and the order $d^2$ conclusion follow.

### Physical interpretation · GPT-6.3 Astra · PASS

The physical separation is established under the stated complete-emission and no-feedback assumptions. The isolated detector uses coherence within a collision while retaining only classical labels between collisions. The simultaneous lower bound charges the actual retained register and survives arbitrary private pooling. The distinction between these resources is consistent throughout both figures and the proofs.

The equilibrium compensation, four-step replacement identity, signed-ensemble cancellation and uniform numerical bounds check out. The lower bound correctly controls projected contributions using the unchanged physical continuation. Its probability estimate applies to all runs on $u_A$. The perturbation statement concerns unnormalized joint survivors and does not imply robustness under conditional-state errors alone.

The manuscript correctly credits [@grandtensor], Theorem 12.456, and distinguishes Proposition 12.457 from private pooling. The supplied attribution supports this division, although the monograph text was unavailable for independent verification. The comparisons with [@aldous], [@doeblin], [@raginsky] and [@memory] accurately distinguish their hypotheses and conclusions from the resource separation proved here. No unsupported priority claim is needed.

- **reset model** — PASS. The public operation, reference protection, emission access and charged memory are consistently specified.

- **causal envelope** — PASS. Residual purification, support completion, the uniform dimension bound and geometric survival estimate establish the stated conclusions.

- **survivor tree** — PASS. Measurable refinements and support extensions establish both directions. Infinite realization requires a consistent tree as stated.

- **exchange graph** — PASS. The exchange symmetry and positive-block estimate give the claimed trace-norm bound with the stated constants.

- **finite exchange model** — PASS. Sector dimensions, trace multipliers and equilibrium compensation are consistent.

- **finite exchange envelope** — PASS. The stationary preparation is positive uniformly. The simultaneous schedule and isolated signed ensemble realize the required pooled operations through the specified dilation.

- **quadratic storage** — PASS. The continuation estimates, rank obstruction, uniform error margin and conversion to physical probability establish the quadratic lower bound.

### Physical interpretation · Gemini 4 Neon · PASS

Through the physics lens, the manuscript presents a rigorous, physically transparent separation between isolated and simultaneous optimal equilibration monitoring in finite-dimensional collision models. The operational framework is clearly defined: repeated independent isometric dilations with complete emission access, no feedback into the system, exact reference-preserving reset certification, free classical storage and private discards, and charged quantum memory across cuts. Both the opening problem and concluding discussion accurately connect the mathematical mechanism to open-system equilibration, contrasting deterministic four-step relaxation and classical isolated-deadline protocols against the $\Theta(d^2)$ coherent memory forced by attaining the second and third optima jointly. The interpretation avoids common pitfalls: the exchange symmetry is explicitly identified as a correlation of the Choi test state rather than an action on the distant reference, private pooling is cleanly separated from the stronger public-record condition of [@grandtensor], Proposition 12.457, and the perturbation bound is properly qualified as controlling unnormalized survivor densities rather than conditional states alone. Scope limits regarding complete emission access and general approximate reset are stated honestly. Background results are accurately attributed to [@grandtensor], Theorem 12.456, and antecedents [@aldous], [@doeblin], [@exclusion], [@raginsky], [@lite07f2e6c24], [@memory], and [@schmidt] are compared with precise edition locators. All proofs, numerical bounds, and both figures are consistent and complete.

- **reset model** — PASS. Well-posed collision-model framework with clear operational assumptions (complete emission access, no feedback, arbitrary untouched reference, free classical records and private discards, exact input-independent reset certification) and faithful-state memory convention.

- **causal envelope** — PASS. Self-contained and rigorous proof of the optimal cumulative bounds, $d^2-1$ coherent memory upper bound, optimal extended mean, and mixing equivalence, properly attributed to [@grandtensor], Theorem 12.456, and valid for nonminimal dilations.

- **survivor tree** — PASS. Sound finite-horizon characterization of bounded coherent memory under private pooling, with rigorous measurable density and support-isometry completion arguments and an accurate comparison to fixed-strategy bounds in [@memory] and [@lite07f2e6c24]; avoids unjustified infinite-horizon limit exchanges.

- **exchange graph** — PASS. Verified channel construction, bit-dephasing and $s_0\preceq 3u_B/2$ properties, and tight trace-norm exchange bound with spectator; physically clarified as a Choi-state symmetry rather than an operation on the reference.

- **finite exchange model** — PASS. Consistent seven-sector unital collision model with well-defined sector dimensions and uniform parameter ranges $m\ge 16$, $8192m\le d\le 8704m$; notation properly disambiguates channel parameter $q$ from stopping probabilities $q_i$.

- **finite exchange envelope** — PASS. Verified complete positivity, trace preservation, stationarity, uniform positivity $t_0\theta_0\succeq 0.15\omega$, four-step reset $K^4=D$, deadline optima, $m^2$-dimensional simultaneous protocol, and classical isolated protocols including cross-block cancellation at deadline three; Figure 1 is accurate.

- **quadratic storage** — PASS. Verified projection, $L^2$ contraction, positive block, and uniform numerical estimates ($4B_0/\sqrt{b}<0.34$, probability $>1/32$) on $u_A$, yielding worst-case order $d^2$ for $d\ge 131072$; stability scope on unnormalized survivors and Figure 2 are accurate.

### Physical interpretation · Claude Opus 5.6 · PASS

I found no material defect in the physical model, proofs or interpretation. The reset criterion $q_iD$ gives input-independent stopping, the stationary state and an unchanged, uncorrelated reference. The article separates private pooling from public-record certification.

I recomputed the decisive steps. Sector weights sum to $33x+t_0=1$. The compensating preparation satisfies $t_0\theta_0\succeq0.15\omega$. The path from $A$ gives $p_2=\lambda_F$ and $p_3=\lambda_F+\alpha q$, the $Q$ masses give matching upper bounds, and $K^4=D$ on every sector. Cancellation at the isolated third deadline needs $\kappa\le\lambda_Fj$, which holds because $1296\lambda_F^2/8704>0.130$ while $g<0.126$. In the converse, the exact constant is $4\sqrt{7/1031}<0.33$, and with $\epsilon=10^{-12}$ it is about $0.331<0.34$. The rank test gives $D'\ge1$, so the large-register probability is at least about $0.055>1/32$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$.

The lower bound covers all private refinements, applies the actual continuation unchanged and uses no infinite-horizon limit. The physical conclusion is properly limited to complete emission access, exact certification and the stated tolerance on unnormalized survivors.

Simultaneous attainment, the $d^2-1$ bound and the optimal mean are credited to [@grandtensor], Theorem 12.456. The monograph text was not supplied, so I checked consistency with the stated attribution, not the source wording. The proof here is self-contained, so correctness does not depend on it. Comparisons with [@aldous], [@doeblin], [@exclusion], [@raginsky] and [@memory] match the supplied readings, and no priority is asserted.

- **reset model** — Sound. Charged memory, free classical resources, absence of feedback and the public certificate are explicit. Testing peak dimension on the faithful density $\omega$ is justified in **causal envelope**.

- **causal envelope** — Correct. Propagated successes remain stationary, which gives the upper bound. The residual recursion and support isometry give causal attainment, including for nonminimal dilations. Maximality makes nonzero residuals singular, hence dimension at most $d^2-1$. The mean and convergence equivalences follow. The inherited content is attributed.

- **survivor tree** — Correct in both directions. Resolving discards gives pure refined histories with rank bounded by register dimension. The measurable support isometry supplies the converse. The infinite statement is restricted to a consistent tree, and the comparison with fixed strategies is accurate.

- **exchange graph** — Correct. The range of $G$ is the positive eigenspace of the bit flip combined with exchange. The off-diagonal estimate gives $4\sqrt{\gamma}$, and the two marginal comparisons give $2\delta$. The spectator is handled properly.

- **finite exchange model** — Well defined. Sector dimensions, trace multipliers and the compensating equation are consistent. Complete positivity and positivity of $\theta_0$ are proved in **finite exchange envelope**.

- **finite exchange envelope** — Correct. Unitality, the coefficients $0,0,\lambda_F,\lambda_F+\alpha q,1$ and $K^4=D$ check on every sector. The signed ensemble cancels the terminal cross block for each member with only classical storage. The simultaneous detector needs dimension $m^2$ only at cut two.

- **quadratic storage** — Correct. The cross-block, projection and mean-square estimates hold for arbitrary private refinements. The numerical margins are uniform over the dimension interval and include the stated perturbation. Projected mass converts correctly to physical probability on $u_A$, and the upper and lower orders match at $d^2$.

### Prior work and novelty · GPT-6.3 Astra · PASS

The manuscript correctly identifies the contribution as a quadratic separation between isolated and simultaneous reset monitoring. It credits simultaneous attainment, the coherent upper bound and the optimal mean to [@grandtensor], Theorem 12.456, and distinguishes the stronger public-record requirement of Proposition 12.457. These attributions agree with the supplied bibliographic guidance. Independent verification of the monograph text remains unavailable.

The closest antecedent is [@memory], preprint Theorem 3 and the counterexample following equation (24), p. 6. That example establishes incompatibility of separately minimized memory costs for a fixed strategy. The present construction permits different detector strategies after connection to the channel, imposes optimal stopping operations and proves a quantitative lower bound despite private pooling. This distinction is consequential and accurately stated. The comparisons with [@aldous], [@doeblin], [@exclusion] and [@raginsky] appropriately identify inherited ingredients without claiming unsupported priority.

The signed ensemble supplies the necessary cancellation at the isolated third deadline. Simultaneous optimality removes its auxiliary sector. The exchange estimate and projected-mass argument then exclude small registers on a uniformly positive fraction of runs. The dimensional interval, perturbation estimates and conversion to physical probability support the claimed worst-case order. I find no material defect requiring revision.

- **reset model** — PASS. The operational assumptions distinguish private pooling from public certification and specify the charged resource.

- **causal envelope** — PASS. The inherited construction is credited explicitly. The support isometry, residual rank bound and geometric tail argument establish the stated conclusions.

- **survivor tree** — PASS. The measurable refinement and support completion justify the reduction while preserving the distinction from fixed-strategy memory optimization.

- **exchange graph** — PASS. The exchange symmetry, marginal identities and trace-norm estimate follow from the displayed construction.

- **finite exchange model** — PASS. Sector dimensions, channel parameters and compensating preparation are consistent.

- **finite exchange envelope** — PASS. Stationarity, four-step replacement, deadline bounds and both detector constructions hold throughout the stated dimension interval.

- **quadratic storage** — PASS. The continuation estimates control private refinements without bounding complementary histories. The rank obstruction and uniform constants establish the probability bound and quadratic separation.

### Prior work and novelty · Gemini 4 Neon · PASS

Novelty and attribution are accurately scoped throughout. The background simultaneous optimality theorem, uniform $d^2-1$ coherent dimension bound, and minimum extended mean in **causal envelope** are explicitly credited to A. Pélissier [@grandtensor], V158, Theorem 12.456, with a self-contained proof, and the weaker public-timestamp condition permitting private pooling is clearly distinguished from the stronger public-record requirement of Proposition 12.457. Antecedent comparisons match the verified preprint editions and locators: classical fixed-start strong uniform times in [@aldous] (1986 technical report, Proposition (3.2)), fixed-target specialization of resource-breaking and Doeblin decompositions in [@doeblin] (v2, Proposition III.3 and Section V.A, equation (V.10)) and [@exclusion] (v3, Definition 7), environment Radon–Nikodym realization in [@raginsky] (arXiv v3, Theorems 3.1, 3.3, 4.2 and Corollary 3.2), sequential network realization in [@lite07f2e6c24] (v2, Theorem 3), fixed-strategy memory characterization and incompatibility in [@memory] (arXiv v1, Proposition 3, Theorem 3 and equation (24)), and ensemble rank witnesses in [@schmidt] (arXiv v4, Definition 1 and Lemma 1). The genuinely new advance—a unital four-step equilibrating channel family in **finite exchange model**, **finite exchange envelope**, and **quadratic storage** admitting classical isolated optima at every deadline while forcing coherent memory of order $d^2$ under joint second- and third-deadline optimality with unlimited classical storage and private pooling—is rigorously established without unwarranted priority claims. Unchecked journal editions are not conflated with preprints, and no material attribution or scope defect remains.

- **reset model** — PASS: Clean operational definition; clearly distinguishes public-timestamp exact certification with private pooling from the stronger public-record condition of [@grandtensor], Proposition 12.457.

- **causal envelope** — PASS: Properly attributed to [@grandtensor], Theorem 12.456, as background with a complete self-contained proof; accurately contrasted with [@aldous], [@doeblin], [@exclusion], and [@raginsky].

- **survivor tree** — PASS: Rigorously extends the fixed-strategy memory characterization of [@memory], Proposition 3 and Theorem 3, and [@lite07f2e6c24], Theorem 3, to variable compatible detectors with standard Borel private records and direct system-operation criteria.

- **exchange graph** — PASS: Novel, self-contained quantitative exchange-symmetry estimate supporting the lower bound; all constants and matrix inequalities verified.

- **finite exchange model** — PASS: Well-defined unital collision-channel family tailored to separate isolated classical reset optimality from simultaneous optimality; parameters and positivity bounds are consistent.

- **finite exchange envelope** — PASS: Proves $K^4=D$, exact deadline coefficients, isolated classical optima at every deadline via private cross-block cancellation, and simultaneous attainment with coherent dimension $m^2$; genuinely advances beyond fixed-strategy incompatibility in [@memory], equation (24).

- **quadratic storage** — PASS: Proves the core novel lower bound of order $d^2$ (probability exceeding $1/32$ of dimension exceeding $N/2$ on $u_A$, robust to $10^{-12}$ unnormalized survivor perturbations), establishing worst-case order sharpness of [@grandtensor], Theorem 12.456, and accurately distinguished from [@schmidt], Definition 1 and Lemma 1.

### Prior work and novelty · Claude Opus 5.6 · PASS

I found no material defect in attribution or novelty scope. The article claims no priority.

Inherited results are credited. Simultaneous attainment, the $d^2-1$ bound and the optimal mean go to [@grandtensor], Theorem 12.456, and the stronger public-record condition is kept separate as Proposition 12.457. The monograph text was not supplied, so I checked these locators only against the stated attribution.

The other comparisons agree with the supplied readings. [@aldous], Proposition (3.2), covers a fixed classical start. [@doeblin], equation (V.10), gives the singleton specialization. [@exclusion], Definition 7, optimizes the replacement state. [@raginsky] leaves decision timing open. [@memory], Proposition 3, Theorem 3 and equation (24), fixes the strategy and already shows incompatible cutwise costs, which the article acknowledges. [@schmidt] is used only for comparison.

The distinct content is a channel with classical optima at each isolated deadline whose second and third optima jointly force memory of order $d^2$ under private pooling. None of the supplied antecedents, as read, states this. That does not establish priority.

I recomputed stationarity, positivity of $\theta_0$, $F_2$ and $F_3$, the condition on $\kappa$, the cross-block cancellation, the exchange estimate, $4\sqrt{7/1031}<0.33$, the perturbed bound $0.34$ and the choice of $m$. All are consistent.

One optional improvement: the geometric tail estimate in **causal envelope** is the fixed-target form of known submultiplicativity ([@doeblin], Lemma III.8(3); [@aldous], Lemma (3.7)). It is proved in full and not presented as new, so a citation is a courtesy.

- **reset model** — Pass. The definition fixes the target state, emission access, private pooling and charged memory. The distinction from the public-record condition of [@grandtensor], Proposition 12.457, is explicit.

- **causal envelope** — Pass as background. Simultaneous optimality, the dimension bound and the optimal mean are credited to [@grandtensor], and the dilation step to [@raginsky]. The proof is self-contained. Citing known submultiplicativity for the tail estimate would be optional.

- **survivor tree** — Pass. The fixed-strategy criterion is credited to [@memory]. The added freedom, varying the detector while preserving its public operations after connection to the dilation, is stated and justified in both directions. The infinite case is limited to a consistent tree.

- **exchange graph** — Pass. The channel property, the bound on $s_0$ and the estimate $2\delta+4\sqrt{\gamma}$ check, including the spectator. No supplied antecedent is misrepresented and no priority is asserted.

- **finite exchange model** — Pass. Sector dimensions, trace multipliers and the compensating preparation are consistent. This is an explicit construction and needs no further attribution.

- **finite exchange envelope** — Pass. The coefficients $0,0,\lambda_F,\lambda_F+\alpha q,1$, the identity $K^4=D$, the detector of dimension $m^2$ and the classical optima at isolated deadlines all check. The separation goes beyond the fixed-strategy example in [@memory], equation (24), which the article credits.

- **quadratic storage** — Pass. The bound covers every private refinement and every compatible detector, and the numerical margins hold uniformly over the dimension interval. The order $d^2$ conclusion is confined to the worst case, with the upper bound credited to [@grandtensor]. The relation to [@schmidt] is stated accurately.

### Exposition · GPT-6.3 Astra · PASS

The article identifies the physical problem, credits the inherited simultaneous construction and explains the obstruction to a memory lower bound before introducing the exchange channel. The comparison with [@memory], preprint pp. 5–6, Proposition 3, Theorem 3 and equation (24), correctly distinguishes incompatible costs for a fixed strategy from the present optimization over detectors with identical connected public operations. The classical comparison with [@aldous], 1986 report pp. 7–8, accurately retains the prescribed starting state. The attribution to [@grandtensor], Theorem 12.456 and Proposition 12.457, matches the supplied attribution, although the monograph text was unavailable for independent verification. No broader priority claim is made. The proofs and figures consistently distinguish private contributions from public certification. The numerical bounds are uniform over the specified dimension interval, and the stability conclusion concerns unnormalized survivors. The infinite monitoring argument requires no exchange of optimization and horizon limits. I found no material exposition or proof defect requiring revision.

- **reset model** — PASS. The operational certificate, reference protection, private pooling and memory convention are clearly distinguished.

- **causal envelope** — PASS. The residual recursion, support isometry, uniform dimension bound and geometric tail argument establish the stated conclusions with appropriate attribution.

- **survivor tree** — PASS. The surrounding text supplies the measurable density construction and explicit support completion needed by both directions. The infinite assertion is appropriately restricted.

- **exchange graph** — PASS. The exchange symmetry, marginal estimates and trace norm constants are consistent.

- **finite exchange model** — PASS. Sector dimensions, equilibrium weights, tag identifications and compensating preparation are specified consistently.

- **finite exchange envelope** — PASS. Stationarity, returning preparation bounds, deadline coefficients and signed ensemble cancellation check out. The figure accurately distinguishes the two policies.

- **quadratic storage** — PASS. The projected subprobability argument, continuation estimates, rank obstruction and conversion to physical probability support the quadratic lower bound and stated perturbation tolerance.

### Exposition · Gemini 4 Neon · PASS

The exposition follows a clear, self-contained route suited to mathematical physics. The abstract and introduction open with the physical monitoring problem, state the framework and main quadratic separation early, and explain the central obstacle—private pooling versus pooled Choi rank—before introducing the technical machinery. Background results and antecedents are accurately attributed with edition-specific locators: Pélissier's simultaneous construction, dimension upper bound, and optimal mean (Theorem 12.456) are distinguished from the stronger public-record condition (Proposition 12.457), alongside precise scope comparisons with Aldous–Diaconis, Hirche, George–Hirche–Nuradha–Wilde, Raginsky, Chiribella–D'Ariano–Perinotti, Bisio–D'Ariano–Perinotti–Sedlák, and Terhal–Horodecki. Notation, trace-norm normalization (without a factor of one-half), parameter roles (explicitly distinguishing channel parameter q from stopping probabilities q_i), and uniformity over the dimension interval are maintained consistently across prose, proofs, and figures. The measurable-tree discussion avoids interchanging an infinite-horizon limit with a minimum, and the closing section reconnects the separation to physics while explicitly demarcating exact and perturbative hypotheses from open extensions. Both figures accurately depict the isolated-versus-simultaneous cancellation trade-off and the third-collision block constraint, matching the proofs with no consequential defects.

- **reset model** — PASS: Clear, unambiguous operational model and notation; the input-first Choi convention, cut accounting, private pooling, and faithful-test peak dimension are consistent with all subsequent sections.

- **causal envelope** — PASS: Properly attributed to Pélissier Theorem 12.456 and Raginsky; self-contained proof cleanly checks the eigenvalue formula, support isometry (including nonminimal dilations), d^2-1 width, mean stopping time, geometric tail, and faithful-test independence.

- **survivor tree** — PASS: Well-motivated by the comparison with fixed-strategy memory criteria; the preceding measurable density construction and following explicit Moore–Penrose completion align cleanly with the proof, with finite-horizon equivalence separated from infinite consistency.

- **exchange graph** — PASS: Concisely motivated and rigorously proved; the symmetry argument, positive block trace-norm inequality, and spectator-assisted trace-norm estimate match all later invocations.

- **finite exchange model** — PASS: Dense sector architecture is clearly previewed in the surrounding prose, with parameter roles, tag identifications, and the dimension window 8192m <= d <= 8704m explicitly explained.

- **finite exchange envelope** — PASS: Proof verifies complete positivity, uniform positivity of the compensating preparation, K^4 = D, optimal deadline schedule, simultaneous N-dimensional construction, and isolated classical policies, supported accurately by Figure 1.

- **quadratic storage** — PASS: Reader's route from survivor support and cross-block constraints through the L^2 bound and bit-dephasing rank obstruction is transparent and verified uniformly; Figure 2 and the closing remarks accurately frame the 10^{-12} unnormalized stability scope and d^2 scaling.

### Exposition · Claude Opus 5.6 · PASS

I traced the route from the physical question to the lower bound and recomputed the estimates it uses. I found no consequential error.

The introduction states the result, its antecedents and the obstacle (private splitting of the pooled survivor) before the machinery. The text agrees with the proofs on three points. The second optimum exhausts the stationary mass. This excludes the $X$ partners. The third optimum then bounds the $Q,P$ cross block of each private component.

Checks: stationarity and $W(u_B)=q\omega+eu_P$ hold. The largest negative contribution to $t_0\theta_0$ is $27/32$, which leaves more than $0.15\omega$. The formulas for $F_2,F_3,F_4$ follow by substitution. The partner condition reduces to $g\le1296\lambda_F^2x$, with values about $0.1259$ and $0.1309$ at the unfavorable endpoints. The exact lower-bound constant is $4\sqrt{7/1031}\approx0.3296$. With the stated errors it is about $0.331$, below $0.34$. Hence the probability is at least about $0.055$, above $1/32$. The choice $m=\lfloor d/8192\rfloor$ is admissible once $m\ge16$.

Both figures agree with the proofs. The second correctly restricts vanishing failure cross blocks to the exact case.

Comparisons with [@aldous], [@raginsky], [@doeblin], [@exclusion], [@memory], [@lite07f2e6c24] and [@schmidt] match the supplied readings and name the edition where it matters. Credit to [@grandtensor] matches the supplied attribution. The monograph text was not supplied, so I could not check its wording. The article makes no priority claim.

Repeated symbols ($L$, $C$, $A$, $H$) and the twice-told three-party example are matters of preference and need no change.

- **reset model** — Pass. The public certificate, free resources, charged registers and Choi convention are explicit. Private pooling is clearly separated from the stronger public-record condition. Testing dimension on $\omega$ is justified at the end of the proof of **causal envelope**.

- **causal envelope** — Pass. The upper bound, residual recursion, support isometry with conjugated coordinates, width $d^2-1$, mean formula and geometric tail are correct. The nonminimal dilation and the vanishing residual are covered. Credit to [@grandtensor], Theorem 12.456, appears in the introduction, in the section text and in the proof.

- **survivor tree** — Pass. Both directions hold. The measurable density construction precedes the proof that invokes it, and the text supplies a measurable completion off the occupied support. The infinite statement is limited to a consistent tree. The comparison with the fixed-strategy criterion of [@memory] states that the detector may change on free inputs.

- **exchange graph** — Pass. The reference marginal, both uniform replacements and $s_0\preceq3u_B/2$ are correct. The symmetry estimate gives $4\sqrt{\gamma}$, and the triangle inequality gives $2\delta+4\sqrt{\gamma}$ in the unhalved trace norm. The text correctly describes the exchange as a symmetry of the joint test density.

- **finite exchange model** — Pass. Sector dimensions, tags and trace multipliers are consistent. The preparation equation is exactly the stationarity condition. The surrounding text explains the roles of $X$, $T_0$ and the two bounds on $d/m$, and distinguishes $q$ from $q_i$.

- **finite exchange envelope** — Pass. Complete positivity, positivity of $\theta_0$, the coefficients through deadline four and $K^4=D$ check on every initial sector. The simultaneous detector uses dimension $N$ only at cut two on $A$. The signed ensemble has the required mean, cancels the $Q,P$ block for each member and gives pooled failure $\alpha e u\otimes u_P$. The synchronized policies give common laws on all sectors.

- **quadratic storage** — Pass. The bound $s_P\le\alpha h+2\epsilon$, the contraction step, the $L^2$ estimate and the numerical margin are correct. Only histories of dimension at most $N/2$ are refined, and complementary mass is handled properly. Dephasing gives rank at most $N$ in dimension $2N$, so $D'\ge1$. The robustness claim is confined to the two unnormalized survivors, and the order $d^2$ conclusion follows with **causal envelope**.
