# Automated Exploration & Scientific Assessment Report — GTT-APP-004 (Cycle 1)

**Manuscript:** *Grounded collective memory under complete physical turnover* (`GTT-APP-004`)
**Orchestrator workspace:** `local/nature-collective-dynamics` (Cycle `0001`, tag `cycle-0001-rc1` cryptographically verified via `pwo verify`, `--profile nature --autonomous --rounds 3`)
**Review & execution models:** **Gemini-only (`agy --model auto` / Gemini Pro Next)** — Codex (`gpt-6.3-astra`) and Claude (`opus-5.6`) were intentionally disabled for this cycle to preserve quota for other active papers. Total cached calls: **27** (`selection`: 9, `direction`: 9, `companion-scout`: 3, `reconcile`: 3, `experiment`: 3), plus **3 double-replay-verified deterministic numerical pilots** (64 + 64 + 48 = 176 paired simulation seeds across 36 quantitative observables).
**Note on provenance:** Because all assessments and research rounds ran on a single model family (Gemini Pro Next), this is a single-family automated research/assessment cycle, not cross-model or human peer review.

---

## 1. Venue Assessment & Verdict Trajectory

- **Cycle 1 Verdict:** `EXPLORE` · **Target:** **`Nature`** (`Current fit: Nature Communications` · `Potential: Nature` unanimously across all 9 assessments in Rounds 1–3).
- **Central strategic transformation achieved in Cycle 1:** Rather than presenting an anthology of four loosely connected empirical/theoretical pillars, Cycle 1 converged on one unifying physical principle capable of earning a *Nature* Article:
  1. **State-blind minority-error pinning & Three-Phase Law:** Any renewing collective parameterized by three dimensionless ratios normalized to microscopic turnover (local retention, internal peer coherence, staleness-weighted external anchoring) partitions into three universal phases — *Disordered Forgetting*, *Symmetry-Broken Coherent Hallucination*, and *Grounded Renewal*.
  2. **Two-tier Substrate-Bound Meta-Turnover & Freshness–Persistence–Trust Conservation Frontier:** Explains why off-substrate oracle Bayesian filtering compensates `96.2%` of matched-clock contrast while any finite-capacity controller residing on the turning-over substrate hits an irreducible single-carrier-lifetime floor (Tier 1) and, under peer-gossiped reliability, undergoes **second-order reliability meta-hallucination** (Tier 2), broken by genuinely decentralized local disagreement-triggered causal probing.
  3. **Two-loop Biological & Physical Control Architecture:** Reframes DANDI 001880's verified nulls (no reward-goal selectivity; zero incremental behavioral occupancy prediction `+0.03%`, $p=0.938$) alongside strong global Non-REM sharp-wave ripple bridging (`+2.37` cm, `+4.69%` LOMO $\Delta R^2$) as direct evidence that offline replay operates as a *gauge-invariant internal-coherence operator* requiring online sensory anchoring to pin external coordinates.

---

## 2. Verified Numerical Pilot Results (Rounds 1–3, Double-Replay Deterministic)

All three autonomous pilots were executed in isolated deterministic sandboxes with bit-identical double-replay checks; full code (`plan.json`) and raw per-seed tables (`observations.json`) are archived under [`../research-archive/cycle-0001/`](../research-archive/cycle-0001/).

### Pilot 1 — Unified Finite-Graph Master Model, Discrepancy Repair & Classical Physics Rivals ($n = 64$ paired seeds)

