# Temporal memory, complexity thresholds, and asymptotic scaling for quantum error correction under shared environmental disturbances

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-006** · [Quantum Information](../../QIN-quantum-information/) · [Renewal Theory](../../REN-renewal-dynamics/) · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** Human (Aurélien Pélissier) · **Verification** Working manuscript, exact rational LP/transfer bounds, and Google Willow replay checks in private companion repository `AI-MathPhys/environmental-memory-qec` (no public deposit or external peer review yet)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *PRX Quantum* | *Nature Physics* / *npj Quantum Information* |

**First objective.** Finalize the unified single-paper manuscript (`environmental_memory_manuscript.tex`) establishing when tracking the history of spatially shared environmental disturbances (cosmic-ray bursts, TLS fluctuators, and shared readout/data transients) improves logical quantum error correction, how much decoder memory is fundamentally required, and what paired Google Willow $d=29$ hardware replays establish and leave open.

## Scope

While [GTT-APP-002](../APP-002-renewal-qec/) studies individual-channel temporal fault memory and decision-oriented calibration across IBM, Google, and Rigetti archives, this paper addresses the complementary collective problem: **spatially shared environmental disturbances** that degrade many stabilizers simultaneously. Detecting a shared burst does not automatically justify tracking its duration—temporal memory improves logical recovery only when it shifts a posterior belief across a logical decision boundary before the decoding deadline without quiet-period false alarms overwhelming the rare-burst gain. Keeping the full theory, blind low-latency decoders, asymptotic surface-code exponents, and Willow hardware calibration in **one cohesive paper** preserves the single unifying question (*how much disturbance history is worth keeping?*) without fragmenting methods from empirical boundaries.

## Proposed abstract

Correlated environmental disturbances—including ionizing-radiation bursts, two-level-system (TLS) fluctuators, and spatially shared readout or data-error transients—violate the independent-noise assumptions of static quantum error-correcting decoders. Yet detecting a disturbance does not automatically justify keeping a detailed history of its age: a non-geometric renewal model improves logical recovery only when temporal evidence moves a posterior belief across a logical decision boundary before the decoding deadline, and only when burst rarity does not overwhelm the quiet-period false-alarm cost. Here we develop a unified, mathematically rigorous, and experimentally calibrated theory of temporal memory for quantum error correction under shared disturbances. First, we establish an exact convex decision-threshold law for the logical risk reduction $G(\pi)$ as a function of episode prior $\pi$, prove a rarity suppression cutoff $\lambda^* = \alpha_Q - \alpha_{Q|B}$ above which static quiet decoding is asymptotically optimal, and uncover a noisy-readout breakdown of the ideal-syndrome zero-conflict property at distance $d=5$. Second, we prove exact rationally certified population lower bounds against arbitrary-emission $k$-state hidden Markov models via fractional packing linear programming, construct an exact integer-certified family showing unbounded state-complexity scaling $k^*(0,n,\ell)=\Omega(n/\log n)$ at fixed code distance $d=3$, and prove a constructive compressed-renewal guarantee whose $O(KD^2)$ dynamic-programming state lumping reduces excess risk to zero once $K \ge n-1$. Third, we separate shared-episode duration from local check-level noise spells in $1{,}000$-round circuit memories and quantify rare-burst breakeven transitions via validated importance sampling. Fourth, we expose spatial-correlation EM hijacking in naive blind decoders, resolve it via Disjoint-Sublattice Composite EM and multi-start Age-HMM learning, and wrap heterogeneous blind experts inside a provably safe online $M$-expert Fixed-Share Hedge bridging dynamic regret directly to cumulative logical excess risk. Fifth, we establish an asymptotic surface-code exponent theorem ($k^*_{\exp}=L_0+L_1$) with exact rational lattice transfer bounds verified through held-out $d=11, 13$ and zero-shot $d=7\to 13$ 2D online hedging. Finally, we calibrate physical burst models and evaluate joint renewal-and-logical inference across Google Willow $d=29$ repetition-code records (325,000 width-five strip decisions plus width-seven controls), demonstrating consistent probabilistic log-loss gains over edge projections while candidly documenting why a net logical-error advantage over mean-matched geometric controls on full hardware remains open pending fresh confirmatory runs.

## Core theoretical, algorithmic, and hardware pillars

