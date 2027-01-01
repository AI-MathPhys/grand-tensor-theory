# Curated Source Packet — Grounded Collective Memory Under Complete Physical Turnover (`GTT-APP-004`)

**Working Title:** Grounded collective memory under complete physical turnover  
**Target Venue:** *Nature* (primary) / *Nature Physics* (alternative)  
**Author:** Aurélien Pélissier (solo human author)  
**Primary Sources:** `Aurelien-Pelissier/tn-prx-latex/paper_collective_renewal.tex`, `collective_memory.tex` (Phases 36–75), `AI-MathPhys/collective-renewal-dynamics` (`PHASE_INDEX_P36_P60.md`, archived JSONs), `renewal-geometry-private/latex_notes/Renewal_Program_G_Collective_Regeneration_V132.tex`, `SF4_V009.tex`, and `Renewal_Program_M_The_Renewing_Observer_V050_f1..f9.tex`.

---

## 1. Central Scientific Question and Conceptual Shift

Biological brains, cellular lineages, immune repertoires, and distributed computing networks routinely retain accurate, actionable memories vastly longer than the lifetime of any microscopic component carrying them. Synapses remodel, neurons turn over or undergo multi-day representational drift, biochemical assemblies degrade, and hardware nodes reboot.

Classical attractor networks and error-correcting codes explain how redundant copies preserve an internal state against local noise, but they conflate three physically distinct properties that decouple sharply under complete substrate turnover:

1. **Persistence:** whether a stored distinction remains recoverable in principle after microscopic carrier loss.
2. **Internal coherence:** whether surviving and newly replaced carriers agree with one another.
3. **External grounding:** whether internal consensus continues to correspond to the external physical world rather than drifting into a self-consistent hallucination.

This manuscript establishes the generalizable physical laws governing all three properties across complete carrier, parameter, and reader replacement, validates them directly on live wireless silicon hardware undergoing 100% rolling volatile-memory wipes, demonstrates decentralized membrane emergence and pure black-box multi-generation renewal alongside private episodic continuity, and tests the framework across three public mammalian electrophysiology archives—pairing positive biological discoveries with explicit, honest negative boundaries.

---

## 2. Exact Theoretical Principles & Generalizable Mathematics

### 2.1 Five-Compartment Availability–Fidelity–Turnover Paradox (Exact Two-Class Stability)
In a five-compartment birth–death renewal system tracking carrier availability $a$, stored fidelity $u$, expressive access $x$, external grounding $g$, and self-maintenance activity $q$, **protecting individual carriers too aggressively destroys collective fidelity**.  
- Under naive single-orientation scalar linearization, the critical self-copying threshold is $\alpha_c^{\mathrm{scalar}} = 0.229922$.
- Under exact two-class linearization tracking minority error classes separately, the true stability boundary drops sharply to **$\alpha_c^{\mathrm{2-class}} = 0.147535$** (ODE growth-rate checks match linearized Jacobian eigenvalues to $\le 3\times 10^{-10}$).
- **Physical mechanism:** Excessive local self-copying increases carrier availability $a^*$ (from $0.7744$ at $\alpha=0$ to $0.8599$ in the over-maintenance collapse regime) while suppressing turnover-driven peer error correction, causing stored fidelity $u$ and external grounding $g$ to collapse abruptly to $0$.

### 2.2 Waiting-Time Variability Trade-off and Identical-Marginal Temporal Grounding
- Varying waiting-time variability (coefficient of variation $c = \mathrm{CV}$) reveals an analytical trade-off between bursty quorum recruitment (favoring high $\mathrm{CV}$) and regular external reality-checking (favoring low $\mathrm{CV}$):
  $$g(c) = \frac{q}{2\rho \bar T}\left[1 - \left(1 + 2\rho \bar T c^2\right)^{-1/c^2}\right],$$
  matching continuous-time simulations to four decimal places: $g(0.1)=0.6051$, $g(1.0)=0.4800$, $g(2.0)=0.3180$.
- **Identical-Marginal Matched-Clock Grounding Law:** Even when every individual beacon's waiting-time marginal distribution is held **strictly identical** (alternating intervals $1.75$ and $0.25$ between a $98\%$ reliable and a $70\%$ reliable source), reversing solely which source precedes the long silent interval shifts steady-state grounding by $+16.94$ percentage points analytically ($0.4408$ vs. $0.2714$; Monte Carlo $0.4426$ vs. $0.2813$; equal-reliability control contrast $-0.0053 \approx 0$). A Bayes-optimal reliability-aware reader compensates $84.78\%$ of this temporal loss ($0.4408$ vs. $0.4150$).

