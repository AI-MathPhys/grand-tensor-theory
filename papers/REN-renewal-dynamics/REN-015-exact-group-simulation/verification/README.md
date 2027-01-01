# Exact simulation of higher-order renewal networks

Start with the [research assessment](../research-archive/research-brief.md) for the model, literature, assumptions, proofs to check, pilot interpretation and proposed research programme. Open [the interactive results](explorer.html) in a browser for a comparison by group size, population and refresh interval. It runs offline with JavaScript enabled. The chart embeds summaries of the four supplied CSVs.

This is an exploratory study. Every timing here comes from a local Python implementation. No published simulator was timed. The simulated system allows all groups of a given size and uses increasing Erlang hazards. The results do not establish performance on an arbitrary hypergraph.

## Reproduce the analysis

Run these commands in the folder containing this README. The original environment used 64-bit Python 3.13.12 on Windows. Only the standard library is needed. Keep assertions enabled.

```sh
python -B pilot.py --validate --summary results.csv
python -B sensitivity.py --summary sensitivity.csv
python -B cohorts.py --validate --summary cohorts.csv
python -B path_checks.py
python -B cavity.py --summary cavity.csv
python -B build_explorer.py
```

The first five commands report or check the results. The last replaces `explorer.html` using the four CSV names above. The validation routines compare simulated first events with numerical integration on a six-person pool. The path diagnostics integrate the total hazard between meetings and check randomized mark ranks after repeated resets. These finite checks can detect some coding errors. They cannot establish exactness or independence.

## Generate fresh runs

The following commands preserve the original data by using separate output names. Each `--run` replaces the named file. Seeds are in the scripts and CSVs. Use the matching `--summary` command with the new filename to compare. To regenerate the charts for a new experiment, work in a separate copy of this folder and use the original CSV names there.

```sh
python -B pilot.py --run replay-results.csv
python -B sensitivity.py --run replay-sensitivity.csv
python -B cohorts.py --run replay-cohorts.csv
python -B cavity.py --run replay-cavity.csv
```

Elapsed times use `time.perf_counter()` and vary with machine and load. Time per accepted event is summarized by the median across runs. Proposal ratios pool counts. The survival comparison uses sample variance times mean elapsed time per replicate, with the direct method as reference. Compare the same estimand and the same system size.

| Input | Rows | Experiment |
|---|---:|---|
| `results.csv` | 192 | Scalar and product envelopes, six starts per configuration |
| `sensitivity.csv` | 240 | Effect of changing the refresh interval |
| `cohorts.csv` | 95 | Full weighted refresh, two cohort algorithms and a distinct-group comparator where feasible |
| `cavity.csv` | 16,000 | Individual survival, 4,000 replicates per estimator |

For trajectory files, `n` is the population, `k` is group size, `rep` indexes the initial condition, and `initial_seed` and `path_seed` control initialization and simulation. `epsilon` controls envelope refresh when varied. `events` counts accepted groups and `proposals` counts candidate times inside a window. `reads` counts candidate hazard tests, excluding table construction. `blocks` counts windows and `budget_stops` counts early refreshes. `collisions_seen` counts repeated labels detected before short-circuit rejection in product proposals. Scalar methods redraw repeated labels internally. For survival files, `estimate` is one estimator draw, `probes` counts auxiliary probes and `seed` controls the replicate. All files record elapsed `seconds`.

## Prototype limits

The cost argument in the assessment specifies a production implementation. The timed prototype uses cumulative sums with binary search and short lists for duplicate checks. It batches repeated resets until a window ends, then retains each participant's last reset. The proposed linear-in-group-size work bound assumes a linear-build alias table, indexed checks, a bounded pending list and the stated activity and collision conditions. [The alias implementation](alias_cohorts.py) uses a marker array and an ordered dictionary with one pending entry per participant. Its class lookup uses the standard expected constant-time dictionary model. The distinct-group dynamic program uses a different memory budget.

## Replay and diagnostics for v0.2.0

```sh
python -B replay.py
python -B diagnostics.py
python -B alias_cohorts.py
```

- [replay.py](replay.py) reruns all four experiments in temporary storage. It checks positive times and exact agreement of every other field in row order. All 16,527 rows matched in the recorded Python environment. Differences in floating-point implementations or random sampling across Python versions may change a path. The original elapsed times remain in the supplied files.
- [diagnostics.py](diagnostics.py) combines the first five analysis commands above. Compare its output with [diagnostics.txt](diagnostics.txt). The largest standardized first-event discrepancy was 2.066. The largest empirical CDF deviations were 0.03362 for times and 0.01798 for randomized group ranks. These are descriptive diagnostics across multiple comparisons.
- [alias_cohorts.py](alias_cohorts.py) checks table mass, hazard domination and the mean error budget to absolute tolerance `1e-12`, plus roster order, uniqueness and storage at refresh. The [twelve runs](alias-checks.txt) include small pools outside the sufficient collision condition. This implementation was checked separately and has no timing column. To collect a path, pass a callback as `emit` to `simulate`. The callback takes the time and the tuple of participant IDs.

## Check proposal work and Table 2

Run `python -B paired.py` in this directory. The [check](paired.py) enumerates small proposals for three group sizes, verifies expected draws and hazard reads, and compares the generated rows with [Table 2](../paper/paired-table.tex). Use `python -B paired.py --write` to regenerate the rows. It pairs [measurements](cohorts.csv) by initial seed and checks that the path seeds differ. Ratios use the time per accepted meeting within each start. Counts of reads and refreshes are pooled over accepted meetings. The median ratio can differ from the ratio of medians in Table 1.

## Rebuild the manuscript

The checked-in plot and tables allow a direct build with pdfLaTeX. To regenerate them first, use `python -B figures.py` in this directory with Matplotlib (tested with 3.10.8). This reads the recorded data and replaces `windows.pdf`, `cohorts.tex` and `survival.tex` under [paper/figures](../paper/figures/). For a fresh build use a copy of the folder.

```sh
cd ../paper
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

The working PDF has 12 pages, one figure and three tables. Compare numerical entries with the stored tables. PDF metadata and toolchains can change file hashes on rebuilding. [Provenance](../provenance.json) records the original PDF bytes and the repository's LF representation of text files.
