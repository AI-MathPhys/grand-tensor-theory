"""Compare a Gaussian strip determinant and its light mode with the Arvis benchmark."""

from mpmath import mp
from sympy import Rational


def check_strip():
    """Direct determinant integral and exact light frequency, tau=1 and mu=0."""
    mp.dps = 52
    pi, d, lam = mp.pi, 2, mp.mpf(50)/77
    a = 5*d/(12*pi)
    m2 = lam/a
    c5 = 7*a**2/8-lam/(2*m2**2)
    assert mp.almosteq(c5, 7/(96*pi**2))
    matches = [d0 for d0 in range(1, 25)
               if Rational(5*d0,12) == 1-Rational(d0,12)]
    assert matches == [2]
    def F(s):
        return (1-lam)*s+lam*m2*s/(s+m2)
    def casimir(R):
        def f(x):
            z = 2*R*mp.sqrt(F((x/(2*R))**2))
            return mp.log(-mp.expm1(-z))
        return d/(4*pi*R)*mp.quad(f,[0,1,5,30,mp.inf])
    def omega(p):
        u = m2+p**2
        return mp.sqrt(2*m2*p**2/(u+mp.sqrt(u**2-4*(1-lam)*m2*p**2)))
    def arvis(N, R):
        return mp.sqrt(R**2+2*pi*(N-mp.mpf(d)/24))
    print("Strip residuals, Gaussian minus Arvis, tension=1")
    print("   R     R^5 ground       R^5 gap       R^3 Arvis curvature")
    for R in (20, 50, 100, 200, 500):
        E0,E1,E2 = [arvis(N,R) for N in range(3)]
        g = R+casimir(R)
        gap = omega(pi/R)
        # The Gaussian two-quantum energy is g+2*gap exactly.
        residual = R**5*(g-E0)
        err = R**5*(gap-(E1-E0))
        curve = R**3*(E2-2*E1+E0)
        print(f"{R:4d}   {float(residual): .6e}    {float(err): .9f}    {float(curve): .9f}")
    print(" limits  0              -5*pi^3/16        -pi^2")
    assert abs(residual) < mp.mpf("0.0001")
    assert abs(err+5*pi**3/16) < mp.mpf("0.0005")
    assert abs(curve+pi**2) < mp.mpf("0.005")


if __name__ == "__main__":
    check_strip()
