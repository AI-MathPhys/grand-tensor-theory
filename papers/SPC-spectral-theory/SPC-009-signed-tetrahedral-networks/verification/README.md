# GTT-SPC-009 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, NumPy 2.3.5. The script includes all inputs and requires no network access.

```sh
python verification/check.py
```

## Expected output

```text
4 8 0.125000 0.125000 0.643817 0.999682
6 16 0.062500 0.062500 0.264996 0.959145
8 32 0.031250 0.031250 0.101124 0.721476
```

Prints base size, number of classes and the trivial fraction at depths 0, 1, 5 and 20 for the tetrahedron, complete bipartite graph with parts of size three, and cube. It tests the finite block formula and trace normalization. It cannot establish asymptotic concentration or sign dynamics.