### 2.3 Directional-Reset Identifiability: Reciprocal Coupling vs. Shared-Event Confounds
Observational correlation cannot separate genuine reciprocal write/read feedback between an expressive state and a memory store from a single shared state-dependent jump with zero directed pathways. Analytical shared-event decomposition proves that **directional physical resets** cleanly distinguish four architectures: isolated ($0 / 0$), write-only ($+ / 0$), read-only ($0 / +$), and reciprocal ($+ / +$) vs. a linkless shared state-dependent transition (which produces bidirectional non-zero responses even after all directed links are cut).

### 2.4 World Drift vs. Reader Drift, Autonomous Causal Threshold, and Semantic-Turnover Boundary
Distilled from *Renewal Program G* (`V132`), *SF4* (`V009`), and *Program M* (Vols 1–2, 7–9):
- **Distinguishing external world change from internal reader deterioration:** A sequence of rising errors can arise either because the environment changed or because the reader/actuator drifted. Under finite capacity and turnover rate $\gamma$, operational viability exhibits a sharp **turnover-coupled semantic information cliff**:
  $$S_{\mathrm{sem}}^*(\gamma) = 1 - h_2(e_{\max}(\gamma)),$$
  matched numerically across turnover rates $\gamma$ (mean absolute error $0.022$ bits; at canonical $\gamma=0.14$, exact $e_{\max}=0.2500$, $S_{\mathrm{sem}}^*=0.1887$ bits). Scrambling world-relevant mutual information collapses viability ($\Delta V_{\mathrm{rel}} = 1.000$), whereas scrambling an epiphenomenal twin carrying identical Shannon bits causes zero viability loss ($\Delta V_{\mathrm{epi}} = 0.000$).
