# GTT-LGT-007 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Chain calculation

The pilot starts with the polar connection and exact matrix elimination linked in the proposal. It compares those operations on a cycle with a separate return path. Closing the path is essential because the matrix of an open link depends on the endpoint frames.

After transporting the positive factors to a common frame, write $P$ for the product of $m\ge2$ invertible positive contractions. Put $C=-\log s_{\min}(P)$. For calibrated filters $e^{-2C}$ is the smallest survival probability over unit inputs. For $C\le c$ and $L=m+1$, the candidate largest eigenangle of the polar rotation is

$$
\min\left\{\pi,\ L\arccos\left(\frac{\cos(\pi/L)}{\cosh(c/L)}\right)-\pi\right\}.
$$

## Argument to verify

Write each factor as $e^{-a_i}e^{X_i}$ with $X_i$ traceless Hermitian and $a_i\ge\lVert X_i\rVert$. Write the product of the determinant-one factors as $UH$ in polar form. Appending $H^{-1}$ closes the path in hyperbolic three-space under $g\mapsto gg^\ast$. The perimeter is at most $2C$ since $C=\sum_i a_i+\lVert\log H\rVert$. The proposed proof bounds the spin angle by half the area of a filling, applies [Reshetnyak majorization](https://anton-petrunin.github.io/book/arXiv.pdf) and optimizes over hyperbolic polygons. A planar regular polygon with the closing boost omitted supplies candidate extremizers.

## Evidence and open cases

The executed checks compare the explicit Schur complement, near-identity products, regular polygons and random chains. At loss budget one, two filters give about 0.09118 radians and the proposed many-filter limit is 0.15532 radians. A repeated commutator gives a finite rotation with vanishing local anisotropy when the loss budget is removed. Independent verification of the extremal argument and its applicability to physical elimination remains open.
