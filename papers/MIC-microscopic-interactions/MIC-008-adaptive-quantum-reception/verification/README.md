# GTT-MIC-008 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. All inputs are included. Tested with Python 3.13.12 and NumPy 2.4.3.

```sh
python verification/check.py
```

## Inputs and interpretation

The calculation forms real matrices in the ordered label basis of the proposal. For each initial label, command and integrity bit, it checks orthonormality of the 16 columns to a Gram matrix tolerance of $10^{-12}$ and compares the output on every basis pair with the routing table.

The phase test uses squared overlap on a maximally entangled input. The custody test projects the returned word and its reference onto their initial Bell state. A recursion minimizes the number of grants over allowed labels, starting from the worst label. This is an ideal logical calculation. The physical propagation, feedback timing and asymptotic error bound require separate proofs.

## Expected output

```text
Orthogonal flag sectors  28
Writer fidelity after phase flip  0.055556
Return and substitute Bell tests  1.0000  0.0625
Minimum grants for 1 to 12 intact offers  0 1 1 2 2 3 3 4 4 5 5 6
```
