# Experiments and arithmetic checks

The twenty completed research rounds each had a computational or exactly solvable branch. Their frozen diagnostic records contain no executed numerical job. The arguments and proposed tests remain in the [round inventory](../inventory.md). There is no claim of an empirical benchmark or laboratory validation.

The outputs below were generated during archival replay. Run the commands from this directory with Python 3.10 or later. Only the qubit sweep requires NumPy. The replay used NumPy 2.4.3. There are no random seeds.

| Command | Output | Interpretation |
|---|---|---|
| `python ../earlier/pilot/search.py` | [Five parameter pairs](qubit-sweep.txt) | Exploratory floating-point partial-transpose test on a two-emission qubit channel. Compare eigenvalues and matrices up to floating-point precision. |
| `python ../earlier/storage/verification/check.py` | [Results](dimension-checks.txt) | Rational tests of five dimensions, six clock windows and a qubit witness. See the [original qualification](../earlier/storage/verification/README.md). |
| `python ../earlier/selection/verification/check.py` | [Results](interval-checks.txt) | Rational interval and integer square-root checks of the published constants. |
| `python population.py` | [Scope audit](population.txt) | New arithmetic check of the archived population witness at k = 1 and the two replacement coefficients. No new detector search or experiment was run. |

The archived population proof uses an upper bound of 0.641 on a root mean square distance. The scalar calculation gives 0.0358184352 as a lower estimate for the event probability if the assumed inequalities hold. It does not test the channel, calibrate an instrument or prove the reduction to scalar inequalities.
