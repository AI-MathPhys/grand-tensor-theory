# Referee assessments

Quadratic coherent memory for simultaneous quantum reset deadlines · GTT-QIN-001 · v1

Final automated responses, grouped by topic. Internal cross-references have been replaced with manuscript numbers. The article, its proofs and registered references were supplied together. Individual assessments may use different notation.

[Review summary](report.md) · [Paper](../paper/main.pdf) · [Revisions](responses.md)

## Rigor · PASS

The revised graph supports the stated separation between isolated and simultaneous reset deadlines. The essential converse survives arbitrary private pooling because positivity constrains each refined success and failure before averaging. The calendar argument also controls uninterrupted storage on individual runs without assuming that the detector measures the clock. I checked the revised balance equation, the overlapping negative contributions on $P$, the preparation traces, the constructive memory bounds, the endpoint error estimates and the uniform numerical constants. The conditional entanglement argument accounts for the physical memory after private discards. The limiting statements follow from finite dimensional estimates and nonnegative summation, with no unjustified interchange of limits. The simultaneous upper bound is appropriately attributed to [4]. The supplied comparison with [5] distinguishes realization of a specified strategy from optimization over all detectors inducing the prescribed public law. Broader literature priority remains unresolved and is unnecessary for the mathematical conclusions. The general optimal leading memory coefficient and the corresponding separation for an identity idle remain explicitly open.

## Physics · PASS

The revised claims support the stated physical separation. The decisive result is that compatibility of optimal public reset probabilities can require quadratic coherent dimension even when each deadline separately admits classical storage. The proof accommodates private discards, pooling and coherent processing of the emitted radiation. The corrected equilibrium calculation, the two positivity arguments and the calendar continuation estimates withstand independent checking. The duration result concerns individual histories on the specified input, with entanglement evaluated using the entangled test preparation. Its interpretation requires the accessible idle-sector radiation and discrete calendar specified in the manuscript. The bounds are uniform in the stated dimension range, with conservative constants and explicit rounding. The simultaneous purification construction is appropriately attributed to [4]. The distinction from the realization criteria in [5] and the replacement optimizations in [2] and [3] is substantive. The supplied literature record does not establish exhaustive priority, and the article appropriately avoids claiming it. No unresolved scientific gap requiring reopening of the assigned claims was identified.

## Novelty · PASS

The revised manuscript establishes a substantive separation between isolated and simultaneous reset deadlines. The strongest supplied antecedent for unrestricted attainment is correctly attributed to Pélissier [4], Theorem 12.456. The additional geometric tail estimate follows directly from stationary minorisation. The principal contribution is the converse over all detectors inducing the prescribed public subchannels, together with classical isolated policies for the same channel. Proposition 3 and Theorem 3 of [5] already address classical side information and compatible memory decompositions for specified strategies. The manuscript explains why those realization criteria alone do not establish the present separation. The preliminary qubit example is now distinguished appropriately from the compatibility result. Its obstruction occurs at a single deadline, whereas the constructed four-collision family admits classical isolated optima and forces quadratic simultaneous storage at a fixed positive increment. The calendar results further establish uninterrupted storage and conditional entanglement on the same runs, with matching integrated orders and two distinct endpoint accuracy scales. These conclusions have identifiable mathematical and physical content independently of priority. The corrected overlapping sector estimates, public pooling arguments, probability normalizations and calendar hypotheses withstand examination. The supplied literature comparison supports the stated distinctions. It does not establish exhaustive priority, particularly concerning related restricted measurement and quantum data hiding results. The manuscript makes no such priority claim and asserts no general optimal exchange measurement region. I found no scientific gap requiring reopened research or writing defect requiring revision within the assigned graph.

## Exposition · PASS

The revised manuscript gives a coherent route from the physical certification problem to the simultaneous memory lower bound. The introduction identifies the inherited attainment theorem [4], the distinction between stationary and optimized replacement, and the freedom to choose a detector under a prescribed public law. The preliminary qubit example now explains why a single difficult deadline would establish a different separation. The main proof obstacle appears before the exchange construction. The reader can follow the central argument through Theorem 3.4, Lemma 4.1 and Theorem 4.2 without first mastering the duration estimates. I checked the corrected overlapping sector estimates, normalization of the preparations, conditional and unconditional probabilities, endpoint error scales and integer rounding. The duration argument distinguishes analytical refinement and freezing from physical measurements, and the discussion correctly limits the conclusions to the specified accessible radiation and discrete clock. The comparison with [5] identifies the relevant difference in quantifiers. The supplied literature checks support that comparison without establishing priority, which the manuscript does not claim. I found no remaining scientific gap or necessary exposition repair in the assigned claims.

## Assessment of the 22 mathematical items

### [Definition 2.1](../paper/main.pdf#page=4) · reset model

**Rigor**  The operational assumptions specify the allowed instruments, reference systems, public events and charged quantum resources sufficiently. The input-first Choi convention is consistent throughout. Faithfulness ensures that the stationary domination coefficient is well defined.

