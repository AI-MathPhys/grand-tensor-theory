# The temporal organization of interactions shapes collective order and memory

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-003** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Collective Memory](../../MEM-collective-memory/) · [Self-Organization](../../ORG-self-organization/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** Human (Aurélien Pélissier) · **Verification** Working draft with 110 Lean 4 theorems and archived hardware/empirical checks (no external journal review recorded)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| 🔵 In progress · [Working draft](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex) | *Nature* | *Nature Physics* |

**First objective.** Finalize, polish, and audit the working manuscript (`draft_notes/Collective_Emergence_and_Memory_V3.tex` and `Aurelien-Pelissier/tn-prx-latex/main.tex`) showing how finite-frequency timing–interaction covariance $\Delta(s)$ governs collective instabilities, spatial waves, and transient/delay-encoded memory even when all marginal distributions and lower-order subgroup trajectories are strictly identical.

## Scope

In [GTT-APP-001](../APP-001-temporal-network-curvature/), static/marginal repeated-exposure curvature governs local efficiency and spreading cascades. Here we hold every marginal waiting-time law, interaction-strength distribution, stationary mass, symmetric conductance, mean directed flux, and every subgroup trajectory up to an arbitrary order $k$ (or every $\ell$-event mark correlation) strictly fixed. We ask which collective phases, spatial modes, and dynamical memories remain undetermined—and demonstrate how finite-frequency timing–interaction coupling $\Delta(s)$ predicts and controls them across empirical networks, living brains, wireless hardware, and wide-area internet deployments.

## Proposed abstract

Networks with identical connections, waiting-time distributions, and interaction-strength distributions can sustain coherent collective rhythms, generate travelling waves, or remain disordered. Here we show that macroscopic collective order can diverge even when the complete stochastic trajectories of every subgroup up to any prescribed size—or every joint correlation among any fixed number of successive interaction marks—agree exactly in distribution. The governing quantity is the finite-frequency covariance $\Delta(s)$ between interaction timing and transition effect, which converts purely skew-adjoint microscopic rotations into Hermitian shifts of collective damping, selects finite-wavelength spatial modes, and sets both linear input-memory depth ($\bar d \sim 1/(2r)$) and delay-encoded directional wave motion when associations are transplanted between networks. Across an empirical atlas of 460 system families spanning 14 domains and 117 blind confirmatory shards, a stationary-propagator amplification identity predicts where timing–state coupling improves held-out collective fluctuation reconstruction. In simultaneously recorded living mouse brain populations across 20 animals from 10 laboratories, the joint temporal kernel cuts held-out spectral error by 37.0% (41.7% confirmatory), outperforms autocorrelation-stripped and point-process baselines on susceptible cross-neuron modes, and exposes temporal organization beyond three-event counts in 18 of 20 animals. Finally, four live wireless hardware deployments across 124 microcontroller runs and a four-region wide-area network demonstrate prospective control without rewiring: reversing the pairing of interaction strength and waiting time switches collective power by more than sevenfold, flips polarity twelvefold across narrow versus broad clock regimes on silicon, and redistributes collective power across a 61.9-metre physical corridor into spatial waves at unchanged electrical power.

## Core evidence already archived

- **Exact theory & formalization:** Joint transform decomposition $\mathcal{M}(s)=\widehat{\psi}(s)\overline{P}+\Delta(s)$, inverse response $\mathcal{D}(s)=\mathcal{D}_{\mathrm{sep}}(s)-\chi_\psi(s)^{-1}\Delta(s)$, arbitrary-$k$ local-path shielding, arbitrary-$\ell$ mark-parity shielding, linear memory depth $\bar d\sim 1/(2r)$, exact classification of all 576 balanced delay maps, and **110 machine-checked Lean 4 theorems** (`AI-MathPhys/collective-renewal-dynamics`).
- **Collective Response Atlas:** 619 empirical streams (460 source families, 14 domains) + 117 SHA-256-frozen blind confirmatory shards; stationary residual-life propagator amplification improves held-out susceptible mode reconstruction ($+5.29\%$ primary, $+12.89\%$ confirmatory).
- **In vivo mammalian brain (IBL Neuropixels, 20 mice, 10 laboratories):** $37.0\%$ ($41.7\%$ confirmatory) spectral error reduction; off-diagonal cross-spectral gains in 20/20 animals; 18/20 recordings diverge beyond three-event-preserving surrogates.
- **Live physical wireless & WAN control:** Four FIT IoT-LAB Grenoble 2.4 GHz deployments (124 board-runs, 26.4M RX frames, 3.65M INA226 power samples) demonstrating 7.42× power contrast, live reversible switching, 12× polarity inversion across clock regimes on silicon, and 61.9 m corridor wave redistribution (spatial/uniform power $2.54\to 48.26$ at $\le 0.50\%$ electrical power change), plus 4-region GossipSub deployments (30/30 uniform power wins; 28/28 + 8/8 mode-switching reversals).

## Research and finalization plan

- [ ] Flatten `tn-prx-latex/main.tex` (inlining `gossipsub_results.tex` and `gossipsub_methods.tex`) and run full `paper-writer-orchestrator` `--profile nature --goal finalize` editorial, consistency, and referee-risk audit.
- [ ] Sharpen the 2-sentence conceptual boundary separating finite-frequency coupling $\Delta(s)$ from marginal exposure curvature in [GTT-APP-001](../APP-001-temporal-network-curvature/).
- [ ] Evaluate whether 4-region GossipSub sits best in the main display budget or Extended Data to maintain a crisp 5–6 figure *Nature* / *Nature Physics* structure.
- [ ] Complete Nature Portfolio declarations, LLM-use disclosure in Methods, and cross-citations to companion mathematical-physics proofs (`GTT-ORG-005`, `GTT-OPR-005`).

## Related papers and companion mathematical-physics studies

- [GTT-APP-001 · A curvature principle governs spreading in temporal networks](../APP-001-temporal-network-curvature/)
- [GTT-APP-004 · Persistence, internal coherence and external grounding decouple under complete substrate turnover](../APP-004-collective-memory-turnover/)
- [GTT-ORG-005 · Collective phase order at finite local population](../../ORG-self-organization/ORG-005-finite-population-order/)
- [GTT-OPR-005 · Deterministic Rigidity and Spectral Extremizers for Renewal-Coupled Collective Instability](../../OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/)
- [GTT-OPR-011 · Identical Linear Loop Responses Can Hide Opposite Hopf Bifurcations](../../OPR-operational-reconstruction/OPR-011-loop-responses-hopf/)
- [GTT-GEO-016 · Hidden Circulation and Collective Instability at Fixed Geometry](../../GEO-emergent-geometry/GEO-016-hidden-circulation/)

## Source passages

- Working manuscript: [Collective_Emergence_and_Memory_V3.tex](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex) (synced with `Aurelien-Pelissier/tn-prx-latex/main.tex`).
- Code, data manifests, firmware, and Lean 4 formalization: `AI-MathPhys/collective-renewal-dynamics`.
