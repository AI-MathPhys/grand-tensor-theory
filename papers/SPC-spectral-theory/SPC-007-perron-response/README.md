# Geometric Response Beyond Scalar Pressure in Renewal Processes

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-007** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Statistical Physics* | Priority 5 of 7 · [Renewal studies](../../README.md#renewal-studies) | 10–20 person-weeks |

**First objective.** Measure a directed response of transfers with identical pressure functions.

## Scope

Given the complete leading eigenvalue function of an analytic transfer family, which directed responses remain invisible? Specify the experiment that measures a change in the Perron eigenspace. A family of unweighted stochastic transitions with a fixed normalization vector gives a null example.

## Proposed abstract

Two positive transfer families can have equal scalar pressure for all nearby control settings and still respond differently to traversing a loop of settings. We will characterize this ambiguity under physical restrictions on the transfers and construct a finite protocol for detecting it. The proposed result will state exactly which endpoint calibrations, spectral gaps and ordered measurements suffice to estimate the curvature.

## Corrected identity and exact witness

At a simple Perron root $\rho$, write $P=r\ell$ with $\ell r=1$. Let $S$ vanish on the Perron line and equal $(L-\rho I)^{-1}$ on the complementary invariant space. With $L_u=\partial_u L$ and the indicated commutator order,

$$
\partial_uP=-SL_uP-PL_uS,\qquad
\mathcal F_{uv}=\mathrm{tr}(P[\partial_uP,\partial_vP])
=\ell(L_uS^2L_v-L_vS^2L_u)r.
$$

Both derivatives contribute a reduced resolvent. The one-resolvent formula in the working notes fails even at $\rho=1$. Take $r=(1+u,1-u)^T$, $l=(1+v,1-v)/2$, $P=rl/(lr)$ and $L=(I+P)/2$. Near zero $L$ is positive, with eigenvalues $1,1/2$. At the origin direct differentiation gives $-1$, the single-resolvent expression gives $+1/2$, and the corrected expression gives $-1$. The constant family $L(0,0)$ has the same pressure and zero curvature.

## Research plan

- [ ] Establish the formula for nonnormal positive matrices using left and right eigenvectors. Show invariance under reciprocal scalar normalization. Track the extra connection term when the physical basis varies with controls. Require a common calibration or explicit transition maps between settings.
- [ ] Prove the null controls for a common left or right normalization vector. Analyze time reversal at the level of the full family, allowing transposition to reverse the commutator. Test every proposed symmetry cancellation on two-state examples.
- [ ] Restrict to tilted transfer matrices from a prescribed marked chain or a renewal kernel with stated holding times. Keep counting fields and experimental controls distinct. Exhibit a pressure-matched pair inside that class or identify the assumption that forbids it. Charge any control-dependent preparation and postselection.
- [ ] Traverse a small rectangle in both orders. Compare cyclic products of spectral projectors through the log ratio of their traces. Determine the sign and factor of two for the chosen order by expansion. State how traces are reconstructed from transition measurements or replace them with calibrated boundary vectors.
- [ ] Replace projectors by normalized finite powers. Derive a bound in terms of mixing time, nonnormal prefactors, area and sampling noise. Optimize dwell time and rectangle width at fixed observations. Retain an interval containing zero when overlaps become small.
- [ ] Publish a matched pair, the null family, forward and backward raw counts, and a test near a closing spectral gap. Compare geometric signal and dynamical drift at identical pressure.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Reproduces the sign and power of the reduced resolvent for a positive two-state example. No implementability or observation bound is implied.

## What would justify a separate paper?

Require either a characterization of the accessible curvature at fixed pressure in a physical family or a quantitative reconstruction theorem with a matching ambiguity example. A similarity transformation of unconstrained matrices is a useful diagnostic but leaves the experimental question open.

## Related papers and prior work

[Sinitsyn and Nemenman](https://arxiv.org/abs/q-bio/0612018) develop geometric contributions to stochastic counting statistics. Compare their observable and driving regime explicitly. [GTT-SPC-001](../SPC-001-transfer-multiplet-curvature/) estimates curvature of energies. [GTT-OPR-003](../../OPR-operational-reconstruction/OPR-003-noncommutative-response/) concerns temporal ordering of weak interactions. [GTT-GEO-011](../../GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/) studies currents missed by two geometric reconstructions.

## Source passages

A. Pélissier, *Renewal Currents, Perron Response, and the ℤ₄-Lifted K₄ Cycle Geometry*, lines 726–782 (`thm:scalar-pressure-blindness` and `thm:two-reset-resolvent-formula`). Use the corrected squared-resolvent identity above when revisiting later symmetric-cell calculations.

## Release history

Research proposal with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
