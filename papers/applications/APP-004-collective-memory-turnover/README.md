# Grounded collective memory under complete physical turnover

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-004** · [Collective Memory](../../MEM-collective-memory/) · [Self-Organization](../../ORG-self-organization/) · [Renewal Theory](../../REN-renewal-dynamics/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** Human (Aurélien Pélissier) · **Verification** Evidence archived across Phases 36–75 of `collective-renewal-dynamics` (manuscript build in progress via `local/nature-collective-dynamics`)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature* | *Nature Physics* |

**First objective.** Establish the generalizable physical principles separating *persistence*, *internal coherence*, and *external grounding* of collective memory under 100% physical turnover of microscopic carriers, connections, and readers, validated across live wireless hardware (rolling RAM wipes), decentralized self-organizing collectives, and three public mammalian electrophysiology archives.

## Scope

Physical and biological collectives routinely retain accurate memories far longer than the lifetimes of their microscopic constituents—synapses remodel, neurons drift, biochemical assemblies degrade, and distributed nodes reboot. Classical error-correcting codes and attractor models conflate retaining an internal state with staying aligned to the external world. Building directly on the dynamical framework of [GTT-APP-003](../APP-003-collective-order-memory/), this flagship paper asks what physical laws govern lasting, externally grounded memory—both general behavioral rules and private historical facts—when every carrier and reader is continually replaced, without centralized allocators or privileged internal access.

## Proposed abstract

Physical and biological systems routinely retain accurate memories far longer than the lifetimes of the microscopic components that encode them, yet standard theories of error correction and attractor networks conflate retaining an internal state with remaining faithful to the external world. Here we establish a general theoretical, hardware, and empirical framework showing that memory under continual substrate replacement is governed by three physically separable properties: persistence (whether a distinction survives carrier loss), internal coherence (whether retained copies agree), and external grounding (whether internal consensus continues to correspond to external reality). Analytically, we show that over-protecting individual carriers suppresses turnover-driven collective error correction and collapses fidelity above a sharp boundary, that joint temporal ordering before silent intervals governs grounding even when single-source waiting-time distributions are held identical, and that distinguishing external world change from internal reader drift requires directional coupling or sparse environmental verification. We validate these laws directly on wireless microcontroller networks undergoing complete rolling memory wipes, showing that internal consensus survives total substrate erasure while inverting or severing the external return pathway reverses or extinguishes grounding, and demonstrating how directional physical resets separate reciprocal feedback from shared-drive confounds. Extending the theory to decentralized populations and multi-generation turnover, we show that spatial compartmentalization rescues memory from free-rider extinction without centralized allocation, that sparse ambient verification stabilizes pure black-box behavioral renewal across one hundred complete parameter replacements, and that private episodic identity cleanly separates from behavioral rule continuity across forked lineages and retrospective recalibration. Finally, across three public mammalian electrophysiology archives—motor-cortex optogenetics, multi-day longitudinal hippocampal drift, and forty-session Non-REM hippocampal ripple recordings—we identify coherent yet misgrounded pre-movement states, cross-day representational realignment, and global disjoint-population ripple bridging alongside sharp empirical null boundaries on goal specificity and behavioral prediction. Together, these findings define the general physical requirements for lasting, grounded memory in turnover-driven collectives.

## Core theoretical, hardware, and empirical pillars

1. **Universal laws of memory under turnover:** Formal Persistence–Coherence–Grounding trilemma; exact two-class availability–fidelity turnover paradox ($\alpha_c: 0.2299\to 0.1475$); waiting-time variability trade-off $g(c)$ ($0.6051, 0.4800, 0.3180$); identical-marginal matched-clock temporal grounding law (`T70`); directional-reset identifiability separating reciprocal coupling from linkless shared state-dependent jumps; turnover-coupled semantic information threshold $S_{\mathrm{sem}}^*(\gamma)=1-h_2(e_{\max}(\gamma))$ (`T152`) and world-drift vs. reader-drift separation (distilled from *Renewal Program G* and *Program M*).
2. **Physical silicon hardware proof (FIT IoT-LAB Deployments 5–7, 32 boards):** 100% rolling volatile RAM wipes every cycle; internal consensus persists while external beacon inversion reverses signed grounding ($+0.696\to -0.731$) and blocked return collapses it ($+0.019$, dummy $-0.104$); directional hardware resets separate reciprocal pathways ($0.1067/0.1011$) from shared linkless jumps ($0.0160/0.0164$); Deployment 7 confirms identical-marginal matched-clock grounding shift on silicon. *(Optional second solo-executable hardware testbed: GossipSub rolling-restart anchoring or Robotarium compartmentalization.)*
3. **Decentralized emergence, black-box renewal, and episodic vs. rule continuity:** Removing central allocators triggers Tragedy-of-the-Commons extinction ($0.0\%$) in well-mixed pools, while spatial membrane compartmentalization drives decentralized memory lineages to $97.85\%$ dominance with zero explicit memory reward (coupled fixed-budget 2-bit history gain $+9.47$ to $+10.69$ pp across $24/24$ paired batches); pure 100% black-box parameter turnover drifts to $13.6\%$ at $G=100$ unanchored yet stabilizes at $82.0\%$ ($G=100$) / $86.3\%$ ($G=10$) under $20\%$ sparse ambient verification; Forked Twin Successors across $G=20$ complete turnovers separate private episodic identity ($93.0\%$ vs. $24.7\%$) at $100\%$ identical behavioral rules, backed by 3-way surgical swaps, zero-shot retrospective recalibration ($64.0\%$ vs. $49.9\%$ lookup table), and endogenous $K$-memory self-calibration ($50.0\%\to 69.04\%$).
4. **Mammalian electrophysiology across three independent open archives (with honest null boundaries):**
   - *Inagaki et al.* motor-cortex optogenetics (6/6 mice): frozen single pre-go-cue coding axis predicts optogenetically induced choice errors at AUROC $0.8844$ (coherent yet externally misgrounded dynamics).
   - *Sylte* longitudinal multi-day CA1 drift (6/6 mice): frozen Day-0 reader degrades $+2.017$ spatial bins ($0.410\to 2.426$), while coordinate alignment recovers $89.1\%$ of the gap (vs. $4.076$ shuffled), proving spatial memory persists across real multi-day drift.
   - *Huszár* complete 40/42-session DANDI 001880 Non-REM CA1 benchmark (8 mice, 0%-overlap disjoint cell splits, 1-to-1 activity-matched controls): sharp-wave ripples bridge disjoint subpopulations ($+2.37$ cm vs. background, $+3.24$ cm vs. shuffled, 8/8 mice, $p=.00781$), strengthen globally Pre→Post ($+0.33$ cm, $p=.03125$), and prospectively predict held-out cross-population decoding gains ($+4.69\%$ LOMO OOS $\Delta R^2$, 8/8 mice; $+5.22\%$ in 4/4 reserved confirmation mice)—paired explicitly with two honest null boundaries (Goal$-$Control interaction $-0.02$ cm, $p=.938$; zero-POST-spike frozen behavioral occupancy $\Delta R^2=+0.03\%, p=.938$).

## Imported files and working artifacts

- [`research-archive/source-packet.md`](research-archive/source-packet.md) — Curated synthesis packet translating Phases 36–75 results into clean physical terminology.
- [`verification/README.md`](verification/README.md), [`verification/metrics.json`](verification/metrics.json), [`verification/panels.json`](verification/panels.json) — 31 verified metrics and 16 validated multi-series figure panel datasets (`pwo.evidence.extract` and `pwo.nature.art.validate` clean).

## Research and writing plan

- [x] Build curated source packet, verified metric registry (31 metrics), locked Crossref/Zenodo citations (9 refs), and 16 validated panel arrays (`inputs/panels.json`) in `paper-writer-orchestrator` workspace `local/nature-collective-dynamics` (`--profile nature`).
- [ ] Run Gemini-only Nature Portfolio target selection, scientific audit, and exploration/drafting cycles in `local/nature-collective-dynamics`, verifying whether a second solo hardware platform (wide-area GossipSub rolling-restart anchoring or Robotarium compartmentalization) materially strengthens the *Nature* case.
- [ ] Strip all internal phase/code identifiers (`T59`, `T70`, `E403`, `Phase 1–75`) into clean physical terminology and draft a 5-figure, ~3,800-word *Nature* Article with explicit negative controls and Supplementary Reproducibility Index.
- [ ] Keep all quantum-foundations derivations (`GTT-QIN-008`) and consciousness/qualia identifiability analyses (`GTT-APP-005`) strictly out of scope.

## Related papers and companion mathematical-physics studies

- [GTT-APP-003 · Temporal organization of interactions governs collective order and memory](../APP-003-collective-order-memory/)
- [GTT-APP-005 · Operational identifiability limits of self-models and conscious states](../APP-005-operational-self-identifiability/)
- [GTT-QIN-008 · Complex quantum theory from relational renewal under physical turnover](../../QIN-quantum-information/QIN-008-relational-renewal-complex-qm/)
- [GTT-MEM-001](../../MEM-collective-memory/MEM-001-correlated-renewal/), [GTT-MEM-003](../../MEM-collective-memory/MEM-003-renewal-by-reading/), [GTT-MEM-004](../../MEM-collective-memory/MEM-004-changing-reference-frames/), [GTT-MEM-005](../../MEM-collective-memory/MEM-005-autonomous-self-calibration/), [GTT-MEM-008](../../MEM-collective-memory/MEM-008-historical-information/)

## Source passages

- Companion synthesis: `Aurelien-Pelissier/tn-prx-latex/paper_collective_renewal.tex` and `collective_memory.tex` (Phases 1–75; `E372`, `E381`, `E383`, `E392`, `E402`, `E403`, `E412`, `E415`, `E420`, `E421`, `E428`, `E464`, `E468`).
- Foundational working notes: `renewal-geometry-private/latex_notes/Renewal_Program_G_Collective_Regeneration_V132.tex`, `SF4_V009.tex`, and `Renewal_Program_M_The_Renewing_Observer_V050_f1..f9.tex`.
- Reproducibility archive: `AI-MathPhys/collective-renewal-dynamics` (`PHASE_INDEX_P36_P60.md`).