**Physics**  PASS. The operational assumptions specify the system, accessible environment, absence of feedback, initial independence and accounting of persistent quantum systems. Requiring the public subchannel to equal $q_jD$ imposes reference preservation and input-independent announcement probabilities while allowing private pooling. The distinction between isolated and simultaneous optimality is precise.

**Novelty**  PASS. The public subchannel requirement specifies reference-preserving replacement and allows unrestricted private pooling. The complete dilation, absence of feedback and accounting of persistent quantum systems identify the operational class over which the subsequent converse is proved.

**Exposition**  The definition distinguishes public certification from private refinements and specifies the physical access, absence of feedback and memory accounting needed throughout. The unnormalized Choi convention is consistent with the later normalized test states.

### [Proposition 2.2](../paper/main.pdf#page=5) · fixed target distinction

**Rigor**  The stated stationary distribution is invariant. The minimum stationary ratio is $1/4$, while the common componentwise mass is $1/2$. Output dephasing preserves feasibility, so the example also excludes an improvement by coherent replacement states. The Hermitian relaxation is correctly distinguished without claiming an additional strict separation.

**Physics**  PASS. The stationary distribution is $(2/5,3/5)$, the least stationary ratio is $1/4$, and the common unrestricted replacement mass is $1/2$. Output dephasing preserves domination. The comparison correctly distinguishes the stationary ray, positive replacement cone and Hermitian relaxation without claiming an additional strict inequality.

**Novelty**  PASS. The stationary distribution and coefficients $1/4$ and $1/2$ are correct. The proof distinguishes the prescribed stationary ray from optimization over positive replacements in [2] and the Hermitian relaxation in [3]. It claims strict separation only for the comparison demonstrated.

**Exposition**  The two classical rows give stationary distribution $(2/5,3/5)$, fixed coefficient $1/4$ and optimized coefficient $1/2$. Dephasing justifies restricting the optimization to diagonal outputs in this example. The distinction between the positive replacement optimization in [2] and the Hermitian relaxation in [3] is accurate within the supplied source checks.

### [Theorem 2.3](../paper/main.pdf#page=6) · causal envelope

**Rigor**  The domination argument correctly extends earlier successes by stationarity. The conjugated singular vectors specify the required isometry on the occupied purification support, and extra output coordinates allow extension for nonminimal dilations. Singular residuals give the claimed dimension bound. The geometric tail follows because the normalized residual channel preserves the stationary state. The extended mean formula and both directions of the stopping criterion hold.

**Physics**  PASS. Free extension of earlier successes is justified by stationarity. The common left singular vectors and conjugated right singular vectors give the required physical isometry on the occupied support. Additional coordinates handle nonminimal dilations without increasing persistent memory. Faithfulness makes a maximal nonzero residual singular. The geometric tail argument uses a stationary residual channel and establishes summability whenever some coefficient is positive. Monotone convergence covers infinite stopping times. The inherited construction is attributed.

**Novelty**  PASS. The simultaneous construction and dimension bound are explicitly inherited from [4]. The occupied-support isometry has the correct conjugation convention and admits an extension for nonminimal dilations. The singular residual gives the stated dimension bound. The geometric estimate follows from the invariant remainder channel, and monotone convergence justifies the extended mean.

**Exposition**  The inherited construction is explicitly attributed to [4]. The residual identity, occupied support isometry, extension to unused coordinates and termination at zero residual are explained. The geometric estimate establishes summability without assuming a uniform relaxation rate across channels. The extended mean follows by monotone convergence.

### [Lemma 2.4](../paper/main.pdf#page=7) · private refinement

**Rigor**  Resolving the actual joint conditional state into pure vectors gives column widths bounded by the physical memory dimension. Using the same continuation on hidden refinements preserves the required positive decomposition. The manuscript's measurable factor construction also establishes the converse for continuously distributed records.

**Physics**  PASS. Pure refinements within each classical history preserve the actual memory width and use the same future instrument. Positivity and absence of feedback give the required componentwise decompositions. The supplementary measurable-factor argument in the article supplies normalization for continuous ensembles on the occupied support. No physical purification of discarded systems is assumed in the converse.

**Novelty**  PASS. The mathematical pure refinement preserves the actual memory dimension and applies the same future instrument to all hidden components of a history. The measurable factorization supplied in the article completes the continuous-record converse. The distinction from the fixed-strategy realization criteria of [5] is appropriate.

**Exposition**  The proof explicitly keeps the continuation fixed across hidden refinements of one history. The surrounding text supplies the measurable factorization and instrument normalization for continuous records. The distinction between a mathematical purification and an actually retained register is maintained.

### [Lemma 3.1](../paper/main.pdf#page=8) · exchange graph

**Rigor**  The reference marginal gives the correct Choi normalization. The output density has maximal relative eigenvalue $1+1/m\le3/2$. The two marginal estimates and exchange symmetry yield the trace norm bound, and the factor of one half in the projection estimate is correct.

**Physics**  PASS. The normalized graph projector has uniform reference marginal. Its output marginal has maximal relative eigenvalue $1+1/m\le3/2$. The two diagonal blocks after dephasing give the asserted trace norm identity. Partial tracing and the triangle inequality yield the marginal estimate and subsequently the projection bound. The exchange is a mathematical description of the Choi state and requires no detector access to the reference.