1. **Exact decision-threshold & rarity cutoff theory:** Convex logical risk-reduction law $G(\pi)$, rarity suppression cutoff $\lambda^* = \alpha_Q - \alpha_{Q|B}$, and noisy-readout breakdown at $d=5$; exact-likelihood mixture importance sampling resolving rare break-even priors $6.3$–$10.4$ orders of magnitude below crude Monte Carlo ($\pi^* \le 1.85\times 10^{-12}$ at $d=7$).
2. **Exact state-complexity lower bounds & optimal compression:** Rationally certified fractional packing LP lower bounds against arbitrary $k$-state HMMs ($1.6\times$–$10.0\times$ stronger than single-matrix witnesses, surviving $10$–$15\%$ model mismatch); exact integer-certified unbounded complexity $k^*(0,n,\ell)=\Omega(n/\log n)$ at fixed $d=3$; constructive $O(KD^2)$ DP state lumping eliminating excess risk for $K\ge n-1$.
3. **Scalable blind renewal decoder & safe online logical-risk hedging:** Exposes and eliminates spatial-correlation EM hijacking via Disjoint-Sublattice Composite EM + Age-HMM ($43.7\,\mu\mathrm{s}$, $5.4\,\mathrm{KB}$ peak memory; $80$ vs. $91$–$94$ errors for $2$–$16$-state HMMs at $d=7$, $p=0.0066$); wraps heterogeneous blind experts inside an $M$-expert Fixed-Share Hedge with exact TV/Pinsker bridge to cumulative logical excess risk ($O(\sqrt{S\log(MT/S)/T})$, verified across all 24 $(S,T)$ cells at $d=3$, running at $42.5$–$74.5\,\mu\mathrm{s}$ / $11.6$–$11.9\,\mathrm{KB}$).
4. **Asymptotic 2D rotated surface-code exponent theorem ($k^*_{\exp}=L_0+L_1$):** Six exact rational positive-noise lattice transfer bounds ($+0.189$ to $+0.283\;\mathrm{nats}/d$) verified through held-out $d=11, 13$, sharp $k=k^*_{\exp}-1$ vs. $k^*_{\exp}$ phase cliffs, 3-zone decoding matching oracle performance at $d=13$ ($10/10$ vs. $23$ 3-HMM and $26$ marginal MWPM), and zero-shot $d=7\to 13$ 2D online hedging cutting non-stationary $d=13$ errors from $254$ (`CompK4`) and $105$ (`2-HMM`) down to $66$.
5. **Google Willow $d=29$ hardware calibration & honest logical boundary:** Public Google Quantum AI archive (`Zenodo 13273331`) + Breakwater burst catalogue. Across 325,000 width-five Willow strip decisions, joint renewal–logical inference improves log loss over matched posterior edge projection in $13/13$ runs (614 repaired vs. 570 introduced; paired net change includes zero; width-seven $28$ vs. $29$ fewer failures for geometric control), transparently separating probabilistic calibration gains from yet-unestablished full-hardware logical advantage.

## Imported files and working artifacts

- [`paper/main.tex`](paper/main.tex) and [`paper/main.pdf`](paper/main.pdf) — Self-contained working manuscript imported from `AI-MathPhys/environmental-memory-qec` with all 19 figures under `paper/figures/`, verified to compile cleanly with `pdflatex`.
- [`verification/README.md`](verification/README.md), [`verification/metrics.json`](verification/metrics.json), [`verification/bounds.txt`](verification/bounds.txt), [`verification/examples.txt`](verification/examples.txt) — Verified quantitative metric ledger and exact rational transfer/example transcripts.

## Research and finalization plan

- [x] Import self-contained manuscript (`paper/main.tex`, `paper/main.pdf`, 19 figures) and exact verification certificates into `APP-006-environmental-memory-qec/` and initialize PWO finalize workspace `local/nature-environmental-memory-qec`.
- [ ] Complete the Gemini-only *PRX Quantum* / *npj Quantum Information* section-by-section editorial review and apply tightening/solo-author polish edits to `paper/main.tex` (ensuring the Willow hardware boundary and clean separation from [GTT-APP-002](../APP-002-renewal-qec/) are unmistakable in the Abstract and Introduction).
- [ ] Prepare public release of `AI-MathPhys/environmental-memory-qec` (adding `CITATION.cff`, stripping any private communication dependencies, verifying offline `python scripts/check.py --audit`) and deposit a versioned Zenodo preprint prior to updating `registry.json` to `preprint`.

## Related projects

- [GTT-APP-002 · Temporal memory and the information required for optimal quantum error correction](../APP-002-renewal-qec/) — per-channel renewal noise and decision-oriented calibration across IBM, Google, and Rigetti archives.
- [GTT-QIN-001 · Optimal reset times and the quadratic cost of quantum memory](../../QIN-quantum-information/QIN-001-causal-quantum-stopping/)
- [GTT-QIN-006 · Identifiability of Hidden Quantum Renewal Instruments](../../QIN-quantum-information/QIN-006-hidden-renewal-instruments/)
- [GTT-REN-007 · Hidden memory across switching renewal processes](../../REN-renewal-dynamics/REN-007-switching-renewal/)
- [GTT-REN-008 · Quantitative Renewal Limits under Fast Environmental Mixing](../../REN-renewal-dynamics/REN-008-fast-environment-renewal/)

## Source passages

- Private companion repository: `AI-MathPhys/environmental-memory-qec` (`manuscript/environmental_memory_manuscript.tex`, `study/WILLOW_JOINT.md`, `study/WILLOW_LOGICAL.md`, `scripts/check.py`).
- Public hardware source archive: Google Quantum AI Willow repetition-code dataset ([Zenodo 10.5281/zenodo.13273331](https://doi.org/10.5281/zenodo.13273331)).
