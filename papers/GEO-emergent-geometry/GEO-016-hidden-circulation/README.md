# Hidden Circulation and Collective Instability at Fixed Geometry

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-016** · [Spectral Theory](../../SPC-spectral-theory/) · [Self-Organization](../../ORG-self-organization/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Statistical Physics* |

**First objective.** Find the fastest growth of a collective perturbation compatible with a fixed graph spectral triple and a fixed reconstruction of the spatial metric, lapse and shift.

## Scope

Can two networks agree on both geometric descriptions while the same feedback damps a disturbance in one and amplifies it in the other? Compare directed jump rates at the same marked sites with the same clocks. Hold the response law fixed and vary only the circulating current that escapes both reconstructions.

## Proposed abstract

A directed network can sustain circulation with zero local drift. We study how much collective stability can vary when the symmetric edge conductances and the first two jump moments are fixed. On a periodic tetrahedral lattice we derive a candidate sharp growth bound for a two-stage response. A current around a four-edge cycle attains the bound, while a current of the same maximum strength on alternating layers leaves the response stable in a finite example. The growing mode repeats over a few lattice steps. For passive transport on a fixed physical volume, the effect of hidden current on smooth initial data vanishes as the mesh shrinks. We ask how the stability threshold depends on response times and on which spatial scales participate in the feedback.

## Matched geometry and opposite responses

Let $Q$ act on site observables. Give each oriented edge forward and reverse jump rates $1+u$ and $1-u$, with $|u|\le a<1$. Use unit masses, speed density and mesh. Constrain the first two jump moments to their zero-current values. Apply the same two-stage response at every site,

$$
\dot X=-X+Y,\qquad \dot Y=-Y+gQX,\qquad g>0.
$$

For a periodic lattice of side divisible by four, the [working argument](research-archive/README.md) gives the following maximum over all allowed currents, including spatially varying ones.

$$
\alpha_{\max}(a,g)=-1+\sqrt{8g\left(\sqrt{1+a^2/4}-1\right)}.
$$

At $g=2$ the proposed threshold is $a_*=\sqrt{33}/8$. Direct diagonalization of the full response on $4^3$ sites gives the largest real parts below.

| Current | Maximum magnitude | Growth rate | Response |
| --- | ---: | ---: | --- |
| Zero | 0 | −1.000000 | Decay |
| Uniform four-edge cycles | 0.750 | +0.043076 | Growth |
| Triangles alternating between layers | 0.750 | −0.436244 | Decay |

All three networks have the same marked geometry. Replacing the response by $\dot X=-X+gQX$ gives decay in all three. The two-stage dynamics is an explicit additional assumption. The example concerns linear stability and leaves the eventual nonlinear state open.

## Research plan

- [ ] Check the upper bound for nonuniform currents and characterize equality. Determine the finite-size correction when the maximizing wave does not fit the torus.
- [ ] Give the two stages distinct relaxation times. Determine the region where the geometry and a current bound certify stability for every compatible law.
- [ ] Perturb the masses and symmetric conductances. Quantify the effect of imperfect calibration on the growth bound and test whether a uniform circulation still attains it.
- [ ] At fixed physical resolution compare passive transport, feedback restricted to resolved modes and observation after unrestricted feedback. Determine which statements hold uniformly over hidden currents and time horizons.
- [ ] Compare asymptotic growth with transient amplification for spatially varying currents. Report the perturbation norm, observation time and accessible modes in each comparison.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The calculation checks the two sets of geometric inputs, diagonalizes the finite response matrix and measures passive transport errors at three resolutions. The proposed all-size optimum and uniform error estimate await independent review.

## What would justify a separate paper?

A sharp stability threshold over the entire family of currents consistent with both reconstructions, together with conditions for recovery at finite spatial resolution, would give a prediction beyond identifying hidden currents. A pair of networks with the same geometry alone belongs in [GTT-GEO-011](../GEO-011-joint-spectral-lorentzian-geometry/).

## Related papers and prior work

Compare [Yu, Chen and Cao on second-order consensus](https://doi.org/10.1016/j.automatica.2010.03.006) and [Asllani et al. on pattern formation on directed networks](https://arxiv.org/abs/1402.0760). The question here is how much the relevant complex eigenvalues can move under the two simultaneous geometric constraints.

## Cross-project validation

Use [GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) and [GTT-GEO-008](../GEO-008-emergent-spacetime/) to reconstruct the marked outputs from the same rates. Check admissibility against the edge constraints in [GTT-GEO-011](../GEO-011-joint-spectral-lorentzian-geometry/). Compare with the spatial order parameter in [GTT-ORG-005](../../ORG-self-organization/ORG-005-finite-population-order/) to distinguish a growing lattice mode from sustained long-range order.

## Source passages

- *The Renewal Grand Tensor*, [RC.9–11 · jump moments and the spatial metric, lapse and shift](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L11596-L11632).
- *The Renewal Grand Tensor*, [SP.22–24 · stationary currents at fixed graph spectral geometry](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L220339-L220362).

These passages supply the reconstructions. The feedback experiment, stability optimization and resolution estimates are developed here.
