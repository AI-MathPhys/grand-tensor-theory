# Ricci Tensor Tomography from Calibrated Causal Diamonds

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-012** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Classical and Quantum Gravity* | Priority 1 of 7 · [Renewal studies](../../README.md#renewal-studies) | 12–24 person-weeks |

**First objective.** Recover curvature from ten calibrated readings and bound the effect of drift and resolution.

## Scope

How many weighted measurements inside small causal diamonds determine the Ricci tensor at a point? Work in four dimensions with a known local orthonormal frame of signature $(-+++)$ and fixed proper duration $\tau$. Recover the ten independent components. Treat the frame, the clock and the flat calibration as experimental inputs.

## Proposed abstract

A small causal diamond samples curvature both along its axis and transverse to it. We propose a finite reconstruction with two calibrated profiles, nine timelike axes and ten scalar readings. A second design trades one extra axis for the use of a single profile. We will quantify the effect of angular restrictions, inaccurate profile moments and imperfect cancellation of transport drift. The goal is a measurement design with a rigorous error bound and a matching obstruction when calibration fails.

## Measurement model and first calculation

For unit timelike $u$, seek a uniform expansion of the flat-normalized response

$$
y_i(u)=\tau^{-2}\log(Z_i/Z_i^{\rm flat})
=a_i R_{\mu\nu}u^\mu u^\nu+b_i R+e_i(u).
$$

For the average of the logarithm of the van Vleck half-density, second moments $A_i uu+B_i(g^{-1}+uu)$ in units of $\tau^2$ give $a_i=(A_i+B_i)/12$ and $b_i=B_i/12$. Derive the change for a logarithm of an integrated weight, including the displaced boundary and volume measure. An expansion of the integrand alone leaves that step open.

When $a_1b_2-a_2b_1\ne0$, use both profiles on one axis to recover the trace and its directional contraction. Use the profile with nonzero $a_i$ on eight other axes. Choose the future unit normalizations of $(2,\pm e_j)$ and $(2,e_j+e_k)$ for $j<k$ in a spatial orthonormal basis. The trace plus these nine contractions have rank ten. Each new axis supplies at most one independent directional contraction once the trace is known. This proves minimality for this response model.

For a single profile, the measurements evaluate $a\,\mathrm{Ric}-bR g$ on the unit hyperboloid. Its trace is $(a-4b)R$. Add the rest axis and test the exceptional cases $a=0$ and $a=4b$. Ten readings need not require two profiles.

## Research plan

- [ ] Specify two realizable positive weights, one concentrated near the central spatial slice and one near the time axis. Compute and independently integrate their moments on flat diamonds. Bound the determinant away from zero over the fabrication tolerance.
- [ ] Derive the response first for a smooth metric, then for a discrete kernel. Keep separate bounds for curvature derivatives, sampling scale $\epsilon$, profile error, and the difference between normalized microscopic and continuum responses. Exhibit a drift that survives centering or prove cancellation using explicit reflection assumptions.
- [ ] Write the design as $y=Dx+e$ in a fixed tensor norm. For an estimated matrix with error at most $\delta<\sigma_{\min}(D)$, propagate $(\|e\|+\delta\|x\|)/(\sigma_{\min}(D)-\delta)$. Include uncertainty of repeated use of the same flat control.
- [ ] Optimize the smallest singular value under a maximum rapidity and a fixed sample budget. Derive a lower bound using two tensors whose measurements overlap within tolerance. Compare the single-profile and paired designs at equal cost.
- [ ] Test flat space, a constant-curvature metric, a trace-free anisotropic Ricci tensor and a Ricci-flat metric with Weyl curvature. For an error envelope $C\tau+D\epsilon/\tau^2$, test the predicted cube-root scale while keeping other errors visible.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Checks the exact linear inverse with illustrative coefficients. No curved-space expansion, physical calibration or noise estimate is tested.

## What would justify a separate paper?

Give the finite inverse, a uniform forward estimate for at least one explicit calibrated family and an instability example. If renewal drift cannot be controlled, state the result for geometric integrals alone. A successful Ricci inversion supplies neither the full Riemann tensor nor Einstein dynamics.

## Related papers and prior work

[GTT-GEO-008](../GEO-008-emergent-spacetime/) constructs a Lorentzian geometry. [GTT-GEO-010](../GEO-010-variational-closure-einstein-sm/) studies variational closure. Here the metric at a point is given and curvature is unknown. Compare the precise observables in [Gibbons and Solodukhin](https://arxiv.org/abs/hep-th/0703098) and [Roy, Sinha and Surya](https://arxiv.org/abs/1212.0631). Scalar and directional Ricci information in diamonds are established starting points.

## Source passages

A. Pélissier, *Einstein Dynamics from Renewal Memory*, lines 1581–1619 and 1718–1788 (`thm:unconditional-ricci`, `lem:vvm-average` and `thm:ricci`). Keep the quartic response at lines 3670–3715 outside the leading inverse.

## Release history

Research proposal with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
