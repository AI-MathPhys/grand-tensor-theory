# Automated Editorial & Scientific Review Report — GTT-APP-006

**Manuscript:** *Temporal memory, complexity thresholds, and asymptotic scaling for quantum error correction under shared environmental disturbances* (`GTT-APP-006`)
**Orchestrator workspace:** `local/nature-environmental-memory-qec` (Cycle `0001`, `--profile nature --review-only`)
**Review models:** **Gemini-only (`agy --model auto` / Gemini Pro Next)** — Codex (`gpt-6.3-astra`) and Claude (`opus-5.6`) were intentionally disabled for this pass to preserve quota for other active papers. Total cached calls: **31** (3 venue-selection assessments + 28 section-by-section editorial/mathematical audits).
**Note on provenance:** Because all three selection perspectives and all 28 section reviews ran on a single model family (Gemini Pro Next), this is a single-family automated pre-submission audit, not cross-model or human peer review.

---

## 1. Venue Selection & Overall Verdict

- **Automated PWO verdict:** `REVIEWED` · **Unanimous Nature Portfolio target:** **`npj Quantum Information`** (aligning cleanly with the planned primary target ***PRX Quantum*** and alternative ***npj Quantum Information***).
- **Why *Nature* / *Nature Physics* are not recommended for the current draft:** All three lenses (Editor, Challenger, Specialist) agreed that the contribution is unambiguously quantum-information-native (removing stabilizer decoding, rotated surface-code suppression exponents, and Willow syndrome replays destroys the central advance), and that current Google Willow $d=29$ hardware strip replays show consistent probabilistic log-loss gains (`13/13` runs) but inconclusive net logical-error reduction (`614` repaired vs. `570` introduced; mean-matched geometric control achieves lower strip log loss and fewer failures at widths 5 and 7; `0` failures on `5,317` uncut shots).
- **Core strategic recommendation to raise impact:** Frame the Willow hardware findings *inside* the manuscript's own theoretical phase diagram—testing whether real superconducting noise occupies the stochastic-jitter and rarity collapse phase predicted by Theorem `thm:refractory` and Corollary `cor:rarity`, rather than presenting Willow as a disconnected negative appendix—and deploy the scalable blind Disjoint-Sublattice Composite EM + Fixed-Share Hedge decoder directly on public Willow surface-code memory datasets (which have nonzero uncut logical failures) while sharpening the quantitative ablation against companion single-channel renewal decoding ([GTT-APP-002](../APP-002-renewal-qec/), `doi:10.5281/zenodo.25613977`).

---

## 2. Critical Mathematical & Proof Findings (P0 — Verified)

The 28-section Gemini audit uncovered **genuine mathematical edge cases and one verified false inequality** that must be resolved before journal submission:

### P0-1. Verified counterexample to Eq. (`eq:compress`) in Theorem 4 (`thm:compress`, Compressed Renewal Guarantee) — **FIXED in `paper/main.tex` (matched to `population_bounds.py`)**
- **Bug found in prose:** The original manuscript prose defined $\delta(z,a) = |h_z(a) - \bar h_z(I_z(a))|$ (exit-hazard deviation only), claiming $\mathrm{TV}(P_{Z_{1:n}}, \tilde P_{Z_{1:n}}) \le (n-1)\mathbb{E}_\pi[\delta(Z,A)]$.
- **Exact rational counterexample (verified in Python):** Take $D_0 = D_1 = 3$, hazard $h_z = (1/2, 1/2, 1)$, buckets $I_{z,1} = \{1, 2\}$ and $I_{z,2} = \{3\}$, and horizon $n = 4$. Exit-hazard deviation vanishes identically ($\mathbb{E}_\pi[|h_z - \bar h_z|] = 0$), yet $P(0000) = P(1111) = 0$ while $\tilde P(0000) + \tilde P(1111) = \mathbf{1/21} \approx 0.047619 > 0$.
- **Root cause & code-verified fix applied:** Inspecting `study/population_bounds.py` (`bucket_cost_and_params`, lines 947–957) revealed that the verification code *already* implemented the exact one-step macro-state transition TV mismatch $\delta(z,a) = \frac{1}{2}(|h_z(a)-\bar h_z| + |s_z(a)-\bar s_z| + |\gamma_z(a)-\bar\gamma_z|)$ including within-bucket stay and boundary age-advance mismatch (for which the counterexample gives $\mathbb{E}_\pi[\delta] = 4/21$ and $(n-1)\mathbb{E}_\pi[\delta] = 12/21 \ge 1/21$). Updated Theorem 4, its proof, $B_* \to B_{\max}$, precomputation complexity $O(D_{\max}^3) + O(KD_{\max}^2)$, and Statement (2)'s stationary-flux proof in `paper/main.tex` to match the exact, code-verified theorem.

