# GTT-QIN-006 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
4 reset refinements, 9 horizons. Occurrence identifiable, score ambiguous.
```

Checks the scalar reset refinements and the row-space distinction for one monitor. The example has no private feedback and supplies no bound on a physical device.