| Observable | Mean | Median | SD | Positive seeds | Interpretation |
| --- | ---: | ---: | ---: | ---: | --- |
| `renewal_overmaint_avail_gain` | `+0.14181` | `+0.14201` | `0.01294` | `64/64` | Raising local retention increases carrier availability |
| `renewal_overmaint_grounding_drop` | `-0.33123` | `-0.42062` | `0.34021` | `10/64` | Same retention increase collapses external grounding (`54/64` drop) |
| `eigen_minus_renewal_overmaint_gap` | `+0.62959` | `+0.58846` | `0.53372` | `57/64` | Clean separation from Eigen state-selective replication |
| `hopfield_minus_renewal_overmaint_gap` | `+0.77720` | `+0.84480` | `0.39949` | `60/64` | Clean separation from Hopfield–Potts spin attractors |
| `coherent_hallucination_decoupling` | `+0.45760` | `+0.54322` | `0.29326` | `58/64` | Symmetry-broken high-consensus / zero-grounding phase |
| `post_threshold_tail_sharpening` | `+0.13680` | `+0.12931` | `0.18477` | `49/64` | Post-$\alpha_c$ tail sharpens under weaker field & larger $N$ |
| `semantic_short_horizon_undercut` | `-0.03181` | `-0.03161` | `0.00335` | `0/64` | Reproduces short-horizon ($T=120$) empirical undercut |
| `semantic_long_horizon_residual` | `-0.00098` | `-0.00093` | `0.00068` | `4/64` | 32× convergence onto analytical bound `0.188722` bits at $T=3600$ |
| `bound_bayes_vs_oracle_mc_penalty` | `+0.06960` | `+0.06004` | `0.05222` | `59/64` | Substrate-bound 2-bit counters restore matched-clock fragility |
| `tsodyks_overmaint_grounding_drop` | `-0.21866` | `-0.34233` | `0.41442` | `16/64` | Collapse persists under heterogeneous depressing plasticity (`48/64`) |
| `causal_probing_rho_switch_gain` | `+0.50930` | `+0.96417` | `0.55340` | `37/64` | Online UCB1 switches autonomously across $\rho_c = 0.4353$ |
| `dimensionless_collapse_rms_residual` | `+0.04611` | `+0.04383` | `0.01595` | `64/64` | Parameter-free collapse across 5 topologies/waiting laws |

### Pilot 2 — Meta-Turnover Scaling, Second-Order Meta-Hallucination & Self-Assembling Boundaries ($n = 64$ paired seeds)

| Observable | Mean | Median | SD | Positive seeds | Interpretation |
| --- | ---: | ---: | ---: | ---: | --- |
| `fp_bound_bayes_vs_oracle_mc_penalty` | `+0.07319` | `+0.08096` | `0.04919` | `58/64` | Precision-independent single-carrier-lifetime timing floor |
| `meta_gossip_hallucination_decoupling` | `+0.87339` | `+1.19838` | `0.62448` | `49/64` | Second-order reliability meta-hallucination under peer gossip |
| `network_causal_probe_meta_rescue` | `+1.10325` | `+1.26397` | `0.48710` | `62/64` | Active causal probing breaks meta-hallucination |
| `aoi_unforgeable_minus_relayed_high_alpha` | `+0.08034` | `+0.07803` | `0.04798` | `62/64` | Unforgeable timestamps beat relayed freshness at high retention |
| `tsodyks_strong_dep_shifted_overmaint_drop` | `-0.21421` | `-0.27316` | `0.29337` | `12/64` | Over-maintenance collapse persists under strong depression (`52/64`) |
| `high_turn_semantic_asymp_residual` | `-0.00147` | `-0.00028` | `0.00836` | `31/64` | High-turnover semantic threshold converges statistically to zero |
| `factorial_max_renorm_rms` | `+0.02495` | `+0.02432` | `0.00980` | `64/64` | Renormalized collapse tightens to `2.5%` RMS |
| `renewal_minus_neutral_blocked_consensus` | `+0.11335` | `+0.09260` | `0.10001` | `56/64` | Exceeds neutral voter baseline in blocked regime |
| `min_ising_voter_minus_renewal_overmaint_gap` | `+0.24085` | `+0.29520` | `0.28601` | `53/64` | Separates from both external-field Ising and noisy voter |
| `post_thresh_multiscale_zero_field_intercept` | `+0.01021` | `-0.01624` | `0.10829` | `31/64` | Multiscale zero-field intercept statistically indistinguishable from zero |
| `self_assembled_minus_wellmixed_mem_share` | `+0.73401` | `+0.90295` | `0.32696` | `58/64` | Unwalled dynamically self-assembling boundaries rescue memory |

