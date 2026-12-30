# GTT-ALG-001 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, SymPy 1.14.0. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
d, Euler, minimum Ext2, minimum kernel 3 16 30 2
d, Euler, minimum Ext2, minimum kernel 9 80 94 66
source rank, image rank, invisible dimension 2 2 0
source rank, image rank, invisible dimension 2 1 1
```

The script computes the target dimension and the two conditional lower bounds. Two toy maps with redundant source columns illustrate the difference between full and restricted injectivity. They are linear algebra examples without an asserted sheaf realization.
