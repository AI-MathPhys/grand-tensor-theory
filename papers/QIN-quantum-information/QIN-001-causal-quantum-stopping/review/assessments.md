# Scientific assessments · GTT-QIN-001 v3

The four reviews cover the same scientific text, including the appendix, figure source and bibliography. The disclosure page was outside the scientific review. Each reviewer worked in a separate session. The reviewers did not independently retrieve the literature or run a proof assistant.

## Astra · proof review · PASS

All ten claims withstand mathematical scrutiny. The simultaneous memory obstruction, classical isolated constructions, robustness estimates, both measurement witnesses and infinite spectral construction are sound. No material correction is required.

**Target**  The stationary distribution is (2/5,3/5). Row domination gives 1/4, while column minima give unrestricted weight 1/2 with normalized output (1/5,4/5).

**Causal envelope**  Stationarity propagates previous successes. Choi domination gives the eigenvalue formula, and the purification isometry realizes successive increments. Maximal subtraction leaves rank at most d²−1. Geometric decay along multiples of a positive deadline establishes finite mean and the stopping equivalence.

**Survivor tree**  Measurable density limits and Kraus refinements establish necessity. The transposed pseudoinverse construction integrates to the occupied support projection. Routing its complement to success normalizes the instrument. Consistent kernels implement the infinite law directly.

**Exchange graph**  The diagonal Choi blocks give the required channel and uniform dephasing. The flip-exchange involution bounds marginal discrepancy by 4√γ. Contractivity and the triangle inequality yield 2δ+4√γ, including spectators.

**Finite exchange envelope**  The sector maps are completely positive and stationary balance gives the claimed preparation bound. Returning T0 mass supplies F2 and F3 since 0.15 exceeds both required relative thresholds. The independent signs reproduce the ensemble and cancel each paired cross block. Pairing capacity and positive failure extraction hold. Sector Q fixes the optima and fourth-step replacement follows.

**Quadratic storage**  Projection changes continuation amplitudes by at most √o. Restricting refinement to finitely many small dimensions handles unbounded complementary histories measurably. Dephasing doubles rank at most, giving trace norm at least one. The enlarged tolerance 8.75e-10 yields approximately 0.364852, sufficient for probability above 1/32.

**Peak**  The determinant gives squared root discrepancy at most 2s/g. Two contractions yield the clipped deficit bound 8h/g, which implies the peak bound. Coordinate deletion preserves the ensemble mean. The determinant endpoints bracket the required mean, permitting constructive interpolation. The numerical example is correct.

**Small**  Only this corollary changes q to 1/N. The revised preparation bound 0.08 suffices for F2 and subsequent success extraction. Pairing remains feasible. The deficit 8w/g is below one, forcing peak N by integrality.

**Observable**  Both ideal scores equal 1/512. Exterior contributions cannot evade either penalty. The terminal contrast on T0 is 5x/(4t0), and forgetting decision three correctly recovers d2. Both scores imply b above 0.0608 and budget below 0.0000618. The weighted coefficient is below 13.28, giving projected small-register fraction below 0.641² and the claimed probability.

**Dominant**  Simple extrema guarantee positive interior limiting blocks. Pair blocks become positive, and Schur lifting preserves each four-direction support. Continued differences converge to strictly positive weighted identities on those supports and vanish outside them. Finitely many pairs permit one common starting cut. Retaining each label indefinitely gives compatible positive continuations and the exact pooled increments.

### Optional suggestions

- Give the conservative population calibration tolerance as 5e-7/20002 before rounding to approximately 2.5e-11.

## Claude · proof review · PASS

I rederived each claim by hand from the text and found no material error. The channel balance, causal extraction, classical cancellation, quadratic lower bound, clipped-mean estimate, endpoint variant, both scores and the infinite spectral construction all hold with the stated constants. Cited external results were not checked against their sources; the arguments needed here are proved in the text.

**Target**  Stationary law (2/5,3/5) is correct. The binding ratio is (1/10)/(2/5)=1/4. Column minima sum to 1/2 and normalize to (1/5,4/5), which is not stationary.

**Causal envelope**  Free evolution of earlier successes gives the upper bound. The residual recursion follows from KD=D, and equal Gram matrices give the support isometry. Maximality makes nonzero residuals singular, so width is at most d^2-1. The geometric bound proves finite mean.

**Survivor tree**  Refinement gives the node equality and rank bound. Conversely, the transposed pseudoinverse blocks sum to the support projection, so the instrument normalizes. Martingale densities supply measurability, and a consistent infinite tree needs no limit exchange.