**Novelty**  PASS. The reference marginal, output marginal and two dephased blocks give the asserted channel and discrepancy identities. Partial traces control the marginal imbalance, and the projection estimate follows with the correct factor of one half. The manuscript uses this as a construction-specific rank witness without claiming priority for general exchange measurements.

**Exposition**  The exposition motivates the exchange before introducing its formulas. The diagonal blocks give the correct reference marginal, and tracing the two discrepancies controls the averaged marginal. The factor of two in the trace norm estimate and the factor of one half in the projection test are consistent.

### [Definition 3.2](../paper/main.pdf#page=10) · collision model

**Rigor**  The seven sector dimensions sum to $d$. The tag dimensions, embedding conventions and trace-linear extensions are consistent. Complete access to preparation partners and labels supplies the purification resources used by the constructive policies.

**Physics**  PASS. The sector dimensions sum to $d$, the tag identifications have the prescribed dimensions, and the replacement terms carry the incoming trace. The opposite signs of the cross blocks are physically realizable through the two completely positive alternatives. The model explicitly supplies the preparation partners and sector records used by the policies.

**Novelty**  PASS. The sector dimensions sum to $d$, the stationary weights are consistent and both parameter ranges are specified. The channel provides the opposing cross blocks and accessible purification resources required for the separation. Its physical assumptions are explicit.

**Exposition**  The roles of the seven sectors are explained before the numerical construction. Their dimensions sum to $d$, and the stated weights agree with the uniform stationary density. The accessible preparation partners and alternative labels are specified, which is essential for the subsequent isolated policies.

### [Proposition 3.3](../paper/main.pdf#page=10) · jump envelope

**Rigor**  The corrected estimate collects both negative contributions on $P$, whose combined relative density is $e/4+21/32$. The resulting lower bounds on $t_0\theta$ hold in both parameter regimes. The balance equation has the correct trace and yields stationarity. The iterates of $\theta$, bounds on $F_2,F_3$, common minimizing direction and classical extraction policies all check. In particular the returning preparation dominates the required selected operator in each case.

**Physics**  PASS. The corrected treatment of overlapping subtractions on $P$ gives relative subtraction $e/4+21/32$, at most $29/32$ throughout the allowed range. On $Q$ the subtraction is $27/32$. Together with $t_0\ge1-33/8192$, these bounds validate the stated lower bounds on $t_0\theta$. The balance equation has the correct trace. The iterates, sector dominations and common minimizing direction establish the five coefficients. The returning preparations on $T_0$ provide sufficient mass for both parameter regimes, and the partner measurement implements the advertised selections.

**Novelty**  PASS. The corrected negative contributions on $P$ sum to $e/4+21/32$ relative to the uniform state. Together with the other disjoint sector estimates this supports the stated lower bounds on $t_0\theta$. The balance equation, subsequent iterates, common minimizing direction and returning-preparation policies establish the claimed envelope and classical attainability on the complementary initial sectors.

**Exposition**  The corrected calculation combines the two negative contributions on $P$ before comparing disjoint sectors. The resulting relative bound $e/4+21/32$ and the $Q$ bound $27/32$ support both stated lower bounds for $t_0\theta$. The balance equation gives the correct trace. The sector evolution, common minimizing direction and classical extraction policies establish the asserted coefficients and survivors.

### [Theorem 3.4](../paper/main.pdf#page=12) · isolated pairing

**Rigor**  The randomized phase produces the required uniform replacement component while preserving both dephasing and replacement on each pair. The stated bound on $\kappa$ fits the available $X$ mass throughout the parameter range. The opposite cross blocks cancel exactly, and the remaining diagonal block dominates the selected failure. The construction uses only a classical index between the two relevant collisions and gives the correct pooled public law.

**Physics**  PASS. The phase randomization produces the required uniform replacement contribution on $X$ while preserving the two componentwise maps entering the cross block. The prescribed $\kappa$ cancels the cross blocks and fits within $\lambda j$ in both parameter regimes. The resulting failure is a positive summand accessible through the current purification. Delayed public announcement on the other sectors restores the common coefficient. The distinction between a classical pair index and a retained graph purification is operationally sound.

**Novelty**  PASS. The averaged paired ensemble has the prescribed second Choi density, and the bound on $\kappa$ fits the available replacement share throughout both parameter ranges. The opposing cross blocks cancel separately on paired components. Accessible purification permits the terminal split. This explicit classical policy supplies the essential isolated-attainment half of the compatibility separation.

**Exposition**  The paired ensemble explains concretely what the earlier certificate consumes. The independent signs remove the unwanted average cross terms, the tag produces the required uniform auxiliary density, and the chosen $\kappa$ cancels the subsequent cross blocks. The available replacement mass suffices in both parameter ranges. The figure distinguishes the particular purification policy from the classical isolated policy.

### [Lemma 4.1](../paper/main.pdf#page=14) · graph price

**Rigor**  The aggregate failure support forces every positive refined failure onto $P$. The two-dimensional determinant inequality then bounds the square root probability distance. Both marginal channels used to compare $H_i$ with $I/N$ are valid contractions. Testing the kernel and averaging the available $P$ success mass gives the claimed factor $8qw/g$ without imposing individual private resets.

