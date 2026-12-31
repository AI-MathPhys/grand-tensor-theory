# GTT-SPC-011 · Preliminary calculation

[Research plan](../README.md) · [Source code](check.py) · [Research record](../research-archive/README.md)

Compare a Gaussian strip determinant and its light mode with the Arvis benchmark. Run from the project folder with assertions enabled. The script contains all inputs and runs offline once the dependencies are installed.

Tested with Python 3.12.16, mpmath 1.3.0, sympy 1.14.0.

```sh
python verification/check.py
```

## Inputs and interpretation

Use two transverse modes, unit tension, zero endpoint offset and coupling $50/77$. The script checks the matching equation in rational arithmetic, then evaluates the full subtracted determinant by quadrature at 52 decimal digits. It solves the light frequency by the stable smaller-root formula. The columns display the two differences from the Arvis benchmark after multiplication by $R^5$ and the Arvis interaction energy after multiplication by $R^3$.

At $R=500$ the absolute deviations from the three limits should be below $10^{-4}$, $5\times10^{-4}$ and $0.005$, respectively. Here `curvature` denotes the second energy difference. There are no fitted data. This comparison tests a particular anisotropic Gaussian model and gives no evidence of confinement by itself.

## Expected output

```text
Strip residuals, Gaussian minus Arvis, tension=1
   R     R^5 ground       R^5 gap       R^3 Arvis curvature
  20    1.361229e-04    -9.552741403    -9.660933533
  50    2.157339e-05    -9.667414973    -9.835614780
 100    5.385912e-06    -9.683943673    -9.861085025
 200    1.346013e-06    -9.688081629    -9.867473179
 500    2.153412e-07    -9.689240672    -9.869263344
 limits  0              -5*pi^3/16        -pi^2
```
