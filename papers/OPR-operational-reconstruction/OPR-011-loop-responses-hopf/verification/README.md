# GTT-OPR-011 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. Tested with Python 3.12.16 and NumPy 2.3.5. The script specifies all inputs and uses no random sampling or external data.

```sh
python3 verification/check.py
```

## Inputs and checks

The script builds four separate Erlang chains for each network at gain 4. It compares the resulting 16-state determinant with its factorization at five complex arguments, including the critical root. At the same arguments it checks both self-loops and the two-link cycle with unit link multipliers and with unequal fixed multipliers. The test of the characteristic polynomial uses the original gains.

The script then locates the critical pair, checks the remaining eigenvalues and computes the cubic coefficient directly from the left and right eigenvectors of the full linearization. It compares the ratio, crossing speed and coefficient with the expressions in the research record.

The determinant check allows an error of $10^{-9}(1+\lvert\det_{\mathrm{predicted}}\rvert)$. The final amplitude ratio and cubic coefficient must agree to relative tolerance $10^{-10}$ and absolute tolerance $10^{-12}$. The critical eigenvalue must lie within $10^{-12}$ of $i$.

## Expected output

```text
d=(2, 0)  ratio=0.5  Re b=+0.1250  speed=0.0625
d=(0, 2)  ratio=2  Re b=-0.4375  speed=0.0625
Both 16-state networks passed the linear and cubic checks.
```

These floating-point checks cover two specific networks. The all-frequency identity and the first-crossing argument are analytical. The script does not track the periodic branches away from onset.
