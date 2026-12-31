# GTT-GEO-016 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. Tested with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. The inputs are deterministic and defined in the script. No external files or network access are required.

```sh
python3 verification/check.py
```

## Finite response

The script constructs every forward and reverse rate on a periodic lattice of side four. It checks stationarity, symmetric conductances, drift and the second moment. At gain two it computes the eigenvalues of the 128-dimensional feedback matrix directly and compares the largest real part with the candidate maximum. The uniform cycle should attain the maximum within $2\times 10^{-7}$, allowing for splitting of a repeated root near $-1$. The layered triangle current should stay below it. The script also checks stability under a single-stage response.

## Passive transport

On a torus of side $2\pi$, a current of magnitude 0.75 circulates around the triangle of labels 0, 1 and 2 and reverses sign in alternate layers. For $h=2\pi/L$ take the unit-normalized input proportional to $e^{ih(x_1+2x_2)}$. Compare the evolved vector at time $t=0.2$ against zero current in the Euclidean norm. The last column gives the uniform error bound $2athK^3$ at $K=2$.

The first two spatial coordinates retain their Fourier dependence, so only the layer amplitudes evolve. At $L=8$ the script compares the reduced generator with the full one on this subspace to absolute tolerance $10^{-11}$. At $L=16,32$ it uses the reduced operator alone.

## Expected output

```text
current   a          growth      bound
cycle    0.000000   -1.000000   -1.000000
cycle    0.718070   -0.000000    0.000000
cycle    0.750000    0.043076    0.043076
layer    0.750000   -0.436244    0.043076
 L   transport error    bound
 8   1.256840e-02    1.884956
16   1.009707e-03    0.942478
32   1.098493e-04    0.471239
```

Rounding and the sign of numerical zero may vary. These examples test selected finite matrices and one transport input. The all-size argument and the estimate over the entire frequency band require separate mathematical review.