- **Autonomous causal experimentation threshold:** Passive replay ($W'=WA$) and a causal-disturbance rival ($W'=WA'u$) are observationally indistinguishable under every single-outcome sequential policy (bounding passive counterfactual accuracy at $A_{\mathrm{cf}}^* \le 3/4$). Giving an online RL agent strictly raw two-observation reversal pairs under hidden disturbance persistence $\rho \in [0,1]$ produces autonomous switching to active reversal plus costly perspective maintenance precisely across the exact analytical threshold **$\rho_c = 0.435307$** ($0/12$ seeds at $\rho \le 0.20$, $2/12$ at $0.40$, $7/12$ at $0.45$, $11/12$ at $0.55$, and $12/12$ at $\rho \ge 0.75$; realized net payoff $+0.5551$ vs. exact $+0.5550$).

---

## 3. Live Physical Silicon Hardware Validation (FIT IoT-LAB Deployments 5–7)

To verify that persistence–coherence–grounding separation survives real radio jitter, packet drops, clock skew, and asynchronous microcontroller execution rather than simulation artifacts, three live 32-board wireless testbed deployments (STM32F103REY ARM Cortex-M3 + AT86RF231 2.4 GHz IEEE 802.15.4 transceivers, RIOT OS) were executed at FIT IoT-LAB Grenoble (Deployments 5–7, including `EXP_ID=465894` and `EXP_ID=466105`):

1. **100% Rolling RAM Wipes & Signed External Grounding Reversal (Deployment 6, Exp B, tail 3.8 s window, randomized budget-matched arms):**
   - Every board underwent complete volatile-RAM erasure on a rolling schedule while interacting strictly over real 2.4 GHz radio packets.
   - Internal radio consensus persisted cleanly across rolling 100% wipes, while external beacon manipulations flipped signed grounding:
     - **Normal environmental return:** $+0.6964$ (k1 mean $+0.5621$, k2 mean $+0.8306$)
     - **Inverted environmental return:** $-0.7309$ (k1 mean $-0.8936$, k2 mean $-0.5682$; Normal minus Inverted $= +1.4273$, unstratified permutation $p = 2/70 = 0.0286$)
     - **Blocked return link:** $+0.0185$ (internal consensus locks to arbitrary sign: k1 $-0.8969$, k2 $+0.9339$, zero net external grounding)
     - **Matched dummy return traffic:** $-0.1039$
     - **Low-budget arms:** Normal $+0.1664$, Inverted $-0.2959$
2. **Directional Physical Resets Separating Reciprocal Feedback from Shared Jumps (Deployment 6, Exp A):**
   - Isolated: `0.0000 / 0.0000` (Expr→Mem / Mem→Expr)
   - Writing pathway only: `0.1029 / 0.0000`
   - Reading pathway only: `0.0000 / 0.0972`
   - Reciprocal pathways: `0.1067 / 0.1011`
   - Reconnected control: `0.1068 / 0.1019`
   - Shared state-dependent jump (both directed links physically removed): `0.0160 / 0.0164`
3. **Autonomous Bad-Beacon Discovery (Deployment 6, Exp C):** Autonomous hardware workers identified the reliable beacon in $6/6$ runs (exact 95% CI $[0.5407, 1.0000]$) vs. blind/starved controls.
4. **Identical-Marginal Matched-Clock Grounding on Silicon (Deployment 7):** Confirmed the matched-clock temporal ordering grounding separation directly on live wireless hardware without changing single-beacon waiting-time marginals.

*Note on optional additional physical testbeds:* Solo-authored follow-up hardware tests, if warranted during exploration/consolidation, are strictly feasible on **FIT IoT-LAB**, **Georgia Tech Robotarium**, or **wide-area GossipSub** (e.g., 100% rolling node restarts across continents comparing 20% sparse environmental anchoring vs. unanchored drift, or physical-robot compartmentalized vs. well-mixed turnover). No wet-lab or human IRB experiments can be run.

---

## 4. Decentralized Emergence, Pure Black-Box Renewal, and Private Episodic Continuity

1. **Zero-Allocator Tragedy of the Commons vs. Spatial Membrane Compartmentalization (`t86`):**
   - Under strictly matched preparation energy across 32 paired batches, local two-bit readiness history beats budget-compensated fixed uptake by **$+5.41 \pm 0.11$ pp** ($44.14\%$ vs. $38.73\%$, $32/32$ batches; shuffled local drops to $14.94\%$).
   - Removing the central allocator in a **well-mixed unstructured pool** triggers a Tragedy of the Commons: selfish fixed-rate free-riders absorb packets relinquished by failed memory-bearing chains and drive memory lineages to **$0.0\%$ extinction** (free-riders reach $100.0\%$).
   - Introducing **spatial membrane compartmentalization** so relinquished resources stay within a lineage's local patch reverses selection completely: decentralized memory lineages sweep to **$97.85\%$ dominance** with **zero explicit memory reward**.
2. **Coupled Incremental Value of History (`t96`, Part B):**
   - Coupling all policies to identical physical draws, exact per-block quotas, and $+3\%$ fixed-budget compensation while shuffling past history *strictly conditional on the current noisy trace* ($24$ paired batches):
     - At $4\%$ sensor noise: 2-bit history achieves **$54.92\%$** unbroken 8-generation survival vs. $49.40\%$ fixed-compensated, $45.51\%$ current-only, and $45.45\%$ conditionally shuffled past (**$+9.47 \pm 0.09$ pp**, $24/24$ batches).
     - At $15\%$ sensor noise: 2-bit history achieves **$49.91\%$** vs. $42.43\%$ current-only and $39.22\%$ shuffled past (**$+10.69 \pm 0.10$ pp**, $24/24$ batches).
3. **Multi-Generation Pure Black-Box Behavioral Renewal (`t86`, `t96` Part C):**
   - Replacing 100% of all network weights and neurons strictly from observable external behavioral traffic (zero access to predecessor weights or activations) under $14\%$ readout noise causes unanchored teacher–student imitation to drift relentlessly: $100\% \to 73.4\%$ ($G=5$) $\to 53.2\%$ ($G=10$) $\to 13.6\%$ ($G=100$).
   - Adding **$20\%$ sparse ambient environmental verification** stabilizes pure black-box behavioral renewal indefinitely at **$86.3 \pm 3.1\%$ ($G=10$)** and **$82.0\%$ ($G=100$)**.
4. **Private Episodic Identity vs. Behavioral Rule Continuity & Retrospective Recalibration (`t102`, `t104`, `t112`, `t148`):**
   - **Forked Twin Successors across $G=20$ complete turnovers (`t104`):** Private episodes drawn once at $G=0$ are permanently excluded from all $G=1\dots 20$ ambient feedback ($6\%$ carrier flip/gen, $12\%$ readout noise). Both twins retain **$100.0\%$ identical perspective rules**, yet Twin A (5-copy majority-repair carrier) preserves **$93.0\%$ joint factual+commitment private episodic continuity** ($96.7\%$ factual, $96.1\%$ commitment, $94.3\%$ metacognitive, $66.8\%$ causal attribution), whereas Twin B (severed carrier) collapses to chance ($24.7\%$ joint, $50.0\%$ factual, $49.8\%$ commitment).
   - **3-Way Surgical Swaps (`t148`):** Forked surgical swaps at $G=12$ cleanly dissociate relational binding ($49.5\% \to 67.6\%$ no-replay rescue, facts spared at $89.3\%$), transplanted private content (tracking Donor Y at $67.4\% / 78.3\%$), and repair machinery ($70.9\% \to 50.7\%$).
   - **Zero-Shot Retrospective Recalibration (`t102`):** With raw sensory inputs 100% erased (pre-cue single-trace accuracy $49.8\%/50.3\%$), a 4-entry lookup table fails at $49.9\%$ on an unannounced secondary relation $S_2$, whereas an episodic-trace reader generalizes **zero-shot to $64.0\%$ on $S_2$** and survives inverted response mappings ($64.0\%$).
   - **Endogenous Multi-Memory Self-Calibration (`t112`):** Multiplying co-referenced traces cancels a shared hidden reference before any external cue ($50.0\% \to 57.25\%$ exact / $57.28\%$ MC at $K=2$, rising to $69.04\%$ as $K\to\infty$; symmetric-channel absolute null $50.0\%$ vs. $79.0\%$ relative parity; $96.5\%$ spectral cluster separation under conflict).

---

## 5. Mammalian Electrophysiology Validation Across Three Public Archives (Positive Signals + Honest Null Boundaries)

All neuroscience analyses use strictly public, peer-reviewed archival datasets with mouse-clustered nonparametric sign-flip or bootstrap tests and pre-specified negative controls:

1. **Inagaki et al. (*Nature* 2019, `doi:10.25378/janelia.7489253`) Motor-Cortex Optogenetics (`e392c`, 20 sessions, 6 mice, 3,932 control + 1,421 opto trials):**
   - Freezing a single pre-movement coding axis strictly *before* the go cue (eliminating post-cue motor confounds) shows that optogenetic delay silencing drops accuracy ($87.90\% \to 83.04\%$, $0/6$ positive, $p=0.03125$) and splits trials into rescued trajectories (rebounding to $+1.462$ pre-go vs. $+1.676$ control) vs. flipped attractors ($-0.538$ pre-go, $6/6$ negative, $p=0.03125$; rescued minus flipped $= +2.000$, $6/6$, $p=0.03125$).
   - The frozen pre-go-cue projection predicts subsequent optogenetically induced choice errors with mean held-out **AUROC $= 0.8844 \pm 0.0150$ across $6/6$ mice ($p=0.03125$)**—a direct in vivo instantiation of internally coherent yet externally misgrounded collective neural dynamics.
2. **Sylte Longitudinal Multi-Day Hippocampal CA1 Representational Drift (`part16_checks` / `e372`, 6 mice, 60 mouse-context-day cells):**
   - Day-0 split calibration baseline error is **$0.410$ spatial bins** (95% CI $[0.347, 0.472]$).
   - Across elapsed days, a **frozen Day-0 reader degrades sharply to $2.426$ bins** ($[2.175, 2.678]$, $+2.017$ excess error).
   - **Coordinate alignment** reduces error to **$0.631$ bins** (direct, closing **$89.05\%$** of the aggregate gap; per-mouse mean $88.08\%$, positive in **$6/6$ mice**, 95% CI $[78.6\%, 97.8\%]$) and **$0.626$ bins** (chained, closing **$89.26\%$**), compared to $0.446$ bins for supervised refitting ($98.21\%$) and **$4.076$ bins** for shuffled correspondences ($-81.8\%$).
   - *Honest boundary:* This proves spatial information persists across real multi-day drift even when a frozen readout fails; how biological downstream circuits acquire alignment correspondences without external labels remains open.
3. **Complete 42-Session Huszár et al. DANDI 001880 Strict Non-REM Hippocampal CA1 Benchmark (`t87`, `t99`, `t105`, 40/42 valid sessions, 8 mice):**
   - Protocol: 5 area+rate-stratified **0%-overlap disjoint neuron splits** per session, strict labeled `Non-REM` sleep filtering, and 1-to-1 population-activity quantile matching.
   - **Positive Result 1 — Global Disjoint-Population Ripple Alignment (`t87`):** Post-learning Non-REM sharp-wave ripples decode unrewarded probe positions across completely disjoint neuron groups at $25.62$ cm (closing $41.6\%$ of the chance-to-supervised gap), beating activity-matched non-ripple background by **$+2.37 \pm 0.53$ cm ($8/8$ mice, exact $p=0.00781$)** and shuffled ripples by **$+3.24 \pm 0.77$ cm ($8/8$ mice, $p=0.00781$)**, and strengthening globally from Pre to Post learning by **$+0.33 \pm 0.15$ cm ($7/8$ mice, $p=0.03125$)**.
   - **Positive Result 2 — Prospective Out-of-Sample Neural Prediction (`t99`):** Pre-probe ripple error-correction predictors fitted strictly on `Learning` predict held-out probe cross-population decoding gains conditional on awake error, baseline Pre error, firing rate, and non-ripple background: partial $r = +0.2169 \pm 0.0280$ ($8/8$ mice, $p=0.00781$; $+0.1336$ over shuffled, $8/8$), 8-fold LOMO OOS **$\Delta R^2 = +4.69 \pm 1.03\%$ ($8/8$ mice, $p=0.00781$)** ($+4.19\%$ over shuffled, $7/8$, $p=0.01562$), confirmed prospectively in **$4/4$ reserved confirmation mice ($+5.22 \pm 1.53\%$)** using frozen 4-mouse discovery weights.
   - **Two Crucial Honest Empirical Nulls (`t87`, `t105`):**
     1. *No selective reward-goal localization:* Goal$-$Control interaction is **$-0.02 \pm 0.26$ cm ($3/8$, $p=0.9375$)**—ripple enhancement acts globally across the spatial map rather than selectively rescuing reward goals.
     2. *Zero incremental behavioral occupancy prediction from frozen pre-probe SWR maps:* While mice express clear behavioral reward-zone preference ($+12.73 \pm 0.90\%$, $8/8$, $p=0.00781$) and `Learning` controls explain $39.55\%$ of unrewarded POST occupancy variance, adding a $6\times 6$ frozen pre-probe SWR map with zero POST neural spikes adds **zero OOS behavioral prediction** ($\Delta R^2_{\mathrm{gain}} = +0.03 \pm 0.38\%$, $p=0.9375$; partial $r = -0.018$, $p=0.602$).

---

## 6. Strongest Fair Rivals, Scope Boundaries, and Key References

- **Strongest Fair Rivals to Confront Directly:** (1) Classical Hopfield/attractor networks and static error-correcting codes (preserve coherence without grounding under turnover); (2) Well-mixed evolutionary/population models without spatial compartmentalization (collapse to free-rider extinction); (3) Unanchored teacher–student / behavioral-cloning imitation (drifts under cumulative readout noise); (4) Activity-rate, sleep-stage, and post-go-cue motor confounds in electrophysiology (eliminated via 1-to-1 quantile activity matching, strict Non-REM labeling, pre-go-cue frozen axes, and zero-POST-spike behavioral controls).
- **Explicit Scope Boundaries:** (1) Spatial membranes are prescribed compartments rather than chemically self-assembled vesicles; (2) DANDI 001880 disjoint subsets are recorded simultaneously over 4–5 hours (paired with Sylte multi-day drift to bridge temporal timescales, but longitudinal closed-loop ripple ablation remains future experimental work); (3) Quantum-foundations derivations (`GTT-QIN-008`) and human consciousness/qualia identifiability (`GTT-APP-005`) are deliberately excluded to keep this manuscript focused on universal classical/biological/hardware turnover physics.
- **Core Public References to Register:** Hopfield (1982) *PNAS* (`doi:10.1073/pnas.79.8.2554`); Inagaki et al. (2019) *Nature* (`doi:10.1038/s41586-019-0919-7`); Driscoll et al. (2017) *Cell* (`doi:10.1016/j.cell.2017.07.008`); Ziv et al. (2013) *Nature Neuroscience* (`doi:10.1038/nn.3329`); Huszár et al. (2022) *Nature* / DANDI 001880 (`doi:10.1038/s41586-022-05410-1` / DANDI:001880); Buzsáki (2015) *Hippocampus* (`doi:10.1002/hipo.22488`); Adjih et al. (2015) FIT IoT-LAB (`doi:10.1109/WF-IoT.2015.7389098`); Tsodyks & Markram (1997) *PNAS* (`doi:10.1073/pnas.94.2.719`); Pélissier (2026) Zenodo `10.5281/zenodo.25551918`.
