# Observation Renormalization and the Identifiability of Temporal Memory

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-007** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Bernoulli* | 02 of 07 · Temporal studies | 8–16 person-weeks |

**Research programme** · Observation and inverse problems

## Scope

Find which native correlations of a stationary marked sequence can be recovered when only adjacent retained marks are tabulated at several known detection probabilities. Distinguish exact ambiguity from sampling noise.

## Proposed abstract

A missed event changes which marks appear as neighbors. Independent thinning therefore mixes native lag distributions with geometric weights. We will characterize the ambiguity left by finitely many such mixtures and quantify when structural assumptions or nearly complete coverage permit stable reconstruction. A constructive lower bound will require genuine stationary processes with the same observed tables.

## Research plan

Write $J_\ell$ for the joint law of marks $\ell$ native events apart. For retention $p$, the population table is $J^{(p)}=p\sum_{\ell\geq1}(1-p)^{\ell-1}J_\ell$. Fix whether the observation consists of these tables, the original retained sequences or shared timestamps. The main inverse problem uses only the tables.

- [ ] Derive the exact finite-record expectation of pair counts with heterogeneous independent retention. Separate the ratio of expected counts from the expected normalized table. Track end effects, records with fewer than two retained events and censoring.
- [ ] Recover the stationary formula and the first-order Markov resolvent. Invert it on positive marginal support with known $p$. Measure instability as coverage falls. Show exactly where memory beyond one mark invalidates this inversion.
- [ ] Audit the following candidate counterexample for any finite panel $0<p_i<1$. Expand $\prod_i(z-(1-p_i))=\sum_{\ell=1}^{m+1}c_\ell z^{\ell-1}$. Draw independent blocks of lengths $m+2$ and $m+3$ with equal probabilities. Within a length-$L$ block draw signs with mass $2^{-L}(1+\delta\sum_\ell c_\ell x_1x_{1+\ell})$ for $\delta\sum_\ell|c_\ell|<1$. Use a length-biased initial block and a uniform position.
- [ ] Prove stationarity and mixing using the finite block chain. Verify the lag correlations $\delta c_\ell/\mathbb E L$ and the zero cross-block contribution. Compare with fair independent signs at each $p_i$ and check that the native lag-one laws differ. Do not infer equality of longer observed words.
- [ ] Derive an identified interval for a native contrast using a lag-tail constraint. Pair an interpolation or constrained estimator with a realizable lower bound. Compare designs near $p=1$ under a fixed recording budget, including dependence when coverages share a trajectory.
- [ ] Release rational block enumerations, exact finite-window counts and confidence-coverage simulations. Use correlated outages and merged time bins as model violations.

## Scope and non-overlap

[GTT-REN-003](../../REN-renewal-dynamics/REN-003-reversible-lumpability/) observes a reversible chain at a fixed time step. Here missing observations randomize the event lag. [GTT-OPR-004](../OPR-004-shared-event-identification/) changes physical events through interventions. Here the deletion acts on the log alone. The basic geometric identity and the finite two-excursion diagnostic are inherited benchmarks.

## What would justify a separate paper?

Require an identification boundary with realizable stationary alternatives and a matching positive reconstruction result in a declared class. Check existing thinning, inverse sampling and missing-data theory. A formal perturbation of unrelated lag tables alone cannot establish process-level non-identifiability.

## Related papers

[GTT-REN-001](../../REN-renewal-dynamics/REN-001-two-gap-renewal/) supplies a passive renewal diagnostic. [GTT-REN-010](../../REN-renewal-dynamics/REN-010-post-event-survival/) requires an explicit observation error budget. [GTT-MEM-006](../../MEM-collective-memory/MEM-006-local-temporal-prediction/) considers inference from entire local histories.

[GTT-OPR-009](../OPR-009-record-orientation/) compares external timing with observations triggered by the process itself. [GTT-QIN-006](../../QIN-quantum-information/QIN-006-hidden-renewal-instruments/) studies a detector that merges or misses quantum renewal branches.

## Cross-project validation

When comparing with [GTT-REN-010](../../REN-renewal-dynamics/REN-010-post-event-survival/) and [GTT-OPR-008](../OPR-008-predictive-calibration/), separate changes to the log (retention, censoring and labels) from changes to the physical post-event intensity. Keep the complete trace as a control; report the observation window and missing-record mechanism.

## Source passages

- `Observation_Renormalization_Theorems.tex`, lines 28–112 and 144–183, `thm:finite`, `thm:stationary` and `eq:generating`.
- `observation_predictive_universality.tex`, lines 112–320, `cor:resolvent` and `thm:renewal-bracket`. The block construction above is a proposed extension to the single-level proof.