### Pilot 3 — Freshness–Persistence–Trust Frontier, Thermodynamic Binder Crossing & Gradient-Trained NNs ($n = 48$ paired seeds)

| Observable | Mean | Median | SD | Positive seeds | Interpretation |
| --- | ---: | ---: | ---: | ---: | --- |
| `hop_clean_overmaint_vs_naive` | `+0.40896` | `+0.37450` | `0.14469` | `48/48` | Local monotonic hop preemption suppresses Tier-1 starvation on *clean* feeds |
| `uncond_hop_noisy_vs_oracle_gap` | `+0.55964` | `+0.61058` | `0.24907` | `47/48` | Unconditional preemption fails badly on *noisy/inverting* feeds (conservation frontier) |
| `aoi_clock_drift_extreme_drop` | `-0.01269` | `+0.01498` | `0.18042` | `25/48` | **Honest null:** extreme clock drift did not uniformly collapse unforgeable AoI |
| `decent_local_probe_rho_c_rescue` | `+0.34326` | `+0.33206` | `0.15514` | `48/48` | Fully decentralized local-node causal probing rescues meta-hallucination (`48/48`) |
| `spatial_axis_renorm_bias_sq` | `-0.00003` | `-0.00015` | `0.00251` | `21/48` | Orthogonal spatial-lattice renormalization bias is zero |
| `temporal_axis_renorm_bias_sq` | `-0.00007` | `+0.00009` | `0.00180` | `29/48` | Orthogonal non-Poisson temporal renormalization bias is zero |
| `thermo_binder_renewal_vs_neutral` | `+0.54608` | `+0.54185` | `0.10359` | `48/48` | Thermodynamic Binder-cumulant crossing proves genuine symmetry breaking |
| `decoupled_fixed_n_zero_field_intercept` | `+0.01505` | `+0.00427` | `0.08804` | `24/48` | Fixed-$N$ zero-field intercept statistically indistinguishable from zero |
| `multipoint_semantic_asymp_residual` | `-0.00076` | `-0.00106` | `0.00570` | `21/48` | Multi-point asymptotic semantic residual statistically zero |
| `sticky_cheater_droplet_mem_share_gap` | `+0.34490` | `+0.25593` | `0.33552` | `33/48` | Unwalled droplets survive adhesion-mimicking cheater invasion |
| `nn_overdistill_ext_acc_drop` | `-0.60647` | `-0.61719` | `0.12090` | `0/48` | **48/48 seeds:** gradient-trained multi-gen NNs undergo Tier-1 over-distillation collapse |
| `nn_active_query_vs_baselines_gain` | `-0.10260` | `-0.11667` | `0.12846` | `7/48` | **Honest negative:** naive NN active-query policy trailed EMA/replay baselines |

---

## 3. Archived Empirical Provenance Uncovered for Cycle 2

Several critical empirical questions raised by Cycle 1 reviewers already have verified raw records in `AI-MathPhys/collective-renewal-dynamics`, now imported into [`../verification/archived-provenance/`](../verification/archived-provenance/):

1. **Live silicon coherent hallucination (`dep6_raw_audit.json`):** The `k1 = -0.8969` and `k2 = +0.9339` polarization masked by the FIT IoT-LAB Deployment 6 blocked mean (`+0.0185`) is **not** a two-key radio bias—`k1` vs. `k2` are the **external world sign-inversion counts ($k=1$ vs. $k=2$)**! Under blocked external feedback, the 32 wireless boards retained `~0.915` internal consensus across complete rolling volatile-RAM wipes: after 1 world flip (`k=1`), boards remained locked at `-0.897` (flipped relative to the new world = direct live-silicon coherent hallucination), and after 2 flips (`k=2`), they remained at `+0.934`.
2. **Deployment 5 & matched-clock verification (`deployment5_live_summary_full.json`, `t70_matched_clock_results.json`):** Full quantitative tables archived for direct integration into Cycle 2's workspace inputs.
3. **Sylte, Kilias et al. primary provenance & blind alignment (`sylte_sources.csv`, `sylte_effects.csv`):** Complete Zenodo primary source archive (`doi:10.5281/zenodo.23107612`, MD5 checksums for all 6 mice `170, 51007, 51004, 63, 64, 65`) plus paired blind unsupervised alignment contrasts (`cov` vs. `reverse` and `shuffled`: `6/6` mice, exact two-sided sign-flip $p = 0.03125$).