### P0-2. Theorem 1 (`thm:gain`) quiet-tie edge case & Corollary 1 (`cor:rarity`) domain — **FIXED in `paper/main.tex`**
- **Bug found:** Under the stated tie-breaking rule $\operatorname{sgn}(0) = +1$, any word $x_3$ with $c_0(x_3) = 0$ and $c_1(x_3) < 0$ gave $q(r) = 0$ and $b(r) > 0$, contradicting Statement (3)'s strict condition $c_0(x_3)c_1(x_3) < 0$, Statement (4)'s sum for $B_*$, and the proof's claim $\tau(r) \in (0, 1)$.
- **Fix applied:** Updated conflict-word definition to $\operatorname{sgn}(c_0(x))c_1(x) < 0$, updated $\tau(r) \in [0, 1)$ in Theorem 1 and its proof, relaxed Corollary 1 to $\alpha_{Q|B} \ge 0$ (covering catastrophic $O(1)$-error bursts), and labeled $\lambda^* = \alpha_Q - \alpha_{Q|B}$ accurately as a *sufficient* asymptotic rarity suppression cutoff.

### P0-3. Theorem 3 (`thm:growth`, Unbounded State Complexity) — **FIXED in `paper/main.tex` (matched to `population_bounds.py`)**
- **Bug found in prose:** The original proof sketch wrote a monopole slot encoding (`w_1^m` vs. `w_0^m`) whose cumulative log-likelihood drift violated posterior monotonicity across competing prefix slots.
- **Root cause & code-verified fix applied:** Inspecting `study/population_bounds.py` (`verify_growing_family`, lines 744–892) showed the actual integer-certified construction uses **zero-net-drift balanced UP/DOWN dipole pairs** (`up_blk` followed by `dn_blk` for $\sigma_j=1$ vs. neutral `fl_blk` pairs for $\sigma_j=0$, framed by balanced half-strength baseline/restoration slots), producing isolated positive peaks strictly at chosen ages $a_j = 2jW$. Updated Theorem 3 and its proof in `paper/main.tex` to state the exact dipole proof, qualify $\Omega(n/\log n)$ explicitly as worst-case over the alternating renewal family, and distinguish exact integer verification of $k \in \{2,3,4,5\}$ instances from the asymptotic proof.

### P0-4. Theorem `thm:refractory` (Stochastic-Dwell Jitter Collapse) — **FIXED in `paper/main.tex`**
- **Fix applied:** Distinguished latent-history oracle posterior $\tilde h_t = \PP(Z_t=1 \mid Z_{-\infty:t-1})$ from observation posterior $h_t^* = \PP(Z_t=1 \mid X_{-\infty:t-1})$ via Bayes-risk monotonicity ($R_{\mathrm{Bayes}}(X_{-\infty:t-1}) \ge \E[R_{\mathrm{Bayes}}(\tilde h_t)]$), renamed likelihood symbols $(A,B,C,D) \to (\ell_{00},\ell_{01},\ell_{10},\ell_{11})$ and $S(m) \to S_{\mathrm{dwell}}(m)$ to remove symbol collisions, clarified that the $(2D_{\min})$-state filter applies a safe blind Bayes mixture on lumped exit-boundary blocks, and removed the rhetorical-question opener and script filename.

