# Orientation, Irreversibility and Hidden Memory in Noisy Predictive Dynamics

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-009** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review Research* | Priority 2 of 7 · [Renewal studies](../../README.md#renewal-studies) | 8–16 person-weeks |

**First objective.** Compare fixed-time and event-triggered observations of the same binary record.

## Scope

Can a loop of noisy records return with reversed orientation in a system at detailed balance? Decide what the answer tells an observer about hidden states when the observation clock is known, uncertain or triggered by the process itself.

## Proposed abstract

A record can lose contrast, reverse orientation or carry a net thermodynamic current. These effects need different measurements. We will compare the signs of contrast determinants around loops with log ratios of stationary forward and reverse fluxes. The same two-state dynamics gives opposite determinant signs under two sampling protocols. Starting from this ambiguity, we seek quantitative tests that reject specific classes of visible-state models and identify when timing data resolve the ambiguity.

## Fixed conventions and counterexample

Use column-stochastic channels $K_e$ between equally sized record alphabets, restricted to zero-total-mass contrasts $Q_e$. Work on the invertible stratum. Reorienting a local basis multiplies adjacent edge signs by vertex signs. The loop product $\chi(C)=\prod_{e\in C}\operatorname{sgn}\det Q_e$ is invariant. For directed physical reverse channels, compare them with the forward signs before treating a backwards path as formal inversion. A singular link has undefined sign.

Define $A(C)$ separately as the sum of log ratios of forward and reverse stationary fluxes of a resolved, bidirected base chain. On a triangle choose equal clockwise and anticlockwise rates, then bias one direction. Independently attach binary symmetric record channels with flip probabilities $1/4$ or $3/4$. Change one undirected edge's channel in both directions. This realizes four combinations of base affinity and orientation. A joint entropy-production claim requires the full joint flux calculation.

On one fixed alphabet the propagator of an integrable finite-state generator has determinant $\exp(\int_0^t\mathrm{tr}\,L(s)\,ds)>0$. Its contrast determinant agrees because the quotient preserves mass. A symmetric binary chain of rate $r$ gives $e^{-2rt}$ at fixed time and $-1$ when observed at the first jump. Both experiments use the same reversible chain. A negative sign alone cannot certify hidden memory or quantum coherence.

## Research plan

- [ ] Prove the loop classification under independent local relabellings. Find a minimal set of cycle experiments and identify what partial access to the vertices leaves ambiguous. Include an edge whose contrast passes through zero.
- [ ] For a binary channel with output-one probabilities $p_0,p_1$, prove that the distance to the closure of fixed-time binary Markov propagators in maximum column total variation is $(p_0-p_1)_+/2$. Use the common midpoint on the singular boundary and give a realizing sequence of generators.
- [ ] Compare deterministic observation, independent waiting, first exit, and a missed-event detector. For independent waiting in the symmetric binary model, the determinant averages to $\mathbb E e^{-2rT}$. Test which conclusions survive state-dependent waiting and larger alphabets.
- [ ] Fix an explicit allowed family of hidden-state encoders, generators and readouts. Bound its minimum size or give two different realizations with identical time-stamped observations. Count any extra detector state and any external relabelling.
- [ ] Design simultaneous confidence intervals for the sampled channels. Certify a sign only when operator uncertainty is below the least singular value. Compare the sample cost near a rank loss with an indistinguishable pair on opposite sides. Account for dependence within a single trajectory.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Tests one ring and two sampling rules on a binary chain. The calculation does not infer the size of a hidden model.

## What would justify a separate paper?

Deliver a sharp distance or resource theorem for a specified monitoring class plus a finite-data test with controlled false rejections. If the only separation uses a freely chosen record label, confine it to an example of observation bias.

## Related papers and prior work

[GTT-OPR-007](../OPR-007-observation-renormalization/) considers missing events. [GTT-OPR-008](../OPR-008-predictive-calibration/) certifies future predictions. [GTT-QIN-006](../../QIN-quantum-information/QIN-006-hidden-renewal-instruments/) asks about quantum branches. Compare [Markov embedding](https://arxiv.org/abs/2005.00818) and [hidden-state costs of master-equation dynamics](https://arxiv.org/abs/1708.08494). Distinguish fixed-time implementations from a law sampled at stopping times throughout.

## Source passages

A. Pélissier, *From Operational Prediction to Signed Renewal Memory*, lines 3206–3238, 3417–3480 and 5206–5243 (`thm:noisy-record-orientation`, `thm:independence`, `thm:determinant-path-parity`). See also *Renewal Spectral Geometry and the Emergence of Lorentzian Spacetime*, lines 1612–1655 (`thm:cover`), for the two-sheet construction.

## Release history

Research proposal with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
