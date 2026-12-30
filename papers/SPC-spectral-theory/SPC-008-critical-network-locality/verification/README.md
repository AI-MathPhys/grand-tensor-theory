# GTT-SPC-008 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
gradient cancels. Circulation fourth cumulant -1/4
```

Checks cancellation and one nonzero fourth cumulant on a lazy triangle. No growing-network limit is inferred.
