# Reproducing GTT-REN-014 v0.2.0

[Paper](../paper/main.pdf) · [Research history](../research-archive/README.md) · [Checksums](../provenance.json)

Run the following commands in this directory. [Simulation](simulate.py) and [checks](check.py) use only the Python standard library. The recorded run used CPython 3.13.12. No external data are required.

```sh
python -B check.py
python -B simulate.py --output replay.csv
python -B check.py --compare replay.csv
```

The first command checks the archived [48 rows](runs.csv) and the printed Gamma results in [Table 1](../paper/main.tex). The second regenerates the paths from the seeds. The third checks each replayed row, with exact integer and label matches and floating-point tolerances of 1e-11 relative and 1e-12 absolute. The original replay matched byte for byte. The LF-encoded CSV SHA-256 is `1babc125fe693fc02b7c59a55d1abd3ed0228c16d328eaf4ad329c0fbaf9c118`.

## Additive prediction and analytic checks

From this directory run `python -B closure.py` with SciPy (tested with 1.17.1). The [script](closure.py) integrates the Gamma survival law, finds the self-consistent rate for each finite group size, evaluates the large-group limit and checks the rounded entries of [Table 2](../paper/closure-table.tex). Use `python -B closure.py --write` to regenerate that file. The script also checks example constants in the stationary and contraction arguments. These deterministic calculations add no simulation replicates.

## Protocol

- Partition 384 nodes into triples in each of 4, 8, 16 or 32 layers. Redraw any layer repeating a previous triple. Use replicates 0 through 2. The graph seed is `140000 + 100 * degree + replicate`.
- Start all ages at zero. Draw candidate times at rate `number_of_triples * limit / degree` and propose a uniformly chosen triple. For Gamma shape and rate 3, the normalized hazard is bounded by 3. The arithmetic mean has limit 3 and the product has limit 27. Accept with probability equal to the kernel divided by its limit. Accepted events reset exactly the three participating clocks. This is continuous-time thinning.
- The event seed adds 10000 for exponential controls, 20000 for Gamma additive and 30000 for Gamma product. The two unit-exponential rules give identical trajectories by design. The 48 rows represent 36 distinct streams.
- Discard 100 time units and observe 1200. Multiply the accepted count by three and divide by node count and observation time for the participation rate. Keep only gaps with both endpoints observed. Compute the two-sided empirical CDF distance at each node, then the median over nodes. Average short fractions (gap below 0.25) and lag-one covariances (gap at most one, separate paired means) over nodes. Average the resulting diagnostics over three replicates for each table row. Multiply covariances by 1000 for display.

## Checks and interpretation

Expect `Analytical and simulation checks passed.` and the target probability 0.0405054397448. At degree 32, the product results round to rate 1.0044, median distance 0.0242, short fraction 0.0400 and scaled covariance 0.659. The additive short fraction rounds to 0.1724.

The script enumerates short-window outcomes of independent refractory streams and the hidden-mark law, checks two-point exposure bounds at selected parameters, a matched-mean example, Gamma identities, graph degrees, seeds, rates, gap counts, control equality and all eight printed rows. These are consistency checks. They cannot prove the inequalities for all parameter values, certify stationarity after burn-in or establish independence from a small observed covariance. The three repeats do not support a precise scaling exponent.

## Figures and PDF

The two [vector figures](../paper/figures/) are included. To regenerate them, use [figures.py](figures.py) with Matplotlib 3.10.8 and NumPy 2.4.3 in a separate Python environment. It reads the stored rows and closed forms. The recorded build used MiKTeX 25.12 and pdfTeX 1.40.28. The bibliography is inline.

```sh
python -B figures.py
cd ../paper
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
```

Run in a disposable copy to preserve the supplied files. The build produced 33 pages without missing references or overfull boxes. Fonts, PDF timestamps and TeX versions can change the output bytes. Hashes in the record identify the checked files in Git.