**Physics**  PASS. Support of the aggregate failure confines almost every positive refined failure to $P$. The two-dimensional positivity test consequently charges the entire cross block to success. The square-root probability distance contracts under the channels used in the exchange argument. Testing the kernel gives the stated deficit bound after averaging the available conditional success mass $qw$. The proof controls all admissible strategies inducing the public law.

**Novelty**  PASS. Positive refined failures inherit the aggregate support restriction. The two-dimensional positivity inequality controls the square-root probability distance, and the kernel test yields the claimed mean dimension deficit. The argument applies to every compatible detector with private pooling. This is a substantive extension beyond a Schmidt-number obstruction for a prescribed effect.

**Exposition**  The proof makes the decisive positivity argument at the level of individual refined failures before pooling. The two-dimensional determinant bound, contraction of the square root probability distance and kernel test give the stated rank deficit. The conditional success mass on $P$ is correctly $qw$. This establishes a constraint on every admissible detector.

### [Theorem 4.2](../paper/main.pdf#page=15) · peak dimension

**Rigor**  The coordinate deletion construction has the correct averaged graph density. Its entrywise upper bound and determinant minimum imply the required mean allocation whenever $k\le qwN/(g+qw)$. Interpolation preserves positivity of both outcomes. The integer deficit argument at $q=1/N$ gives the stated unconditional probability, and the fixed increment regime gives a uniform quadratic lower bound.

**Physics**  PASS. The upper deficit bound follows from the componentwise graph constraint. The random deletion construction preserves the mean graph density, and the coordinatewise determinant bound permits interpolation to the required average success. For $q=1/N$, the conditional mean integer deficit is below $0.008$, giving unconditional probability greater than $0.06$ of requiring at least $N$ dimensions. For $q=7/8$, the increment is $7/128$ and the deficit fraction is below $0.055$. The theorem appropriately leaves the general leading coefficient unresolved.

**Novelty**  PASS. The random deletion ensemble preserves the graph average. The coordinatewise positivity minimum, expectation estimate and interpolation establish the constructive deficit bound. At $q=1/N$ the integer deficit argument forces peak dimension $N$ and the stated unconditional probability. At $q=7/8$ the fixed increment and uniform quadratic order follow. The general leading coefficient remains explicitly unresolved.

**Exposition**  The constructive deletion and coordinatewise interpolation complement the converse rather than assuming that the full residual rank is necessary. The integer deficit bound gives the exact value at $q=1/N$, including the unconditional probability exceeding $0.06$. At $q=7/8$ the text correctly claims an order bound and leaves the leading coefficient open. Dimension and logarithmic qubit storage are distinguished.

### [Definition 4.3](../paper/main.pdf#page=16) · observation resources

**Rigor**  The entangled test input and its system marginal give identical classical history probabilities. The entropy partition, stopping convention and logarithmic resource units are explicit. The definition consistently distinguishes physical retained dimension from the entanglement of its conditional state.

**Physics**  PASS. The survivor error is defined on a normalized entangled test input. Its system marginal gives the same private-history probabilities as $u_A$. Excess dimension, logarithmic storage and conditional entanglement of formation are separately defined. The entropy partition includes the reference and system together, which is essential to the later interpretation.

**Novelty**  PASS. The survivor error is defined on a specified entangled input. The marginal $u_A$ gives the same private history probabilities. The dimension, logarithmic storage and conditional entanglement charges are distinct and consistently normalized.

**Exposition**  The entangled test input and the marginal input $u_A$ are clearly distinguished. The trace norm error is subnormalized, while the resource probabilities use actual private histories. The entanglement partition and base-two logarithmic units are explicit.

### [Lemma 4.4](../paper/main.pdf#page=16) · survivor error identity

**Rigor**  Free evolution decomposes into the surviving state and the extended public successes. Subtraction gives the norm identity, and exact stopping reduces it to the probability deficit. The sum identity remains valid for infinite actual mean because the optimal mean is finite and the deficits are nonnegative.

**Physics**  PASS. The two decompositions of the freely evolved test state give the norm identity directly. Stationarity reduces the exact-reset error to the cumulative probability deficit. The tail-sum argument is valid with infinite actual mean when the optimum is finite. The manuscript correctly limits the interpretation of unnormalized errors for rare successes.

**Novelty**  PASS. Free extension of public successes gives the survivor identity. For exact resets, stationarity and the envelope reduce the error to the cumulative deficit. The finite optimal mean permits the stated subtraction, including infinite actual mean. The conditional accuracy qualification is correct.

**Exposition**  Free extension of public successes gives the first identity for arbitrary instruments. Exact stopping and stationarity then identify the error with the cumulative deficit. Finiteness of the optimal mean is stated where subtraction of the tail sums requires it. The discussion correctly warns against interpreting small unnormalized errors as conditional accuracy at rare successes.

### [Lemma 4.5](../paper/main.pdf#page=17) · positive cross estimate

**Rigor**  The factorization and Hilbert–Schmidt inequality establish the cross norm estimate. The contraction argument applies to stacked subnormalized vectors and to history-dependent continuations. Cauchy–Schwarz justifies summing the componentwise bounds.

