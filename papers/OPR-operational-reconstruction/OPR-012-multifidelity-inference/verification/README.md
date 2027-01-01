# Reproduce the finite example

From this directory run `python -B check.py` with assertions enabled. Only the standard library is needed. The checked run used Python 3.13.12. Compare stdout with [results.csv](results.csv). To save a fresh run, use `python -B check.py > fresh.csv`.

The script enumerates the four joint binary outcomes at each parameter, with both fair and fixed initial signs. It checks both marginals, the fair-source variance and the moments of the corrected evidence estimator at three continuation rates using fractions. It compares the analytic optimum with a 1,000-point grid. Entropy, optimization and printed summaries use floating point. No random seed or timing data are needed.

Each row contains the number of relays, coupling, prior mean omitted bits, disagreement probability, evidence, exact posterior mean, optimal constant continuation probability, evidence variance times expected cost and efficiency relative to an exact-only sample. See the [research record](../research-archive/README.md) for assumptions. At eight relays both rows give evidence 0.526004791 and posterior mean 0.630715648. Their disagreement probabilities are 0.026004791 and 0.5.

The calculation covers ten parameter settings. It does not test the missing network theorem, an actual runtime benefit or posterior inference on data.

## Conditional decisions

Run `python -B allocation.py` to compare constant, outcome-only and parameter-dependent continuation at the same budget. Run `python -B allocation.py --write` to regenerate [allocation.csv](allocation.csv). The script checks all outcomes with exact rational arithmetic before rounding the table. See the [derivation](../research-archive/local-corrections.md) for the meaning of the costs. This check covers the relay calculation only.
