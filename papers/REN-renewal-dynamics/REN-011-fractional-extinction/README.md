# Finite-Time Extinction and Universal Terminal Scaling in Fractional Memory Dynamics

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-011** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nonlinearity* | Priority 4 of 7 · [Renewal studies](../../README.md#renewal-studies) | 16–32+ person-weeks |

**First objective.** Decide whether all positive solutions approach the predicted terminal coefficient.

## Scope

Does the positive solution of a singular fractional equation reach zero with a universal leading coefficient? Study the scalar initial-value problem on its maximal positive interval. The motivating evaporation model supplies a constitutive assumption. Deriving it from a microscopic horizon is a separate question.

## Proposed abstract

A memory kernel makes the rate of extinction depend on the past trajectory. We will isolate what the kernel fixes about the lifetime, the terminal power and the coefficient of that power. The main challenge is to exclude bounded rescaled solutions that keep oscillating or depend on the early history. We seek either a convergence theorem with explicit hypotheses or an admissible example that identifies the missing assumption.

## Equation and conditional asymptotics

Take $M_0,\gamma,p>0$, $0<\alpha<1$, and use the Caputo convention

$$
M(t)=M_0-\frac{\gamma}{\Gamma(\alpha)}
\int_0^t(t-s)^{\alpha-1}M(s)^{-p}\,ds.
$$

Measure time in units $(M_0^{p+1}/\gamma)^{1/\alpha}$. The candidate bounds for the first zero $T$ are

$$
\frac{\Gamma(1+\alpha) M_0^{p+1}}{2^{p+1}\gamma}
\le T^\alpha \le \frac{\Gamma(1+\alpha) M_0^{p+1}}{\gamma}.
$$

For a power profile with controlled derivative, balancing the singular part of the Caputo integral gives

$$
\beta=\frac{\alpha}{p+1},\qquad
C^{p+1}=\frac{\gamma\Gamma(1-\beta)}{\beta\Gamma(\alpha-\beta)}.
$$

This balance determines a candidate. Convergence of $M(t)/(T-t)^\beta$ to $C$ is **open in the source proof**. The rescaled equation involves both past and future translates. Applying a causal Volterra invariance theorem directly would assume the very evolution structure that needs proof.

## Research plan

- [ ] Prove local existence away from zero by continuation on positive strips. Check monotonicity separately, for example by iterating the integral equation in the depletion variable. Derive the lower bound at first half-mass and the upper bound using $M\le M_0$. Identify which steps survive a perturbed kernel.
- [ ] Evaluate the Caputo derivative of the exact terminal power. Bound the contribution from early history. Prove sufficient regularity for the asymptotic substitution or replace differentiation of an asymptotic equivalent by estimates on the integral itself.
- [ ] Put $s=-\log((T-t)/T)$ and $W(s)=M(t)/(T-t)^\beta$. Audit two-sided trapping with the memory before the barrier interval included. Derive uniform translation compactness and the limiting integral equation on complete trajectories.
- [ ] Compare two proof routes. Construct a valid translation space with a dissipative functional and justify its invariance principle, or prove directly that every bounded positive entire limit in the trapped interval is constant. In either route check boundary terms, the sign of the dissipation and all admissible growth modes. A search on one strip of a characteristic equation cannot exclude other modes.
- [ ] Benchmark product integration and an independent adaptive quadrature for $\alpha=1/3,1/2,4/5$ and $p=1,2,4$. Propagate the uncertainty in $T$ to the last resolved ratio. Compare two meshes and a manufactured solution. Reject a claimed plateau if it moves with the fitted endpoint.
- [ ] Recover the classical coefficient $[(p+1)\gamma]^{1/(p+1)}$ as $\alpha\uparrow1$. Perturb the kernel by a controlled lower-order term. State separately how the extinction time and the local coefficient change.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Uses 50-digit quadrature for the pure-power integral with unit rate. This diagnostic does not solve the nonlinear equation or close the invariance argument.

## What would justify a separate paper?

Prove the sharp limit under explicit checkable assumptions, a quantitative convergence rate beyond known results, or a counterexample to universality within the declared class. A formal balance and lifetime bounds alone warrant a shorter note. Do not replace the nonlinear equation by a subordinated ordinary trajectory without justifying the nonlinear expectation.

## Related papers and prior work

Compare [Quenching analysis for nonlinear Volterra integral equations](https://watsci.org/dcdis/volumes/abstract_pdf/2014v21/v21n6a-pdf/5.pdf) for singular nonlinearities and weakly singular kernels. [GTT-REN-010](../REN-010-post-event-survival/) studies a survival law following an event. [GTT-MEM-001](../../MEM-collective-memory/MEM-001-correlated-renewal/) concerns retention under correlated renewals. Here the unknown itself drives a singular feedback.

## Source passages

A. Pélissier, *Renewal Black Holes*, lines 1701–1828 (`prop:nonlinear-obstruction`, `eq:volterra` and `thm:extinction`), 2252–2311 (`thm:global-terminal-attraction` and `eq:rescaled-here`), and 2390–2446 (`thm:reduction` and its remaining mixed-time invariance hypothesis).

## Release history

Research proposal with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