**Physics**  PASS. Factoring a positive block operator and applying Hilbert–Schmidt Cauchy–Schwarz proves the cross norm estimate. The direct sum of history-dependent event contractions gives the amplitude estimate without requiring identical continuations across histories. The argument extends to integrated classical records.

**Novelty**  PASS. Both inequalities follow from elementary operator factorization and contraction estimates. The direct-sum argument accommodates history-dependent continuations. These standard estimates are used as proof ingredients without independent novelty claims.

**Exposition**  Both inequalities have short proofs with the relevant normalization visible. Orthogonal stacking permits different physical continuations on different classical histories. The summed cross norm estimate follows from Cauchy–Schwarz and is used consistently later.

### [Theorem 4.6](../paper/main.pdf#page=17) · robust peak dimension

**Rigor**  Projection onto the graph loses at most the endpoint error in squared norm. Both projected outcome bounds follow from the event amplitude estimate. The numerical allowances for the leading and remaining terms are sufficient to obtain the stated $0.23\alpha$ bound. The resulting higher-dimension probability exceeds $1/32$. Withholding third successes verifies the opposite accuracy scale.

**Physics**  PASS. Projection onto the graph loses at most the endpoint trace norm error. The two endpoint errors control the intervening success, and the separate success and failure cross estimates retain the essential square-root leakage term. The uniform estimates on $w$, $g$ and $c_*$ support the stated numerical allowance and probability threshold. The classical policy withholding the third increment supplies the matching order obstruction as $q$ decreases.

**Novelty**  PASS. Projection loss and the separate success and failure amplitude estimates control arbitrary instruments under the stated endpoint errors. The numerical bounds are uniform in the allowed dimensions and parameters. Withholding the third increment gives the claimed opposite accuracy scale. The result concerns subnormalized errors, with the exact-stopping specialization correctly distinguished.

**Exposition**  The proof accounts for projection loss, the change in both success masses and leakage through both failure blocks. The uniform bounds on $w$ and $g$ support the stated numerical tolerance. The resulting probability is unconditional on $u_A$. Withholding the third success supplies the opposite error scale without compromising exact public reset.

### [Definition 5.1](../paper/main.pdf#page=19) · calendar model

**Rigor**  The combined pinching sector preserves precisely the $Q,P$ coherence needed by the lower bounds. Access to the entire idle label permits the alternative Fourier measurement used in the isolated policy. The discrete calendar and fresh dilation are specified consistently.

**Physics**  PASS. The combined $Q\oplus P$ pinching sector preserves the coherence needed by the lower bound. The accessible sector label also permits the choice of Fourier or sector measurement in the isolated policy. This is a specific repeated-interaction model with observable idles. Its physical assumptions are stated explicitly.

**Novelty**  PASS. The idle pinching preserves the essential $Q,P$ coherence and emits the accessible sector record needed by the isolated classical construction. The manuscript correctly restricts its duration conclusions to this specified discrete dynamics.

**Exposition**  The model specifies a discrete random clock, preserves the combined $Q\oplus P$ sector during idles and grants access to every emitted label. These assumptions are carried into the interpretation and the conclusion. The distinction between time zero and positive calendar time with zero collisions is explicit.

### [Proposition 5.2](../paper/main.pdf#page=19) · calendar envelope

**Rigor**  The pinching identities yield the binomial expansion, with the zero-jump map correctly distinguished at time zero. The common minimizing Choi direction proves equality of the coefficient bound. The Fourier measurement preserves paired branches through intermediate idles, and the final sector measurement resolves the two-jump case. The geometric residence calculation gives the stated mean and integrated upper bounds.

**Physics**  PASS. The relations $M^2=M$ and $MK=KM=K$ justify the binomial decomposition, including the separate time-zero convention. The common Choi direction proves optimality of the mixture. The Fourier measurement on intervening idle emissions preserves the paired descriptions, and the final sector measurement recovers the two-jump decision. The geometric residence-time calculation gives the stated mean and integrated upper costs.

**Novelty**  PASS. The common minimizing Choi direction establishes equality for the binomial mixture. The mean and integrated upper costs follow from the residence-time sums. The Fourier measurement on intervening idle labels preserves the paired description, while a final idle label resolves the second-deadline decision. This resolves the causal issue in isolated calendar attainment.

**Exposition**  The pinching identities justify the binomial expansion, and the common Choi direction justifies equality of the optimized coefficient with the mixture. The Fourier measurement on intervening idle labels and the final sector measurement resolve the causal choice in the isolated policy. The expected residence time and the two integrated upper costs have the correct factor $1/a$.

### [Lemma 5.3](../paper/main.pdf#page=21) · frozen history bound

**Rigor**  Including intervening successes among the frozen histories makes the aggregate accounting valid. Pinching eliminates the idle contribution to the change, giving the bound $\epsilon_k+2aL$. The graph projection commutes with sector pinching. After projection only a single jump from $B$ contributes to the free cross block. The endpoint comparison and separate positivity bounds establish the inequality for arbitrary causal continuations.

