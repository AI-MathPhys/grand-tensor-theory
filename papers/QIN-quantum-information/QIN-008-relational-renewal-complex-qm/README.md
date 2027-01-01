# Complex quantum theory from relational renewal under physical turnover

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-008** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Collective Memory](../../MEM-collective-memory/) · [Applications](../../APP-applications/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** Human (Aurélien Pélissier) · **Verification** Analytic derivations and machine-precision numerical counterexample audits archived in Phases 42–74 of `collective-renewal-dynamics` (no journal review recorded)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Physical Review X* / *PRX Quantum* |

**First objective.** Derive complex quantum state-space geometry ($p=2$, shared complex structure $J^2=-I$, Bloch ball $B^3$, $SO(3)$ reflections, Barnum–Hilgert Jordan closure, and the Born rule) purely from the operational requirement that locally invisible relational information remain usable across continual, interchangeable replacement of physical carriers and readers.

## Scope

Why does quantum theory use complex Hilbert spaces rather than real, quaternionic, octonionic, or general $L^p$ state spaces? Operational reconstructions typically posit abstract tomographic or information-processing axioms. This paper sits inside **QIN** as the foundational quantum-geometry counterpart to the applied *Nature* Portfolio papers in [applications](../../APP-applications/), asking what state-space geometry is forced by relational persistence under complete physical turnover—and pinpointing the exact counterexamples whenever any premise is relaxed.

## Proposed abstract

Why physical systems are described by complex Hilbert spaces rather than real, quaternionic, octonionic, or general $L^p$ state spaces remains a central foundational question in physics. Operational reconstructions typically derive quantum theory from abstract information-theoretic axioms or multi-party tomographic postulates, leaving open whether a single physical requirement on how records survive material change suffices. Here we show that requiring locally invisible relational information to remain usable across continual, interchangeable replacement of physical carriers and readers uniquely selects complex quantum geometry within a declared finite-dimensional operational arena. First, continuous linear handover of a phase relation through zero amplitude incurs an exact $L^p$ peak distortion $\min\max_t \kappa_p(M(t))=2^{|2/p-1|}$ that vanishes uniquely at $p=2$, while operational mixture consistency eliminates nonlinear $L^p$ swaps if and only if $p=2$. Second, although a locally invisible real bipartite relation survives arbitrarily many coherent swaps intact, local calibration extraction obeys the sharp visibility bound $V_n\le\prod_i\sqrt{1-d_i^2}$, cleanly separating physical retention from local accessibility and exposing exact capacity-bypass thresholds. Third, in four real dimensions, successive rank-2 plane readers preserve hidden relational visibility by the exact isoclinic principal-angle law $g(E,F)=\cos(\alpha-\beta)$, forcing interchangeable readers onto a single common orthogonal complex structure $J^2=-I$ (spontaneously selected under local failure rerouting while adiabatic parallel transport prevents alignment-induced amnesia) whose plane reflections directly generate the Bloch sphere, 3-ball $B^3$, and full $SO(3)$. Fourth, explicit Clifford reflection constructions over $\mathbb C$, $\mathbb H$, and $\mathbb O$ prove that isoclinic renewal combined with single-elementary-contact completeness uniquely isolates complex quantum mechanics ($d=4, B^3, SO(3)$) over real, quaternionic ($SO(5)$), and octonionic ($SO(9)$) alternatives—with explicit multi-contact counterexamples on $B^5$ and $B^9$ showing why bare persistence alone is insufficient—while unpaired sequential filter composition reconstructs Barnum–Hilgert Jordan closure from unlabeled operational statistics and POVM Dutch-book coherence forces the Born rule. Finally, extending the renewal cut to multi-reader broadcasting derives an exact complementarity threshold between private relational visibility and public actual occurrence that separates global classical gluing from objective registration by a universal ratio $K_{\mathrm{occ}}/K_{\mathrm{glue}}=8.64$.

## Core theorem spine and explicit counterexample boundaries

1. **Euclidean norm selection ($p=2$) & extraction–retention bound (`Props 11, 13, 14`, `T93`, `T94`, `T98`):** Peak linear distortion $2^{|2/p-1|}$ and nonlinear affine mixture defect $|1-2^{1-2/p}|$ vanish uniquely at $p=2$; bipartite $\rho_\pm=(I\pm Y\otimes Y)/4$ survives coherent swaps ($V=1$ across 20 generations) yet decays under local extraction as $V_n\le\prod_i\sqrt{1-d_i^2}$ (0/1,000 random real Kraus violations), bounded by explicit auxiliary-carrier and Haar $O(4)$ turnover counterexamples.
2. **Spontaneous common complex structure $J^2=-I$ & $SO(3)$ reflections (`Props 22–24`, `T100`, `T101`, `T114`):** Exact isoclinic visibility $g(E,F)=\cos(\alpha-\beta)=\max(|x\cdot x'|,|y\cdot y'|)$ ($2.19\times 10^{-13}$); local failure rerouting ($p_{\mathrm{fail}}\ge 0.05$) snaps the sparse 3-reader obstruction onto one $J^2=-I$ ($0.368\to 1.000$); adiabatic parallel transport resolves Alignment-by-Amnesia ($V_{\mathrm{orig}}=0.577$–$0.677$ vs. $0.000$); plane reflections $R_y=2P_y-I$ generate $S^2, B^3, SO(3)$.
3. **Division-algebra classification & blind Jordan–Born reconstruction (`T108`, `T115`, `T120`, `T141`, `T149`):** Explicit $4\times 4$ ($\mathbb C$), $8\times 8$ ($\mathbb H$), and $16\times 16$ ($\mathbb O$) Clifford reflections + single-elementary-contact completeness ($\dim\ker(r_y r_z-I)=n-2=1\Leftrightarrow n=3$) isolate Complex QM ($6/6$) vs. $SO(5)$ ($\max\ker=3$) and $SO(9)$ ($\max\ker=7$), paired with explicit $k=2$ ($B^5$) and $k=4$ ($B^9$) multi-contact counterexamples; unpaired filter composition yields Barnum–Hilgert Jordan closure ($\le 6.54\times 10^{-13}$) rejecting PR-Box and $L^4$; trine POVM Dutch-book eliminates $d=2$ non-Born probabilities to force the Born rule and tetrahedral SIC-POVM Urgleichung.
4. **Public occurrence, sheaf gluing, and rolling code horizons (`T109`, `T117`, `T126`):** Exact Wigner–Friend cut $V_W^2+D_E^2=1$ ($K_{\mathrm{occ}}\approx 20.8$); universal $8.6439\times$ separation between classical sheaf gluing ($C_F=\max(0,\sqrt{2}V-1)$) and Wigner visibility extinction; finite-$N_F$ Holevo orientation floor $\pi^2/(N_F+2)^2$; $[[5,1,3]]$ perfect-tensor rolling 2-of-5 lossless turnover vs. 3-of-5 horizon collapse.

## Research and writing plan

- [ ] Curate a pure foundational-physics source packet from `paper_persistent_self.tex` (§2) and `grantensor_bridge.tex` (strictly excluding neuroscience, consciousness, and quantum-gravity side results).
- [ ] Audit exact positioning against Hardy (2001), Chiribella–D'Ariano–Perinotti (2011), Barnum–Müller–Ududec (2014), Masanes–Müller (2011), and Renou et al. (*Nature* 2021).
- [ ] State all declared finite-dimensional premises and remaining open questions explicitly (unconditional composite tensor tomography, actual occurrence selection, global sign $J\mapsto -J$, and absolute scale $\Lambda$).

## Related papers

- [GTT-QIN-001 · Optimal reset times and the quadratic cost of quantum memory](../QIN-001-causal-quantum-stopping/)
- [GTT-QIN-005 · Static factorization rank versus sequential quantum memory](../QIN-005-sequential-quantum-memory/)
- [GTT-QIN-007 · Predictive Screens and Reconstruction of Quantum Information](../QIN-007-predictive-screens/)
- [GTT-APP-002 · Temporal memory and the information required for optimal quantum error correction](../../APP-applications/APP-002-renewal-qec/)
- [GTT-APP-004 · Grounded collective memory under complete physical turnover](../../APP-applications/APP-004-collective-memory-turnover/)
- [GTT-MIC-006 · Autonomous Realization of Repeated Quantum Instruments with Record-Dependent Material Replacement](../../MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/)

## Source passages

- `Aurelien-Pelissier/tn-prx-latex/paper_persistent_self.tex` (§2) and `grantensor_bridge.tex` (Propositions 1–24; `T88`, `T93`, `T94`, `T98`, `T100`, `T101`, `T108`, `T109`, `T114`, `T115`, `T117`, `T120`, `T126`, `T141`, `T149`).
- Reproducibility archive: `AI-MathPhys/collective-renewal-dynamics`.