### P0-5. Theorem `thm:bridge` (Logical-Risk Regret Bridge) & Lemma `lem:cycle` — **FIXED in `paper/main.tex`**
- **Lemma `lem:cycle`:** Renamed initial distribution $u \to \pi_0$ to eliminate collision with exterior background error probability $u > 0$, and narrowed "sharp uniform floor" to "weighted floor".
- **Theorem `thm:bridge` & `thm:hedge`:** Framed `thm:hedge` explicitly as an adaptation of Herbster & Warmuth (1998), and added explicit hypotheses to `thm:bridge` stating shared normalized two-regime emission marginals $(q_0^{\mathrm{obs}}, q_1^{\mathrm{obs}})$, non-adaptive comparator sequence $e_{1:T}$, and exact Bayes-optimal decoding $R_t$.

---

## 3. Numerical, Table, and Presentation Discrepancies

### Fixed directly in `paper/main.tex` (and recompiled to `paper/main.pdf`)
1. **Solo authorship & clean framing:** Replaced `AI-MathPhys Collaboration` / `AI-MathPhys Research Program Report & Manuscript` with `Aurélien Pélissier` / `Grand Tensor Theory (GTT-APP-006)`, removed the rhetorical-question title (`How Much History Is Worth Keeping?`) and Introduction rhetorical question, updated `\bibitem{renewal_qec}` to cite the finalized Zenodo preprint (`doi:10.5281/zenodo.25613977`), explicitly distinguished shared environmental bursts from companion single-channel renewal memory, and connected the Willow strip outcomes to the paper's stochastic-jitter and rarity phase diagram in the Abstract.
2. **Table `tab:rarity` (Section 10):** Fixed order-of-magnitude comparison from "$6.3$--$10.4$ orders relative to crude MC and $3$--$4$ orders relative to Ville's martingale" to the exact values across all seven resolved rows (`4.7–10.4` vs. crude MC, `6.3–10.4` for $\alpha \le 10^{-4}$; `3.6–7.0` vs. martingale), distinguished the martingale false-alarm bound $0.01$ from the crude MC break-even prior $\pi^* \le 2.82\times 10^{-2}$ at $d=7, \alpha=10^{-2}$, and flagged the 1–2-hit rows ($\mathrm{ESS} \le 1.5$) as under-sampled.
3. **Section 13 (`learned_decoder`):** Fixed 0-based sublattice indexing ($j = 0, \dots, m-1$) to match $\mathcal E = \{0, 2, 4, \dots\}$ and specified `$4m$ parameters per latent state` and the 1D nearest-neighbor assumption.
4. **Section 20 (`Willow Finding 1`):** Corrected `$935,283.3 \to 934,770.2$` to *reduction in negative log-likelihood* (matching Table `tab:willow_z` sign conventions) and noted that all three models overpredict late forward, backward, and lag-2 coincidences.
5. **Section 22 (`fig:willow_gate` & `fig:willow_lat`):** Corrected `fig:willow_gate`B caption from sweeping "$20\times$" across $m=2$–$4$ to exact Table values ($5.3\times$–$7.7\times$ at $m=2$, $9.4\times$–$14.7\times$ at $m=3$, $20\times$ at $m=4$), renamed "SNR separation margin" to "threshold separation margin", removed internal `.py` filename from caption, and fixed capitalization typo `"observations. Untrimmed"`.