**Physics**  PASS. Applying the pinching to the aggregate frozen state removes the idle contribution to its change. Each active step contributes trace norm at most twice its jump probability times the active mass. Including intervening successes and extending them freely makes the common final comparison valid. After projection, only a single jump from the graph contributes the relevant free cross block. The proof correctly bounds both selected outcomes without assuming that the detector observes a classical collision count.

**Novelty**  PASS. The pinched aggregate changes by at most $2a$ times active mass per step, including history-dependent freezing and intervening successes. The projection removes the competing sector and leaves exactly the single-jump graph contribution to the free cross block. The endpoint comparison applies to coherent clock processing without requiring intermediate accuracy.

**Exposition**  The exposition explains why separate marginal storage bounds would be insufficient. Including intervening successes in the frozen aggregate preserves the comparison with the initial survivors. Pinching controls the change by $2aL$, and the projection removes the opposing $X$ contribution. Exactly one subsequent collision from the projected graph supplies the relevant cross block. The endpoint estimates require no intermediate accuracy assumption or physical clock measurement.

### [Lemma 5.4](../paper/main.pdf#page=22) · calendar window

**Rigor**  The lower bound on $b_2(k)$ follows from the logarithmic estimate and monotonicity of $u^2\exp(-u)$ on the specified interval. The increment ratio is bounded by $30/12+7/8+(13+1/24)/24<3.92$. The stated uniform bounds on $c_*$, $w/c_*$ and $y_0$ also hold.

**Physics**  PASS. The binomial ratios, exponential lower bound and monotonicity of the two-jump probability give the stated uniform estimates. In particular the lower bound on $B_k$ exceeds $10^{-5}$ even at the conservative endpoint. The bounds on $c_*$ and $w/c_*$ follow from the full allowed dimension range. The estimate on $y_0$ accounts for the variable continuation length.

**Novelty**  PASS. The binomial ratios, lower bound on $B_k$, decreasing second-count probability and numerical increment estimate hold uniformly in the stated range. The bounds on $c_*$, $w/c_*$ and $y_0$ have sufficient numerical margin.

**Exposition**  The binomial identities and monotonicity of $b_2$ in the chosen window justify the increment estimate. The lower bound on $B_k$, the estimates for $c_*$ and $w/c_*$, and the bound on $y_0$ are uniform under the stated hypotheses. The text explains the purpose of the window before using its constants.

### [Theorem 5.5](../paper/main.pdf#page=23) · persistent quadratic storage

**Rigor**  The freezing rule detects the first violation on each history. The numerical error budget yields the claimed $0.79B_k$ estimate. The entropy tail estimate follows from the bound on Schmidt eigenvalues beyond the first $R_0$ coordinates. The measurable near-minimizing ensemble argument is adequate in finite dimensions. The projection estimate then charges omitted graph mass to either discarded Schmidt weight or nonviolating histories, yielding the claimed joint probability.

**Physics**  PASS. Freezing at the first violation tests uninterrupted storage on the same runs. The endpoint and projection errors give the stated bound below $0.79B_k$. Schmidt truncation bounds the omitted mass through the entropy of the actual conditional memory state. The measurable near-minimizing ensemble argument is sufficient in finite dimensions. The resulting probability estimate has positive slack above $10^{-7}$. Neither the analytical refinement nor the graph projection is charged as physical memory.

**Novelty**  PASS. Freezing at the first joint violation addresses uninterrupted storage on individual runs. The measurable near-minimizing ensemble and Schmidt-coordinate truncation bound omitted mass using the actual conditional entanglement of formation. The graph projection estimate and endpoint constants yield the claimed positive unconditional probability without charging a hypothetical purification.

**Exposition**  The first-violation rule establishes a joint event throughout the indicated interval. The entropy truncation uses the actual conditional memory state, and the measurable near-minimizing ensemble argument addresses the continuum of private histories. The omitted mass estimate and the graph projection bound leave sufficient numerical margin for the stated probability. The surrounding text identifies the possibility of a single-cut interval after rounding.

### [Theorem 5.6](../paper/main.pdf#page=24) · integrated storage

**Rigor**  Averaging over at least $1/(2a)$ possible starting cuts gives an accurate pair for the stated error allowance. Integer rounding preserves an interval containing a positive absolute multiple of $1/a$ cuts. The dimension and entropy ratios have positive uniform lower bounds over the specified dimensions. Nonnegative summation justifies the integrated estimates, and the simultaneous policy supplies the matching upper orders.

**Physics**  PASS. The averaging argument over possible starting observations supplies a deterministic interval for each admissible detector. The proposed $\eta$ is small enough to obtain both endpoint bounds. Integer rounding preserves a positive constant times $1/a$ cuts for sufficiently small $a$. The dimension and logarithmic ratios have uniform positive lower bounds for $d\ge131072$. Nonnegative cost sums justify monotone convergence, and no interchange of the dimension and collision-probability limits is required. The simultaneous policy supplies the matching upper orders.

**Novelty**  PASS. Averaging the accumulated error selects an accurate deterministic endpoint pair for each detector. The interval length and resource ratios have positive uniform lower bounds for sufficiently small $a$. Nonnegative summation justifies the integrated estimates, and the explicit simultaneous policy supplies matching upper orders. No joint limiting interchange is needed.

