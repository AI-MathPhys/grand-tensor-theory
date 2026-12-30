# GTT-GEO-013 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
rank 6, commuting matchings, CP pair 36 -36
```

Checks the derivative, matching subspace and algebraic controls. The Hermitian matrices are reference examples, with no claim of microscopic realizability.

## Archive example

[Calculation](archive_check.py) · [Research plan](../README.md)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, SymPy 1.14.0. All inputs are in the script.

```sh
python verification/archive_check.py
```

```text
norm squared, overlap, residual squared 1/2 -1/4 3/8
noncommuting real pair, cubic trace 0
```

The additional exact check computes the incident norm, overlap and second residual. A noncommuting real pair gives vanishing cubic trace. It supplies no CKM fit or absolute mass prediction.
