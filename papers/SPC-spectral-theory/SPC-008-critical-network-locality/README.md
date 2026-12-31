# Local versus Nonlocal Continuum Corrections on Critical Renewal Networks

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-008** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Annales Henri Poincaré* | **In reserve** · Renewal study cohort | 18–36+ person-weeks |

> **In reserve.** Show a nonzero fourth-order response survives gradient cancellation and boundary changes.

## Scope

Does a growing critical network leave a nonlocal fourth-order correction in a measured transport law? Separate a slow mode of the graph Laplacian from a current that actually changes the long-time cumulants.

## Proposed abstract

An exact displacement on a finite tree telescopes. A random walk on the same tree may have slow return probabilities, yet those probabilities alone cannot imply a singular correction to that displacement's cumulants. We will compare gradients, internal loop currents and accumulated cell observables on matched decorated trees. We seek a criterion that identifies the response surviving coarse graining and the order of limits for which the criterion is valid.

## The cancellation to check first

For a finite irreducible chain write $L_z(x,y)=P(x,y)\exp(zJ(x,y))$ and $\Lambda_R(z)=\log\rho(L_z)$ for real $z$. A global gradient $J(x,y)=\phi(y)-\phi(x)$ gives

$$
L_z=D_z^{-1}P D_z,\qquad D_z(x,x)=e^{z\phi(x)}.
$$

All long-time cumulants at fixed volume vanish. Adding a gradient to a nonzero cycle current changes none of them. A potential on the original tree can fail to descend after boundary identification. Check this before concluding a wired observable is exact.

The identity $d\mu_{d\phi}(\lambda)=\lambda\,d\mu_\phi(\lambda)$ for compatible Hodge Laplacians concerns a two-point spectral measure. By itself it gives neither the low-frequency weight of a position field nor a fourth derivative of the pressure. The proposed $R^{2/3}$ length scale is a hypothesis requiring both steps.

## Research plan

- [ ] Fix a critical offspring distribution of finite nonzero variance conditioned to survive, a bounded tetrahedral decoration and explicit port conductances. Record the realization, graph radius, local orientation rule, initial law and normalization per step.
- [ ] Construct three data sets on each graph. Use a gradient, a circulation supported on a triangular cell, and a centered cell value accumulated over visits. Report their state spaces and units separately. Test cycle sums before and after contracting boundary vertices.
- [ ] Compute the second and fourth derivatives by differentiating the isolated eigenvalue with its normalized left and right vectors. Cross-check on small graphs using exact characteristic polynomials. Retain all lower-order subtraction terms in the fourth cumulant.
- [ ] Compare reflecting and wired exhaustions, and the limits of long time at fixed radius versus radius increasing with observation time. Bound the finite-time contribution from endpoint fluctuations. Distinguish averaging cumulants over environments from taking the cumulants of an averaged law.
- [ ] For the surviving observable prove a spectral overlap bound on dyadic intervals or construct small-overlap examples. Derive upper and lower bounds for the connected four-point response before proposing a power law. Resolve any logarithmic correction at the marginal exponent.
- [ ] Test on a path, a ring and a decorated critical tree. Vary the decoration without changing the skeleton. For a local claim bound the small-wave-number remainder uniformly. For a nonlocal claim exhibit a limiting response that excludes a fixed local coefficient.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Checks cancellation and one nonzero fourth cumulant on a lazy triangle. No growing-network limit is inferred.

## What would justify a separate paper?

Promote the study if a specified surviving current yields a boundary-controlled estimate beyond gauge cancellation, or if a quantitative obstruction rules out the proposed scaling for the physical observables. If only the finite gradient identity survives, contribute it to [GTT-REN-012](../../REN-renewal-dynamics/REN-012-degenerate-currents/). Leave gravity and effective-action interpretations conditional on an explicit observable map.

## Related papers and prior work

Compare [Wachtel, Vollmer and Altaner on current statistics](https://arxiv.org/abs/1407.2065). [GTT-SPC-003](../SPC-003-growing-torus-spectra/) studies spectra on growing tori. [GTT-OPR-006](../../OPR-operational-reconstruction/OPR-006-predictive-state-limits/) concerns predictive limits. The distinguishing question here is uniform control of connected fourth-order terms for a growing random geometry.

## Cross-project validation

Before computing a fourth cumulant, use the coboundary/null-current criterion of [GTT-REN-012](../../REN-renewal-dynamics/REN-012-degenerate-currents/) on a compatible finite marked chain to check for an exact telescoping term. A vanishing transport coefficient due to that cancellation is not evidence of a nonlocal continuum correction.

## Source passages

A. Pélissier, *Renewal Currents, Perron Response, and the ℤ₄-Lifted K₄ Cycle Geometry*, lines 5225–5254, 5997–6051, 6111–6259 and 6575–6605. Read `lem:exact`, `thm:degree-shift`, `ass:dos` and `lem:tree-telescope` together before using `thm:nonlocal`.

## Release history

Research proposal held in reserve with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
