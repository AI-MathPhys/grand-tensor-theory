# Synchronization Laws for Overlapping Renewal Processes

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-009** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Probability Theory and Related Fields* | 05 of 07 · Temporal studies | 20–40+ person-weeks |

**Research programme** · Shared resets and phase dynamics

## Scope

Determine the frequency of shared resets when renewal clocks share participants. Focus on the four-cycle, where a single edge can fire or two opposite edges can fire in the same cycle. Measure coincidence within a cycle separately from exact simultaneity in physical time.

## Proposed abstract

Private events diffuse relative clock phases, while shared events concentrate the phase distribution on lower-dimensional sets. We will test whether the frequency of a shared edge and the frequency of a specified pair of disjoint shared edges obey different asymptotic laws for every fixed positive sharing ratio. The aim is a local limit theorem that identifies both leading constants and specifies when the cycle calculation describes the original continuous-time process.

## Research plan

Start from a synchronous preparation of four participants with refractory time $r$. Set private rates to $a\kappa$ and shared edge rates to $a\kappa\lambda_j$. Fix finite positive $\lambda_j$. In the embedded cycle model let $B_{j,n}$ indicate a shared reset on edge $j$ and $A_n^I$ a specified opposite-edge matching $I$ in cycle $n$. Let $Q_I(N)$ count those matchings through cycle $N$.

- [ ] Derive the transition kernel of the three phase differences relative to one participant. Specify the measure on ordinary states, coincidence planes and matching lines. Check normalization, intersections and the adjoint by enumerating event orders.
- [ ] Recover the isolated-pair law and a path where two edges share a participant. Use these cases to test the conversion between edge counts and local time, including the factor fixed by the normal coordinate.
- [ ] Audit the continuum uniqueness input separately. Prove tightness and identify all interface conditions. For kernel density $k_n$ relative to the stated measure, seek local uniform convergence of $N^{3/2} k_{\lfloor Nt\rfloor}(x_N,y_N)$ at diffusive locations to the limiting density for $t>0$. Include points on the planes and lines and prove integrable tail bounds there.
- [ ] Integrate the traces to test $\Pr(B_{j,n}=1)\sim\lambda_j H_j/\sqrt n$ and $\Pr(A_n^I)\sim D_I/n$. Obtain $\mathbb E Q_I(N)\sim D_I\log N$. Compare $D_I$ with the independent-edge prediction. State separately what would be needed for a limit in probability of the normalized count.
- [ ] Prove an explicit error for the coupling back to physical cycles. Check the proposed sufficient regime $(a\kappa_N r)^2/(N\log(N+1))\to\infty$ and determine which conclusions survive at fixed physical rate. Test vanishing or growing sharing strengths separately.
- [ ] Release event-driven and embedded simulations with uncertainty intervals for both scaled probabilities and counts. Compare symmetric and unequal strengths. Use the weak-coupling flux estimate to check coefficients only in its proved range.

## Scope and non-overlap

[GTT-REN-004](../REN-004-tagged-pair-recurrence/) counts returns of tagged pairs in a scattering process. [GTT-ORG-005](../../ORG-self-organization/ORG-005-finite-population-order/) studies persistent phase order as spatial extent increases. This paper keeps the overlap graph finite and resolves repeated contacts on singular sets. Neither a pair return calculation nor a bulk central limit theorem determines the matching constant.

## What would justify a separate paper?

Require a trace estimate that yields a new coincidence law with a controlled constant, or a counterexample to the proposed scaling with a replacement law. Check the literature on sticky diffusions and random walks with singular transition kernels. If continuum uniqueness remains conditional, identify the exact missing theorem and publish only conclusions that follow without it.

## Related papers

[GTT-REN-005](../REN-005-renewal-interchange/) treats fluctuations of renewal and interchange counts. [GTT-REN-008](../REN-008-fast-environment-renewal/) gives an independent-gap benchmark. Shared resets here can preserve correlations across many cycles.

## Cross-project validation

For a comparison with the local predictor of [GTT-MEM-006](../../MEM-collective-memory/MEM-006-local-temporal-prediction/), keep the full event trace and coincidence counts on the same fixed graph as benchmarks. Report the observation window, missing labels, censoring and information supplied to the predictor.

## Source passages

- `Temporal_Network_Post_Event_State_and_Universality_Programme_V43.tex`, lines 32539–32634, `thm:v40moving`, `cor:v40LLT` and `eq:v40matching`. Trace the dependencies back to the continuum uniqueness argument.
- Same note, lines 32691–32712, `cor:v40native`, and 34385–34466, `thm:v43parity`, for the physical comparison and the weak-coupling check.