**Exchange graph**  The graph range is exactly the +1 eigenspace of flip plus exchange. Off-diagonal blocks give 4 sqrt(gamma), and marginalization uses delta twice, yielding 2 delta + 4 sqrt(gamma), including with a spectator.

**Finite exchange envelope**  Sector masses sum to one and theta_0 balances exactly, with t_0 theta_0 at least 0.15 omega. T_0 extraction works because 0.15 exceeds both 1.001/16 and 1.001/8. Sector Q gives matching upper bounds. Paired cancellation needs g at most 1296 lambda_F^2 x: about 0.1259 against 0.1309. K^4=D holds on every sector.

**Quadratic storage**  The amplitude triangle inequality validly controls projection onto B with the continuation fixed. At tolerance 8.75e-10 the bound recomputes to 0.364852. Rank at most N against uniform rank 2N gives distance at least 1, so probability exceeds 0.054, above 1/32. Unbounded registers fall in the complementary event and need no decomposition.

**Peak**  The determinant inequality gives squared root-distance at most 2s/g. Two contractions double the distance, giving deficit at most 8s/g, with mean s at most h. This bounds the clipped mean, and a peak cap then implies the peak bound. For the construction, the mean lower endpoint is at most h/(8N) exactly when gk is at most h(N-k), so interpolation is feasible. The 969 to 1018 example is correct.

**Small**  Only q changes, with dependent quantities recomputed. The largest subtraction 29/32 leaves at least 0.08 omega, enough for F_2 and for the success alpha q omega. The pairing condition qg at most 1134 lambda_F^2 x holds easily. The saving is at most 8w/g, below 1, so integrality forces N.

**Observable**  Both ideal scores equal 1/512. The contrasts are 1/8 from B, -1/8 from X and 5x/(4t_0) from T_0, giving the common bound. Constants recompute: b above 0.0608, budget below 0.0000618, factor about 13.22, total below 0.641, probability about 0.0358. Attempts to cheat with X partners cost at least 510 times their mass, and low-rank splitting raises successful P mass far beyond the 1e-6 margin.

**Dominant**  Interior blocks are strictly positive by affinity in the eigenvalue. Pair weights 1/(d-3) and the Schur complement reconstruct C_i, with each summand on four fixed reference directions, so rank is at most 4d. Continued differences converge to positive multiples of (1-rho)I/d on exactly that support, so one starting time covers all pairs and later cuts. The differences sum to the required success, giving a consistent infinite tree. I found no failure of block positivity.

### Optional suggestions

- In the observable proof, note that the 13.28 factor decreases in h, so the lower endpoint is the worst case.
- In the spectral proof, say explicitly that the cross blocks of each labelled summand tend to zero because B_i does.
- Reduce reuse of b, B and D for different objects.

## Astra · physics, literature and exposition · PASS

The quadratic separation is mathematically supported, including private classical refinements, approximate survivor bounds and the reference-free witness. The spectral appendix establishes a consistent infinite realization. The principal reviewer risks are the large construction dimensions, demanding measurement precision and limited accessibility of the cited prior simultaneous-optimality result. The paper acknowledges these limitations or supplies self-contained proofs.

**Abstract**  Accurately summarizes the separation, register savings and trusted measurement witness. The distinction between isolated and simultaneous deadlines is clear.

**Introduction**  Motivates the physical problem and explains why pooled Choi rank is insufficient. The detailed mechanism prepares readers for the construction, although some background recurs later.

**Reset**  The prescribed replacement, reference preservation and public stopping law are consistent. The purification recursion respects emission chronology, and the convergence and mean-time arguments hold.

**Tree**  Measurable Kraus refinement and the explicit support-isometry completion justify both directions. Infinite realization requires a consistent tree, correctly distinguished from unrelated finite-horizon solutions.

**Construction**  The sector maps are completely positive, stationary compensation remains positive, and the four-step reset follows. Independent signs correctly reproduce the ensemble and preserve branchwise cancellation. The returning preparation supplies the required classical selections.

**Stability**  Projection errors are controlled using the unchanged continuation. The subprobability normalization, graph leakage, rank doubling and numerical margins support the unconditional probability bound.

**Peak**  The determinant and contraction arguments establish the clipped deficit bound. Coordinate deletion permits positive interpolated continuations. The exact N endpoint explicitly changes q to 1/N, modifies the returning-sector selection and restores the original parameter afterward.

**Measurement**  Both protocols are operational. The terminal experiment continues through collision three after earlier stopping, then measures once. Runs stopping at three contribute only to the earlier contrast. The score bounds and precision caveats are consistent.

