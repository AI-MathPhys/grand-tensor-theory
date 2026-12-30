# GTT-GEO-014 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, SymPy 1.14.0. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
frozen -2/a moving 0
fixed commutator -2/(a*gap)
```

Symbolic differentiation of the two-level family checks the full Ward cancellation, fixed projection, moving basis and fixed-commutator scaling. It leaves the general sharp bound and uniform lattice estimates open.
