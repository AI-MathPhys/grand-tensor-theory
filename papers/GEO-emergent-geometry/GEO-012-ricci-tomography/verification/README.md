# GTT-GEO-012 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
paired, single, trace-blind, scalar-only ranks [10, 10, 9, 1]
```

Checks the exact linear inverse with illustrative coefficients. No curved-space expansion, physical calibration or noise estimate is tested.