**Discussion**  Clearly separates peak cost, duration, experimental limitations and unresolved register savings. The spectral result is appropriately qualified.

**Figures**  The first diagram explains cancellation and stationary depletion. The second correctly distinguishes block traces from cross-block norms. The table resolves terminal-record weighting.

**Physics**  The reference serves as a mathematical purification in the witness. No detector action requires reference access or system feedback. The certified resource is retained coherent dimension under trusted dynamics.

**Novelty**  Relative to the stated citations, the contribution is the quadratic obstruction across all compatible detector strategies, together with quantitative savings and observable witnesses. Broader priority remains unverified.

**Spectral appendix**  Interior positivity and vanishing off-diagonal blocks ensure eventual pair positivity. The Schur lift preserves four-direction support. Even singular extreme blocks yield strictly positive limiting continuation differences through the weighted identity term. Finite pair count gives a common onset, and retaining each label indefinitely supplies compatible successive survivors without exchanging limits and minima.

### Optional suggestions

- Add a compact table of sector transitions before the construction theorem to reduce the burden of tracking the seven sectors.
- State the minimum example dimension in the abstract to clarify the asymptotic scope immediately.
- In the appendix, display the smallest limiting continuation eigenvalue on the four retained reference directions to make the positivity margin explicit.

## Claude · physics, literature and exposition · PASS

I rederived the main balance identities, positivity bounds, numerical margins and appendix argument from the text and found no material error. The core result is a sound separation: every isolated deadline is classical, while attaining the second and third optima together forces memory of order d squared. Remaining risks concern presentation, robustness and reliance on an unpublished source.

**Abstract**  Accurate. It limits the classical claim to single deadlines, and the trusted channel and precision requirement are stated.

**Introduction**  Clear motivation and mechanism. It is dense before the first theorem, but the vanishing-increment variant is correctly separated.

**Reset**  The certificate, cut convention and faithful test are operational. The envelope proof is self-contained, and the two-state example is numerically correct.

**Tree**  Node equality, rank bound and measurable completion are consistent. The text rightly requires one consistent tree rather than separate finite-horizon trees.

**Construction**  Stationarity, positivity of the compensating preparation, the fourth-collision identity, F_2, F_3 and the pairing inequality all check. The cancellation holds for each ensemble member.

**Stability**  The exchange lemma constants are correct. The projected-history argument uses full masses properly, and the 0.364852 estimate and 1/32 probability follow.

**Peak**  The missing-direction bound and the coordinate-deletion detector are both valid. The example 969 to 1018 is correct. The corollary recomputes positivity and pairing for q equal to 1/N and does not transfer its exact-N conclusion to the original model.

**Measurement**  The chronology is operational. The detector gets no advance test information, the terminal reading follows decision three, and absence of feedback justifies forgetting that decision in d_2. The ideal scores, common bound and error coefficients check.

**Discussion**  Balanced on trust, precision and duration of storage. The 4d sentence omits unitality, but the theorem states it, so this is a wording matter.

**Figures**  Figure 1 correctly contrasts reserved and released stationary mass. Figure 2 correctly shows vanishing failure cross blocks at exact optimality and warns that perturbations may restore them. The table matches the score definitions.

**Physics**  Exchange symmetry is correctly attributed to the joint test state, not to an operation on the reference. The cost reflects early certification under complete emission access. Waiting for collision four needs no quantum memory.

**Novelty**  As presented, simultaneous attainment and the upper bound are credited to earlier work, as are network realization and fixed-strategy memory criteria. The new content is the lower bound over all strategies, the saving bounds and the reference-free witness. Sources were not independently checked. The unpublished monograph is a referee risk, mitigated by the included proof.

**Spectral appendix**  I tried to break three steps. Block positivity: interior reference blocks are strictly positive by affinity, the pair blocks sum exactly to D_i, and the Schur remainder is positive, so each summand has rank at most 4d. Continuation: the difference is supported on the same four reference directions and tends to a strictly positive operator proportional to 1 minus rho. Infinite construction: finitely many fixed labels allow one starting cut, and the successes sum to the required scalar increment. No gap found. The onset is properly called channel dependent.

### Optional suggestions

- In the Discussion, say unital and d at least 5 when quoting the 4d result, matching the appendix theorem.
- Mention the late-compression appendix in the Introduction and give one simple channel satisfying its hypotheses.
- Reduce overloaded symbols: D, D', D_i and d_i; S as system, exchange and survival; P as sector and transition matrix.
- State early that the very tight tolerances make the witness a proof of principle.
