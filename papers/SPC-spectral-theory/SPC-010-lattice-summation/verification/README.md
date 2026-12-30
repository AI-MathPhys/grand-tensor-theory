# GTT-SPC-010 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, mpmath 1.3.0. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
1 -4.9348022005447
2 -2.4674011002723
3 -1.6449340668482
```

High-precision quadrature checks the normalized angular density and coefficients for unit projected trace in ranks one through three. It tests the integral evaluation only. Convergence of the lattice exhaustion and the matrix extension require separate arguments.
