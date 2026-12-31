# GTT-MIC-009 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. All inputs are included. Tested with Python 3.13.12 and NumPy 2.4.3.

```sh
python verification/check.py
```

## Inputs and interpretation

At $m=4$ the script compares the action of the full two-particle matrix with the eight-dimensional orbit reduction for all three contact strengths, using a residual tolerance of $10^{-12}$. It then diagonalizes the reduced generator after subtraction of the common energy $2(m-1)$. It starts in the product of two uniform one-particle states and evolves for $m\pi/4$. A printed zero is rounded to six decimal places.

The last line checks the proposed limiting amplitudes of a different six-clique experiment at $s=0.4$ against an explicit two-dimensional mixer. It does not simulate the loading sequence or establish an asymptotic theorem.

## Expected output

```text
m     double occupancy at g = -1, +1, 2
  16 0.001019 0.002343 0.996441
  64 0.000011 0.000030 0.999791
 256 0.000000 0.000000 0.999987
1024 0.000000 0.000000 0.999999
Predicted return at g = -1, +1 0.320714 0.141375
```
