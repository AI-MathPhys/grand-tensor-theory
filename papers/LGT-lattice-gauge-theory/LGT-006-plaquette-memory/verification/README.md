# GTT-LGT-006 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
z 0.675975957171  kappa 0.032633147491
normalized variance near the root 0.0022735301
```

Rational bisection brackets the interior root after the substitution $z=u^3$. Exact arithmetic checks the determinant factorization at two rational samples and the positive two-mode variance. The tiny nonzero determinant at the midpoint is a numerical proximity test. The analytic factorization gives the exact rank change.
