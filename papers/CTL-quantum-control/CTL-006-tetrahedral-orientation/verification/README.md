# GTT-CTL-006 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Check angular momentum recoupling, timing noise and finite spin packets. Run from the project folder with assertions enabled. The script contains all inputs and runs offline once the dependencies are installed.

Tested with Python 3.12.16, numpy 2.3.5, sympy 1.14.0.

```sh
python verification/check.py
```

## Inputs and interpretation

For twice-spin $n=1,\ldots,12$ and jitter parameters 0, 0.05 and 0.1, the script constructs the second Casimir from Wigner $6j$ symbols. It tests the full recovered operator, the absolute shift weights and conjugation on sample states drawn with seed 215. The first output is subject to roundoff and should be below $2\times10^{-12}$.

The second test uses nine levels with sine amplitudes starting at $0.8n$. The row bound uses the omitted off-diagonal magnitudes. Both limits are checked at $n=10000$ within $5\times10^{-4}$. These are algebraic and numerical checks, without an experimental noise calibration or an independent minimax proof.

## Expected output

```text
Maximum operator reconstruction error 2.63e-15
Packet and tail at k/n = 0.8, width 9
  n=  100   packet=0.1214122   row bound=0.1459632
  n= 1000   packet=0.1355868   row bound=0.1441960
  n=10000   packet=0.1368175   row bound=0.1440196
  limits    packet=0.1369521   row bound=0.1440000
```
