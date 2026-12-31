# GTT-LGT-007 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Check Schur elimination and the loss bound for chains of two-component filters. Run from the project folder with assertions enabled. The script contains all inputs and runs offline once the dependencies are installed.

Tested with Python 3.12.16, numpy 2.3.5.

```sh
python verification/check.py
```

## Inputs and interpretation

The four-cycle has identity polar factors before elimination. The script computes its Schur complement and closes the reduced path along the two unchanged edges. It also tests a repeated commutator of positive matrices with step size $1/\sqrt N$. The rotation approaches $-2$ radians as the number of repetitions grows. This example places no bound on the total loss.

For loss budgets 0.2, 1, 3 and 6, the script constructs regular polygons with 3, 4, 6, 16, 64 and 256 sides. It omits the last boost, normalizes each filter to unit operator norm and checks both the least singular value and the cosine of the predicted rotation. The cosine accounts for folding past $\pi$. A separate test samples 150 complex chains at each of five lengths using seed 215. It checks the proposed inequality with angular tolerance $10^{-9}$. These finite tests do not establish optimality or a bound for arbitrary networks.

## Expected output

```text
Schur loop angle 0.1651486774 rad; normalized trace 0.986393924
  N=    10   polar angle=-2.028837169 (limit -2 rad)
  N=  1000   polar angle=-2.000288250 (limit -2 rad)
  N=100000   polar angle=-2.000002883 (limit -2 rad)
Optimal polar defect at cost C=1
  m=  2  measured=0.0911770  bound=0.0911770
  m=  3  measured=0.1200424  bound=0.1200424
  m=  5  measured=0.1398745  bound=0.1398745
  m= 15  measured=0.1531658  bound=0.1531658
  m= 63  measured=0.1551815  bound=0.1551815
  m=255  measured=0.1553073  bound=0.1553073
  many-filter limit 0.1553157
Complex filter chains within the angle bound: 750
```
