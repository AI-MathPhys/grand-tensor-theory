# GTT-MIC-007 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
triangle population imbalance, cubic coefficient at +/- pi/2 -2 2
```

Checks a short-time triangle with site dephasing and zero incoherent hopping as a separate control. It measures a population difference. The stationary coefficient and any selection mechanism remain open.