**Exposition**  The averaging argument selects a deterministic interval for each detector. The stated allowance $\eta=10^{-26}$ is sufficient for the required pair of endpoint bounds. The dimension and logarithmic ratios have positive uniform lower bounds over the stated family. Summing nonnegative charges justifies the expectations without exchanging the dimension and clock limits. The asymptotic interpretation and integer rounding are appropriately qualified.

### [Theorem 6.1](../paper/main.pdf#page=26) · persistent linear storage

**Rigor**  The compression removes at most $9r_{\mathrm{lin}}$ directions, including the idle $P$ columns and the tagged dephased output. The replacement eigenvalue bound leaves the claimed signed cross trace. The compressed failure contribution is bounded using its small $Q$ mass and the jumping contribution to $P$. The remaining $X$ term is controlled by $tv$. The constants suffice for the stated probability.

**Physics**  PASS. The history-dependent compression removes at most $9r_{\mathrm{lin}}$ directions, accounting for the idle columns, bit dephasing and four-dimensional tag. The uniform replacement eigenvalue estimate leaves the required negative cross trace. The contribution from $X$ is bounded by its frozen mass times the jumping probability. Removing the idle $P$ columns also bounds the compressed failure mass by $t$, which establishes the weaker accuracy requirement. The probability and interval estimates follow with the stated constants.

**Novelty**  PASS. The component-dependent compression removes at most $9r_{\mathrm{lin}}$ directions. The replacement eigenvalue bound preserves a definite cross contribution. Removing the idle failure columns supplies the additional factor $t$ needed for the weaker accuracy assumption. The proof accommodates arbitrary positive decompositions induced by the detector.

**Exposition**  The alternative compression argument is motivated by the loss in the square root error estimate. Removing at most $9r_{\mathrm{lin}}$ directions and using the replacement eigenvalue bound leaves the claimed signed contribution. The compressed failure mass in $P$ is controlled by the probability of a collision. The different endpoint tolerance and interval length are clearly distinguished from the quadratic theorem.

### [Theorem 6.2](../paper/main.pdf#page=27) · two observation sharpness

**Rigor**  The paired graph and $P$ ensemble has the required average and reference support of dimension at most two, which permits purification in dimension $2d$ throughout the specified cuts. The prescribed failure block is positive on the support of $C_v$, and its complement has sufficient diagonal mass. The returning preparation can supply the additional failure completing the stationary output, with $\ell<t^2$. Common thinning restores the same public coefficient on other initial sectors. Four fresh jumps give almost sure exact completion. The two constructions establish the claimed accuracy powers with the stated restrictions on prior storage.

**Physics**  PASS. Pairing the graph and $P$ contributions under a product-basis index restricts the reference support to at most two dimensions. This permits a purification of dimension at most $2d$ throughout the specified cuts. The proposed failure block is positive on the support of $C_v$, and its complement remains positive under the stated inequality involving the idle $P$ mass. The returning preparation suffices to complete the excess failure to stationary proportions. Common thinning on the other initial sectors preserves the public reset law. Waiting for four independent fresh jumps gives almost sure exact completion. The comparison establishes the powers of $t$ with the stated unrestricted storage before the first observation and leaves threshold constants open.

**Novelty**  PASS. Pairing the graph and existing failure mass restricts each reference support to dimension at most two. The terminal failure block is positive on the occupied support, the available returning preparation covers the additional stationary failure, and common thinning restores the public law across initial sectors. Waiting for four fresh jumps supplies almost sure exact completion. The unrestricted storage before $k$ and the terminal cut of the $2d$ bound are explicit. The constructions establish order sharpness in $t$ while leaving optimal constants open.

**Exposition**  The common classical index for the graph and $P$ components restricts reference support to dimension two, which explains the $2d$ purification bound. The terminal failure block is positive on the occupied support of $C_v$, and the available returning preparation covers the additional stationary failure mass. Thinning the other sectors restores the common public law. Four fresh collisions give almost sure exact completion. The manuscript correctly restricts the storage bound to cuts $k$ through $k+H-1$, allows unrestricted earlier storage and claims sharp powers of $t$ without claiming optimal constants.

## Section, figure and alignment decisions

These checks concern the version of each component at its last review. The final manuscript panel saw the combined text. Optional editorial suggestions do not constitute outstanding revisions.

### Abstract · PASS

The abstract moves clearly from the physical task of certifying reset to the distinction between optimizing one deadline and attaining all optima with a single detector. The transition to random collision times gives the storage-duration result a concrete motivation. The transmitting-sector input and the positive-probability qualification appropriately delimit that result. The supplied packet contains no theorem statements or proofs against which to verify the quantitative claims independently.

### Alignment · PASS

Both outstanding objections are resolved. The transition from The coherent cost of compatible deadlines to Persistent storage under a random collision clock now distinguishes the geometric waiting time of the clock-reading policy from the lower bound required for detectors processing labels coherently. The transition to Accuracy and memory between nearby observations identifies the construction needed to establish sharpness, and the opening explains the square-root projection loss and the alternative linear bound. All six section boundaries advance the argument without rhetorical questions. The blind reader's account agrees with the results and their interpretation. The discussion preserves the accuracy hypotheses, the input and idle dynamics governing duration, and the distinction between exact public resets and subnormalized survivor errors. All central claims and decisive supporting estimates remain in the main text. The 30-page allocation is appropriate, including the longer argument establishing uninterrupted storage on individual runs.

