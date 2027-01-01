# Verification record — GTT-APP-006

This folder archives the imported quantitative verification artifacts for **GTT-APP-006** (*Temporal memory, complexity thresholds, and asymptotic scaling for quantum error correction under shared environmental disturbances*), sourced from `AI-MathPhys/environmental-memory-qec`.

## Contents

- [`metrics.json`](metrics.json) — 24 curated quantitative observations spanning the five-block mechanism ($d=3, 5$), fractional packing LP bounds, 1,000-round factorial/IS rarity study, blind Disjoint-Sublattice Composite EM + Fixed-Share Hedge benchmarks, asymptotic 2D rotated surface-code scaling through $d=13$, and Google Willow $d=29$ hardware strip replays.
- [`bounds.txt`](bounds.txt) — Exact rational Pauli/three-site transfer and sparse-probe certificate printout (`All checks passed.`).
- [`examples.txt`](examples.txt) — Exact verification transcript for the discrete small-code examples.
- [`../paper/main.tex`](../paper/main.tex) & [`../paper/main.pdf`](../paper/main.pdf) — Self-contained LaTeX source (with all 19 figures in `paper/figures/`) and locally compiled PDF verified via `pdflatex`.

## Hardware data provenance

All Google Willow hardware replay summaries derive from Google Quantum AI's public Zenodo archive ([doi:10.5281/zenodo.13273331](https://doi.org/10.5281/zenodo.13273331), CC BY 4.0) and the Breakwater burst catalogue. As stated explicitly in the manuscript, joint renewal–logical inference improves probabilistic log loss in 13/13 runs while a net logical-error advantage over mean-matched geometric controls on full hardware remains open pending fresh confirmatory runs.

## Automated review status

Cycle 1 Gemini-only (`agy --model auto`; Codex and Claude disabled) `paper-writer-orchestrator` finalize/editorial review (`local/nature-environmental-memory-qec`, 31 calls: 3 venue assessments + 28 section reviews) completed with verdict `REVIEWED` (`npj Quantum Information` / *PRX Quantum*). The full report—including an exact rational Python verification (`Fraction(1, 21)`) of Gemini's counterexample to Eq. (`eq:compress`) in Theorem 4—is archived in [`../review/report.md`](../review/report.md). Immediate solo-author, Theorem 1/Corollary 1, citation, and table/caption consistency fixes have been applied to `paper/main.tex` and recompiled cleanly to `paper/main.pdf`.
