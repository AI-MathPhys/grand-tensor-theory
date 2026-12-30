# GTT-PDE-001 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, SymPy 1.14.0. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
kinetic transfer 0 critical transfer 14 - 6*sqrt(5)
strict dispersion and square identity verified
```

The exact three-mode calculation includes the three conjugates, tests kinetic cancellation and nonzero critical transfer, then checks the square identity. It is an instantaneous test. A triad need not be invariant under the full flow.
