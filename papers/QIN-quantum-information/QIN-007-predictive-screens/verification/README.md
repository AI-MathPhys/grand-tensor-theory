# GTT-QIN-007 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py)

From the project folder run the command below with Python assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0. All inputs are in the script.

```sh
python verification/check.py
```

## Expected output

```text
mass 1, uniform marginals, correlations m and 0, Bell trace distance 1/2
```

Checks the corrected classical probabilities and one pair of quantum outputs. Optimal decoding, complete positivity constraints on alternative screens and uniform recovery remain research questions.

## Archive example

[Calculation](archive_check.py) · [Research plan](../README.md)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, SymPy 1.14.0. All inputs are in the script.

```sh
python verification/archive_check.py
```

```text
all 9 product tests agree, joint probabilities 1 0
```

The additional check tests positivity, a normalized Choi marginal, nine spanning real product effects and one separating joint projector. These finite examples do not settle the general reconstruction criterion.
