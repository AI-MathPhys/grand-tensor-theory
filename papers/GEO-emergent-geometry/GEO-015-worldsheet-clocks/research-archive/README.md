# GTT-GEO-015 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Scalar comparison

Write $b=\operatorname{ess\,inf} T_1$. For every $\delta>0$, positive probability within $\delta$ of $b$ gives $bx\le f(x)\le(b+\delta)x+C_\delta$. The seed gap $\Delta>0$ and exchange identity give $Z(t)=e^{\kappa/t}(1+O(e^{-\Delta/t}))$ at small $t$. Comparing the modified sum with $S(bt)$ and $S((b+\delta)t)$ forces $b=1$ if the vacuum factor is fixed. The case $b=0$ would give an unbounded short-cycle exponential rate.

If the clock sometimes exceeds one, $h=f(\Delta)-\Delta>0$ and the ratio to the seed trace is at most $e^{-th}+(1-e^{-th})/S(t)$. The deficit is at least linear for small $t$. Exchange and a positive gap would make it exponentially small. This forces $T_1=1$ almost surely. Sewing at two distinct positive energies then fixes $T_t$ by strict convexity of the log Laplace transform for a nondegenerate law.

## Finite hidden space

Let $b$ now denote the lowest speed in $V$, $P$ its projector and $r$ its multiplicity. Let $g,s$ be the minimum and multiplicity of $G(0)$. With $G_\infty=\lim_{E\to\infty}G(E)$, the proposed short-cycle expansion is

$$
\frac{Z_H(t)}{e^{\kappa t} S(bt)}=r-t\operatorname{tr}(PG_\infty)+o(t).
$$

The trace expansion has a candidate uniform remainder $O(t^2e^{-btE})$ at each excitation before multiplication by its multiplicity. Comparison with the exchanged vacuum term requires $g=\kappa(1-1/b)$, $s=r$ and $-\operatorname{tr}(PG_\infty)=s\kappa(b-1)$. Positivity forces $b=1$ and $G_\infty P=0$. Monotonicity splits off the identical copies on $P$. Any remainder would have larger minimum speed.

## Controls and limits

The executed calculation tests the normalized defect $[Z_H(t)-Z_H(1/t)]/[tZ(t)]$ in a compact boson example. Both selected clock models approach the predicted slope of $-0.7$. Independent analysis of the uniform estimate and the splitting argument remains open.

A control with $b>0$, $b\ne1$ is $Z(bt)+Z(t/b)$. Its sectors exchange exactly because their vacuum scales change. This locates an assumption needed for the candidate rigidity statement. A rectangular trace test alone cannot certify a full modular theory.
