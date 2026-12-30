# Minimal representations of interaction histories

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-001** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review Research* | 06 of 12 · Response and memory studies | 12–24+ person-weeks |

**Research programme** · Response equivalence and prediction

## Scope

Determine which statistics of an interaction history preserve every response in a specified family. Find the extra information required when another interaction can follow the first measurement.

## Proposed abstract

Two schedules can give the same yield for every saturating detector and disagree as soon as a detector remembers its previous state. We seek an explicit minimal summary for a family of finite-state detectors that includes saturation and recovery. The main question is how many distinguishable summaries remain when the observer can append a controlled sequence. We will relate this count to worst-case prediction error and exhibit the first detector class for which the scalar rank spectrum loses information.

## Research plan

Start with histories over a finite alphabet, a length bound $N$ and a common nonzero contact budget. For normalized readouts $f$ in a class $\mathcal R$, use $d(X,Y)=\sup_f|\mathbb E_X f-\mathbb E_Y f|$. The reference result in the curvature manuscript identifies this distance for separable concave yields using capacity probes $\min(c,k)$. Next give each recipient a counter capped at $K$ that recovers by one unit at specified gap symbols. Fix whether the observer sees a total reward, a terminal state or both.

- [ ] Reconstruct the scalar result by expanding a concave yield in capacity probes. Verify the normalization for random budgets and give an example where changing the denominator changes the equivalence classes.
- [ ] Enumerate short schedules for the recovering counter. Identify a pair with equal multiplicity spectra and different responses. Compare knowledge of the aggregate with knowledge of the labelled recipient states.
- [ ] For each allowed suffix $w$, add the test $h\mapsto f(hw)$. Refine classes until extensions preserve equivalence. Prove minimality by constructing a distinguishing suffix for each proposed merger of deterministic states.
- [ ] Treat randomized histories separately. Bound the dimension of the span of response vectors and compare it with the number of deterministic classes. Check whether a smaller stochastic realization can reproduce the same tests.
- [ ] Derive upper and lower bounds on the number of summaries at error $\varepsilon$ and quantify error accumulation through repeated updates. Release an exhaustive small-alphabet checker and the separating schedules.

## What would justify a separate paper?

Submit a classification or sharp complexity bound for a detector family beyond separable concavity. Compare explicitly with weighted automata, predictive state representations and classical minimization. If the result follows directly from those methods, publish the counterexample as a benchmark for GTT-OPR-003.

## Arithmetic example for minimal histories

Represent a history by a factorization of an integer and let a detector read only the product. Sum the signed coefficients of **all** factorizations at that product before comparing two histories. Then allow a continuation that selects a specific factor or a fixed shift. Construct the smallest example where the product preserves the terminal response but loses the conditional response. Compute both predictive ranks and state which extra label restores sufficiency.

Use the finite cylinder and endpoint fusion arguments in the arithmetic draft (`sec:gran-cylinder`, `thm:affend-endpoint-fusion`). The [shifted-prime project](../../ANT-analytic-number-theory/ANT-002-reciprocal-mobius-sums/) supplies the concrete relation $pq+2=ab$. The OPR result concerns the minimal record for a declared set of continuations and needs no assumption on prime distribution.

## Related papers

Use [GTT-OPR-003](../OPR-003-noncommutative-response/) for ordered quantum channels, [GTT-QIN-005](../../QIN-quantum-information/QIN-005-sequential-quantum-memory/) for physical memory costs and [GTT-MEM-002](../../MEM-collective-memory/MEM-002-decision-memory/) for the loss incurred by a decision rule.

[GTT-OPR-006](../OPR-006-predictive-state-limits/) varies the prediction horizon as microscopic mixing accelerates. [GTT-OPR-008](../OPR-008-predictive-calibration/) asks how noisy calibration affects the predictions of a fixed representation.

## Source passages

- [A curvature principle governs spreading in temporal networks](https://github.com/AI-MathPhys/temporal-network-curvature/blob/815f9e679f64daac58aefb418f7fe81b208ecc57/manuscript/Temporal_Network_Curvature_manuscript.pdf) · Complete response representation and exact sensitivity, plus the capacity-regret proposition.
- [Collective emergence V3 · Invariants of the factorized reference](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1184-L1204)
- [Research Note 42 · Part XVI · Contextual predictions and switching](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L9111-L9129)