### Conclusion · PASS

The revision resolves the prior objection. The third paragraph now distinguishes the constraint imposed by positivity from the rank dependence supplied by the exchange graph estimate and explains why pooling cannot eliminate the memory cost. The discussion returns to the opening physical problem, distinguishes dimension from qubit storage, and uses the $2d$ construction to delimit what accuracy of order $t^2$ implies. The final paragraph identifies the information supplied by idle emissions and leaves the modified dynamics explicitly unresolved.

### Figure 1 · PASS

The timelines share the transmission $A\to Y$ and advance from left to right. At collision two the upper arrow points away from the timeline to indicate release, while the lower arrow points into the timeline to indicate pairing. The aligned dashed cuts distinguish the retained quantum purification from the classical pair index. The signed arcs depict cancellation within each pair. At collision three the upper label gives the additional success and the lower label gives the cumulative success. Only the upper timeline continues to four. All labels are legible and uncropped. The caption accurately identifies the replacement mass that enables classical pairing and explains why the simultaneous policy has already relinquished it.

### Figure 2 · PASS

The revised $H_2$ label clears the shaded boundary. All labels, markers and brackets are legible and fully visible. The crosses identify distinct first violations, and the diamond marks the violation-free history at $k+L$. Each bracket begins at its selected cut and ends at $k+H$, with the correct continuation length and single-collision probability. There are no directional arrows. The caption correctly distinguishes analytical freezing from detector measurement and identifies the sole contribution to the projected free cross block.

### Introduction · PASS

The introduction connects the physical problem of certifying equilibrium to the distinction between separate and simultaneous deadlines. The early statement of the quadratic separation gives the subsequent comparison with prior work a clear purpose. The strongest transition runs from the classical pairing to the positivity constraint on private contributions. It explains why attaining the second optimum changes the storage problem at the third collision. The earlier objections are resolved. The qubit calculation uses distinct notation and its partial-transpose expectation is correct. The calendar discussion distinguishes geometric waiting times from storage on surviving runs and explains the role of the accuracy constants. No material mathematical gap or rhetorical question remains.

### Math 1 · PASS

The section moves coherently from certification on entangled inputs to the stationary Choi bound, its simultaneous attainment and the freedom left by private records. The strongest transition is the observation that a later Choi inequality cannot recover information lost by an earlier measurement. It motivates retaining a purification before the construction appears. The proofs correctly use stationarity, faithfulness and absence of feedback. The occupied support argument covers nonminimal dilations, the tail estimate handles exact finite-time replacement, and monotone convergence justifies the extended mean. The refinement argument preserves the distinction between accessible records and hidden mathematical components. No material mathematical gap or rhetorical question remains.

### Math 2 · PASS

The section carries the decomposition problem through a coherent sequence of constructions. The discussion before Lemma 3.1 motivates the exchange and the projection estimate, and the following rank witness explains why the channel must expose the discrepancy. The sector description gives the physical roles before the coefficients. The proof of Proposition 3.3 correctly combines the overlapping subtractions on $P$ and verifies the classical policies across both parameter ranges. The cancellation signs, available replacement mass and averaged failure in Theorem 3.4 are consistent. The closing passage clearly distinguishes the exclusion of this particular pairing from the lower bound still needed for arbitrary decompositions. No material mathematical gap or rhetorical question remains.

### Math 3 · PASS

Both prior objections are resolved. The opening now states the exact deadline hypotheses and aggregate support restriction before deriving the constraint on private outcomes. The proof of Theorem 4.6 establishes $w>1/1088$ uniformly for $m\ge16$, which gives $wg>1/8704$ and justifies the numerical error budget. The transitions from positivity to the kernel test, from the exact converse to coordinate deletion, and from projection loss to the finite-accuracy bound are mathematically sound. The closing distinction between peak storage and uninterrupted storage prepares the calendar argument well.

### Math 4 · PASS

The section has a coherent progression from geometric residence times to uninterrupted storage on individual runs and then to integrated costs. The distinction between observable clock labels and histories selected only for analysis motivates Lemma 5.3 effectively. Both earlier objections are resolved. The restriction on $L$ now precedes the use of the lower bound on $y_0$, and the closing paragraph distinguishes sufficient endpoint accuracy from unresolved necessity. The numerical estimates, uniformity in dimension, integer rounding and use of monotone convergence are consistent. No material proof gap or rhetorical question remains.

### Math 5 · PASS

The section flows well from the square-root loss in the projection argument to the linear converse and then to the constructions testing both accuracy scales. The distinction between compressing the output in the proof and performing an operation in the detector is especially useful. The rank count, replacement estimate, positivity argument on the occupied support, returning preparation and common thinning support the stated conclusions. The two guaranteed intervals and the limits of the sharpness claim are explicit. No material gap or rhetorical question remains.
