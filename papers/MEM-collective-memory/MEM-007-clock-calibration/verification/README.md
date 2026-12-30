# GTT-MEM-007 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
refresh 1 stationary loss mass 1/4 mean attempts 4 survive 8 6561/65536
refresh 1/4 stationary loss mass 1/4 mean attempts 16 survive 8 2562890625/4294967296
```

Two exact rational chains have the same stationary erasure mass and different first-loss times at identical attempt intervals. This calculation cannot establish identifiability for hidden states or a physical bath.
