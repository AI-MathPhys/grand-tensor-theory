# GTT-LGT-005 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, SymPy 1.14.0. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
filling shape (17, 24) strict norm bound verified
Gram eigenvalues and multiplicities [(2, 3), (4, 1), (6, 1), (8, 1)]
pairings and rank 21 20
```

The script reconstructs the filling, proves the squared-norm bound below six by exact leading minors, computes the multiplicities of the eigenvalues of the source Gram matrix, and checks the rank of the formal pairings. It does not verify the compact integration or propagation through depth.
