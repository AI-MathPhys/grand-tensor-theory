# Verification record — GTT-APP-004

This folder archives the verified numeric metric ledger, multi-series figure panel data, archived hardware/neuroscience provenance records, and Cycle 1 deterministic numerical pilot outputs for **GTT-APP-004** (*Grounded collective memory under complete physical turnover*).

## Contents

- [`metrics.json`](metrics.json) — 31 verified quantitative metrics extracted from Phases 36–75 of `AI-MathPhys/collective-renewal-dynamics` and validated through `pwo.evidence.extract`.
- [`panels.json`](panels.json) — 16 validated multi-series figure panel datasets with exact coordinates, uncertainties, axis labels, and provenance annotations (`pwo.nature.art.validate` clean).
- [`archived-provenance/`](archived-provenance/) — Primary archived records imported from `AI-MathPhys/collective-renewal-dynamics`:
  - [`dep6_raw_audit.json`](archived-provenance/dep6_raw_audit.json) — Raw Deployment 6 (`EXP_ID=466105`) shock-stratified ($k=1$ vs. $k=2$ world-inversion) audit confirming live-silicon coherent hallucination (`k1 = -0.8969`, `k2 = +0.9339`) across complete rolling RAM wipes.
  - [`deployment5_live_summary_full.json`](archived-provenance/deployment5_live_summary_full.json) — Full Deployment 5 live wireless hardware summary.
  - [`t70_matched_clock_results.json`](archived-provenance/t70_matched_clock_results.json) — Identical-marginal matched-clock temporal grounding results.
  - [`sylte_sources.csv`](archived-provenance/sylte_sources.csv) & [`sylte_effects.csv`](archived-provenance/sylte_effects.csv) — Primary Zenodo archive links + MD5 checksums (`doi:10.5281/zenodo.23107612`, 6 mice) and blind across-day alignment effect sizes ($6/6$ mice, $p=0.03125$).
- [`../research-archive/cycle-0001/`](../research-archive/cycle-0001/) — Complete Cycle 1 `paper-writer-orchestrator` (`local/nature-collective-dynamics`, cryptographically verified `cycle-0001-rc1`) assessments (`supervision.md`, Rounds 1–3 `selection.md`) and three double-replay-verified deterministic numerical pilots (`round-1-pilot`, `round-2-pilot`, `round-3-pilot`: 64 + 64 + 48 paired seeds across 36 observables).
- [`../review/report.md`](../review/report.md) — Structured Cycle 1 Gemini-only exploration and scientific assessment report.

## Citation lock

All 9 starter references in `local/nature-collective-dynamics` were verified live via Crossref and Zenodo APIs (`hopfield1982`, `tsodyks1997`, `ziv2013`, `buzsaki2015`, `adjih2015`, `driscoll2017`, `inagaki2019`, `huszar2022` `doi:10.1038/s41593-022-01138-x`, and `pelissier2026curvature` `doi:10.5281/zenodo.25551918`).

## Automated workflow status

Cycle 1 Gemini-only (`agy --model auto`; Codex and Claude disabled) completed cleanly with verdict `EXPLORE` (`Current fit: Nature Communications` · `Potential: Nature`) across 27 cached calls and 3 deterministic numerical pilots. See [`../review/report.md`](../review/report.md) for Cycle 2 priorities.
