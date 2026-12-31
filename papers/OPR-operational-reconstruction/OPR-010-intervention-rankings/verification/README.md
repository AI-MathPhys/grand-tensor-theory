# GTT-OPR-010 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. Tested with Python 3.12.16 using only the standard library. All inputs are specified in the script. No network access or external data are required.

```sh
python verification/check.py
```

## Inputs and interpretation

The script enumerates both laws over all 64 six-bit histories. It checks each marginal of up to four bits and the second-window pairs conditional on the complete first window. It then verifies the contrast using only the signed follow-up statistic.

For the observation design, the script enumerates every feasible positive integer allocation in the two budgets. The worst-case variance assumes independent observations, known group frequencies and a triple probability in $[0,1/4]$ in each group. The budgets count follow-ups only.

A four-state recursion tests 40 horizons at each of four probabilities $p$. Given the past, the individual event probability is $2p$, each pair probability is $p$ and the triple probability ranges from zero to $p$. The objective is affine in that last probability, so the two endpoints suffice at each step. The candidate maximum after $n$ steps is $[(1-p)^n+(1-3p)^n]/2-(1-2p)^n$.

The continuous-time calculation sums a Poisson mixture of transition steps for the two proposed extremal rules at six deadlines, using $a=1$. Its maximum discrepancy should be below $10^{-13}$ and the last digits may vary by platform. This checks the value of the explicit rules. The argument for optimality is in the research record.

## Expected output

```text
World 1   first 38.00% vs 37.00%   by second 62.500% vs 59.375%   contrast +3.125%
World 2   first 38.00% vs 37.00%   by second 60.000% vs 61.875%   contrast -1.875%
All marginals on up to four bits and all conditional pairs agree.
Budget 25, costs (1, 1): optimal (+, -) = (13, 12), worst variance = 0.00046875
Budget 60, costs (1, 4): optimal (+, -) = (20, 10), worst variance = 0.00042844
Exact dynamic optimization agrees at 160 horizons and rates.
Continuous-time uniformization maximum discrepancy 4.16e-17
Peak advantage in either direction 7.4074%
```
