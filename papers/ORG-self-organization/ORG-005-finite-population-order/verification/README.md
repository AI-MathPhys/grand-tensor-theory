# GTT-ORG-005 · Single-edge phase test

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The calculation uses deterministic sparse linear algebra. It requires no external data.

```sh
python3 verification/check.py
```

## Inputs and checks

Use two blocks at each end of one edge with $\eta=0.5$, $g=1$ and $b=12$. At $\kappa=0.1$ and $\delta=-0.25$ compare three imposed offsets. For every generator, check positivity of the update probabilities, zero column sums to $10^{-12}$ and strong connectivity. Pin one component, solve for the stationary law, normalize and check positivity and a maximum residual below $10^{-12}$.

The moments at zero and ninety degrees must agree to $10^{-12}$. The script compares their zero-degree values with those at forty-five degrees using relative tolerance $10^{-6}$ and absolute tolerance $10^{-13}$ on the differences. It checks the sign reversal in the third harmonic separately.

At each of three timing settings, expand the stationary law through order four around zero exchange. In the second table, each column gives the first permitted Taylor coefficient of the difference between zero and forty-five degrees. The orders are four, three, two and one, respectively. Earlier coefficients must have magnitude below $10^{-11}$. The first permitted coefficients must exceed $10^{-7}$ in magnitude. The third-harmonic coefficients are also checked to absolute tolerance $10^{-8}$.

## Expected output

```text
M = 2 kappa = 0.1 delta = -0.25
Offset (degrees)   |z1|^2    Re W    Re W^2    Re W^3
   0 +1.015437503 +0.053668782 +0.002044060 +0.013971991
  45 +1.015437304 +0.053668451 +0.002052547 -0.013958984
  90 +1.015437503 +0.053668782 +0.002044060 +0.013971991
First allowed coefficients, 0 degrees minus 45 degrees
delta=-0.25 +0.00230472 +0.00094504 -0.00239285 +0.31312748
delta=+0.00 +0.00203544 +0.00083893 -0.00216269 +0.29856956
delta=+0.25 +0.00182123 +0.00074997 -0.00195256 +0.28526229
```

Rounding can affect the last digit. This test covers the finite two-site model. It provides no estimate uniform in the number of sites or blocks.
