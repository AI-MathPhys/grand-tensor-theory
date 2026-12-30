# GTT-REN-011 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and mpmath 1.3.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
9 power balances and 3 classical limits checked
```

Uses 50-digit quadrature for the pure-power integral with unit rate. This diagnostic does not solve the nonlinear equation or close the invariance argument.
