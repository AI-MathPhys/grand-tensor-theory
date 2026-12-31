# GTT-GEO-015 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Test the rectangular modular identity for a compact boson with two clock models. Run from the project folder with assertions enabled. The script contains all inputs and runs offline once the dependencies are installed.

Tested with Python 3.12.16, numpy 2.3.5, mpmath 1.3.0.

```sh
python verification/check.py
```

## Inputs and interpretation

Use $Z(t)=\vartheta_3(it)^2/\eta(it)^2$ on rectangular tori. Expand its oscillator product to 5,000 and 10,000 units of $\pi$ in excitation energy and compare the undeformed trace with a separate evaluation of the theta and eta functions at inverse aspect ratio.

The columns evaluate $[Z_{\rm clock}(t)-Z_{\rm clock}(1/t)]/[tZ(t)]$ for a compound Poisson clock and a symmetric two-state clock with rate 0.7. The script checks the two cutoffs agree within $10^{-8}$ and both columns approach the predicted slope to within 0.004 at $t=0.01$. The seed trace is checked to relative tolerance $10^{-10}$. A finite grid can reveal a violation but cannot establish modular invariance.

## Expected output

```text
S defect divided by t, normalized to the seed partition function
     t          scalar      two-state
    0.1000      -0.6717850   -0.0185844
    0.0500      -0.6878686   -0.5849534
    0.0250      -0.6939106   -0.6921730
    0.0125      -0.6969464   -0.6967940
    0.0100      -0.6975557   -0.6974590
   limits        -0.7         -0.7
```
