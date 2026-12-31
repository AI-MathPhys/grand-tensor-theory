# GTT-SPC-011 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Hidden oscillator control

For each of $d$ transverse directions take a visible field $X$ with Dirichlet ends and an oscillator $Y$ at each point. The Euclidean density is

$$
\frac12\left[(\partial_x X)^2+(1-\lambda)(\partial_t X)^2+
(\partial_t Y)^2+m^2(Y-\sqrt{\lambda}X)^2\right].
$$

Eliminating $Y$ gives the kernel in the proposal. Its own determinant is spatially local. After subtracting bulk and endpoint terms, the candidate interaction part of the ground energy is

$$
E_0^G-\tau R-\mu=\frac d{2\pi}\int_0^\infty
\log(1-e^{-2R\sqrt{F(\omega^2)}})\,d\omega.
$$

## Coefficient comparison

The light root of $p^2+F(-\Omega^2)=0$ has expansion $\Omega(p)=p-ap^3/2+c_5p^5+O(p^7)$ where $c_5=7a^2/8-\lambda/(2m^4)$. The inverse function of $u=\sqrt{F(\omega^2)}$ starts with $u+au^3/2+c_5u^5$. Integrating by parts gives

$$
E_0^G-\tau R-\mu=-\frac{\pi d}{24R}-\frac{da\pi^3}{480R^3}
-\frac{dc_5\pi^5}{504R^5}+O(R^{-7}).
$$

Compare the first gap $\Omega(\pi/R)$ with $E_1^A-E_0^A$. Once the cubic terms match in four dimensions, the fifth-order ground and gap matches would require respectively $7/(96\pi^2\tau^2)$ and $37/(96\pi^2\tau^2)$ for the same $c_5$. The mismatch motivates a measurement of the two-quantum state at lower order.

## Numerical evidence and limits

With $\tau=1$, $\lambda=50/77$ and $m^2=\lambda/a$, the executed test also matches the fifth-order ground term. The scaled gap discrepancy approaches $-5\pi^3/16$ and the scaled Arvis interaction approaches $-\pi^2$. A separate uncertainty budget is necessary on actual spectra. For simultaneous absolute energy errors $e_i$, the conservative bound is $e_{11}+2e_1+e_0$. No lattice measurements or identification of physical eigenstates enter the pilot.
