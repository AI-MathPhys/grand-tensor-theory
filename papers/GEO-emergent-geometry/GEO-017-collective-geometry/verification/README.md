# GTT-GEO-017 · Preliminary calculation

[Proposal](../README.md) · [Research record](../research-archive/README.md) · [Python source](check.py)

Run from the project directory with assertions enabled. Tested with Python 3.13.12 using only the standard library. All inputs are deterministic and included in the script.

```sh
python verification/check.py
```

## Inputs and checks

Each phase gives the first active tick of a row in the [archived activity plots](https://github.com/AI-MathPhys/grand-tensor-theory/blob/eb5f8dc7ce1e57f831ce197fcc0a79ad6f1bfda8/assets/grand-tensor-overview.svg), counting from zero. Each row repeats every six ticks. The script checks all twelve row totals and all eighteen column totals for each schedule. The balanced permutation is an extra control described in the [research record](../research-archive/README.md).

Each of the six root matrices starts at $A=2I+Z+X$. Their updates are identical, so the code evolves one representative. It applies the matrix conjugations with weight $1/4$ using exact fractions and checks the two coefficients against their predicted powers of $1/2$ after each of three periods. The printed $x,y$ are the values after the first period. The factor is the largest multiplier on either component.

The last two lines compare the limiting tensor for the contracting schedules with the jump tensor at unit mesh and equal forward and reverse rates. The gap is the operator norm of their difference.

## Expected output

```text
Scrambled: X=1, Z=11, x=1/2, y=1/2048, factor=1/2
Synchrony: X=0, Z=0, x=1, y=1, factor=1
Wave: X=12, Z=0, x=1/4096, y=1, factor=1
Balanced: X=6, Z=6, x=1/64, y=1/64, factor=1/64
Rate 1: G = 8 I, B = 8 I, gap = 0
Rate 1/2: G = 8 I, B = 4 I, gap = 4
```

The calculation checks finite examples. The contraction bound for arbitrary admissible initial matrices follows from the argument in the research record. Deriving the update from renewal events and testing it against measured records remain open.