6. **Factorial Table (`tab:factorial`, Section 9):** Reconciled Item 1 (`44–62` out of `2,048` at $d=7$, matching Row 2 `143 -> 82/81`) and Item 3 (qualified mismatched fixed-duration harm specifically to post-cessation `live_deadline_1000`, while explicitly noting Row 5's pre-cessation finite-truncation trade-off where fixed commitment achieved `100–102` vs `112` hard-MAP `Geom/Geom` and `104` `Soft`).

7. **Declarative headings, Table 1, Section 17, & Appendix Reproducibility cleanup:** Replaced all 8 rhetorical-question headings in Section 7 with declarative headings, stripped raw `.py`/`.csv`/`.json`/`.md` filenames from Table `tab:ledger`, Table `tab:surface_cert`, and Section `Reproducibility and Independent Verification`, replaced undefined "$0.0000/d$" at `0 vs 0` errors (`d=11, 13` fixed $O(1)$ patch) with honest Monte Carlo resolution wording, and disambiguated "$d$ stabilizer rounds per block" from logical error rates $R_{\mathrm{HMM2}}, R_{\mathrm{ren}}$ in Section 17.

### Remaining open polish items for final journal submission
- **Latency & small-count statistics (Sections 14 & 17–20):** Reconcile bare `CompK4` median latency (`43.7` $\mu$s at $d=7$ vs `36.6` $\mu$s at $d=9$), specify CPU platform and whether MWPM matching is included, and add confidence intervals for small-count $d=13$ comparisons (`10` vs `23` vs `26`).
- **Private citation removal & venue formatting:** Replace the private communication `\cite{kimscan}` with a public citation or self-contained archived detector specification before journal submission, and apply the target journal's exact class file (PRX Quantum two-column REVTeX vs. npj Quantum Information `Results`/`Methods` layout).

---

## 4. Cycle 2 Consolidation & Writing-Coherence Audit (`cycle-0002-rc1`)

After consolidating [paper/main.tex](../paper/main.tex) (tightened ~240-word Abstract, 4-paragraph 598-word narrative Introduction, zero `.py`/`.csv`/`.json`/`.md` filename leaks, section-to-section bridges, and a cohesive 945-word `Discussion, Scope Boundaries, and Phase-Diagram Synthesis` section housing `Table~\ref{tab:ledger}`), a Cycle 2 Gemini-only `--review-only` audit (`local/nature-environmental-memory-qec`, cryptographically verified `cycle-0002-rc1`, 31 Gemini calls) confirmed:
- **Zero remaining P0 proof errors** across Theorems 1, 3, 4, `thm:bridge`, and `lem:cycle`, and **zero filename leaks or pass-2 LaTeX warnings**.
- **Pacing & length alignment:** Introduction (`598` words, target `450–675`) and Discussion (`945` words, target `540–990`) now match publication pacing cleanly (total section edit suggestions dropped from `206` in Cycle 1 to `192`, with the bulk of remaining flags purely due to `split_existing` expecting literal Nature `Results`/`Discussion` headings rather than PRX Quantum numbered sections).
- **Two Cycle 2 wording refinements applied immediately:** Fixed the $\lambda < \lambda^*$ phrasing in Discussion Paragraph 1 (*rarity exponent below the asymptotic cutoff*, i.e., episode prior decaying more slowly than $e^{-\lambda^* d}$) and aligned `Table~\ref{tab:ledger}` Row 8 directly with the complete Willow findings (`13/13` log-loss gains, inconclusive net strip logical savings vs. mean-matched geometric control, `0` uncut failures on `5,317` shots).

## Nature Portfolio Atlas/Wenneker 4-Section Restructuring (Post-Cycle 2)

- **Template & architecture migration:** Migrated `paper/main.tex` from the imported 9-section generic `article` working paper into the canonical Nature Portfolio Atlas/Wenneker Blue-Accent template (`paper/structure.tex`, `a4paper`, `XCharter`/`mathpazo`, centred `\lettrineabstract`, superscript `natbib`) and the 4-section main body (`Introduction` → `\section*{Results}` [5 unnumbered subsections, 6 main figures `Fig. 1`–`Fig. 6`, concise theorem statements, `0` main-body proofs] → `\section*{Discussion}` [with `Table 1`] → `\section*{Methods}` [4 subsections] → Data/Code availability & AI use statement → References) followed by `\clearpage \appendix` **Supplementary Information** (Wenneker banner, opening guide, single-page Contents, and lettered Sections A–F preserving all 18 verified formal proofs, all 11 detailed supplementary tables, and all 13 remaining figures as `Supplementary Fig. S1`–`S13`).
- **Deterministic PWO Nature architecture & hygiene audit:** Verified directly with `pwo.nature.style.audit_imported` and `pwo.hygiene.scan_artifacts`:
  - `conforms = True`, `needs_restructure = False`, `issues = []`, `hygiene_artifacts = []`
  - Section distribution: `Abstract` (226 words), `Introduction` (604 words), `Results` (4,117 words; 72.4% of main narrative), `Discussion` (966 words; 17.0%), `Methods` (562 words), `Supplementary Information` (15,505 words); `0` main-body proofs, `6` main figures.
  - Clean 3-pass `pdflatex` compilation (A4, zero undefined references/citations, zero Overfull hbox, zero hyperref bookmark warnings).
