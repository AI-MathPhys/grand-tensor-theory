# GTT-ORG-001 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. All inputs are included. Tested with Python 3.13.12 using only the standard library.

```sh
python verification/check.py
```

## Inputs and interpretation

The two columns use ranks four and eight in a 144-dimensional slot. The either-sign column uses the most generous rank allowance. The script evaluates the binary bound and compares it at projection probability 0.495 with the entropy deficit computed directly from 144 probabilities. It checks the exact fixed-sign limit and the low-occupancy case. No charging or transport process is simulated.

## Expected output

```text
grant  error  fixed sign  either sign  (bits per slot)
1.00   0.00   5.169925    4.169925
0.50   0.01   1.579709    1.105828
0.01   0.01   0.000000    0.000000
```