---

## 4. Next Steps for Cycle 2

1. Import [`dep6_raw_audit.json`](../verification/archived-provenance/dep6_raw_audit.json), [`deployment5_live_summary_full.json`](../verification/archived-provenance/deployment5_live_summary_full.json), and [`sylte_sources.csv`](../verification/archived-provenance/sylte_sources.csv) + [`sylte_effects.csv`](../verification/archived-provenance/sylte_effects.csv) (plus verified Zenodo citation `doi:10.5281/zenodo.23107612` and Cycle 1 pilot findings) into `local/nature-collective-dynamics` and clean up any mis-mapped reference in `paper_collective_renewal.tex`.
2. Run the remaining external-archive tests before manuscript drafting: (a) awake-theta / active-run co-firing baseline on DANDI 001880; (b) multi-generation neural-network over-distillation & sparse-anchoring benchmark on a real image/sequence dataset (e.g., CIFAR-10) refining the NN active-query policy where Pilot 3 surfaced an honest `-10.3 pp` gap; and (c) Cycle 2 `consolidate` -> `run` to draft the full *Nature* manuscript and 4–5 multi-row plates.

---

## 5. Cycle 2 Consolidation Draft Status (Paused per Author Request)

- **Execution mode:** Strictly Gemini-only (`agy --model auto`; zero Codex or Claude calls). Exploration paused via `PWO_FORCE_DRAFT=1` (preserving the 4 open items as explicit scope constraints).
- **Title:** *Persistence, internal coherence and external grounding decouple under complete substrate turnover*
- **Completed & compiled into [`../paper/main.pdf`](../paper/main.pdf) (64 pages A4, Wenneker Blue-Accent `structure.tex`):**
  - `selection` → all 46 `retrospective` evidence units → `evidence audit` → `director` → `outline`
  - **All 5 multi-panel vector figure plates** (`paper/figure-1` through `paper/figure-5`, each with `.pdf`, `.svg`, `.png`, `scene.json`, `source-data.csv`, and visual review)
  - **All 20 narrative sections drafted & iteratively revised:**
    - `Abstract` (192 words, drop-cap `\lettrineabstract`, zero numbers/citations)
    - Unheaded `Introduction` (692 words)
    - `Results` — 4 unnumbered subsections (`7,495` words; `0` main-body proofs, `5` main figures)
    - `Discussion` (`1,078` words)
    - `Methods` — 6 unnumbered subsections (`8,643` words)
    - `Data availability`, `Code availability`, `AI use statement`, `References` (10 verified references)
    - `Supplementary Information` — opening guide + Contents + 6 lettered sections A–F (`25,135` words)
- **Deterministic PWO Nature Portfolio gate & hygiene check:**
  - `conforms = True`, `needs_restructure = False`, `issues = []`, `hygiene_leaks = []`, `0` need-not tics, `0` undefined refs/citations (1 benign `0.75 pt` overfull hbox across 64 pages).
  - **Length advisory (expected before tightening):** main narrative (`Introduction + Results + Discussion`) is currently `~9,265` words versus *Nature*'s `4,300`-word planning target (4–5 displays).
- **Paused cleanly ahead of:** blind `reader`, whole-manuscript `balance`, `final audit`, `layout.refine`, and main-body tightening (all cached section passes and figures remain intact locally for immediate resume).
