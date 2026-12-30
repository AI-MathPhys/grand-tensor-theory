# GTT-REN-012 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
centered response ranks 3 and 2. The shift has a nonzero null current.
```

Checks the two uniform-stationary four-state examples exactly. The general nonuniform argument uses the weighted adjoint.
