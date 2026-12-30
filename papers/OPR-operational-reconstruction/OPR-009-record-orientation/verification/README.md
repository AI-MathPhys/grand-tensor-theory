# GTT-OPR-009 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
4 combinations, 8 label choices each. Fixed and stopped determinants 1/4 -1
```

Tests one ring and two sampling rules on a binary chain. The calculation does not infer the size of a hidden model.
