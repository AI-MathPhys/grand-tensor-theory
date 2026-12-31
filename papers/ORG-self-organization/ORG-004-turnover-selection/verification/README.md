# GTT-ORG-004 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Run from the project folder with assertions enabled. All inputs are included. Tested with Python 3.13.12 and NumPy 2.4.3.

```sh
python verification/check.py
```

## Inputs and interpretation

The script uses the stated four-dimensional generator, forward flight, strings 000111 and 100110 and independent tracial refills. It propagates the two command states forward and the two release effects backward. The two estimates of each marginal must agree within $10^{-12}$. The final line gives row bounds across both old command sectors. These are floating-point checks of the proposed margins. No population process or continuous phase optimization is simulated.

## Expected output

```text
Date  target      rival       difference
   1  0.00000000  0.00000000  0.00000000
   2  0.23494765  0.23563320  0.00068555
   3  0.23215759  0.23433291  0.00217532
   4  0.23398000  0.23518812  0.00120812
   5  0.23402909  0.23519725  0.00116816
Date 5 upper for target 0.23417459, lower for rival 0.23517837
```
