# GTT-MEM-008 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. All inputs are included. Tested with Python 3.13.12 using only the standard library.

```sh
python verification/check.py
```

## Inputs and interpretation

The exact enumeration uses $m=3$, $L=4$ and $c=3/5$. Each complete diagonal of parity $w$ contributes the integer factor $5+3w$. The normalizing denominator is $25\cdot 2^{12}$. For each wiring the assertions check all three two-channel projections and the joint law of two adjacent reader outputs.

The lifetime calculation uses $n=41$, independent flip probability $0.2$ and the two indicated source biases. The last line evaluates natural logarithms. Only the finite window is enumerated. The infinite-history argument is in the research record.

## Expected output

```text
Reader means  0.60  0.00
Information per complete row  0.278072 bits
c=1.00  mean times  119614.44  2.00
c=0.99  mean times  199.67  2.00
c=1  log growth  0.182322  -0.164252
```
