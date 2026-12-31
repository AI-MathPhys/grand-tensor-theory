"""Test the rectangular modular identity for a compact boson with two clock models."""

import math

import numpy as np
from mpmath import mp


def check_modular():
    """Compact-boson example, dimensionless aspect ratio t, kappa=pi/6.

    Z(t) = theta_3(i t)^2 / eta(i t)^2. The Jacobi product cancels
    all even factors. d[r] is the coefficient of exp(-pi*t*r).
    Use a doubled cutoff and compare to an independent theta/eta evaluation.
    """
    mp.dps = 52
    def coefficients(N):
        d = np.zeros(N+1)
        d[0] = 1.
        for step in range(1,N+1,2):
            for _ in range(4):
                d[step:] += d[:-step].copy()
        return d
    d = coefficients(10000)
    E = math.pi*np.arange(len(d))
    gamma = 0.7
    l0 = gamma + 1.5*E - np.hypot(gamma,E/2)
    l1 = gamma + 1.5*E + np.hypot(gamma,E/2)
    jump = E+gamma*(-np.expm1(-E))
    def stats(t, n):
        def w(x):
            return np.sum(d[:n]*np.exp(-t*x[:n]))
        den = w(E)
        return np.array([w(jump)/den,(w(l0)+w(l1))/den])
    print("S defect divided by t, normalized to the seed partition function")
    print("     t          scalar      two-state")
    for t in (.1, .05, .025, .0125, .01):
        v = (stats(t,len(d))-stats(1/t,len(d)))/t
        u = (stats(t,5001)-stats(1/t,5001))/t
        assert max(abs(v-u)) < 1e-8
        q = mp.exp(-mp.pi/t)
        z_large = mp.jtheta(3,0,q)**2/(q**(mp.mpf(1)/6)*mp.qp(q**2,q**2)**2)
        z_small = math.exp(math.pi*t/6)*np.sum(d*np.exp(-t*E))
        assert abs(float(z_large)/z_small-1) < 1e-10
        print(f"   {t:7.4f}      {v[0]: .7f}   {v[1]: .7f}")
    print("   limits        -0.7         -0.7")
    assert max(abs(v+gamma)) < .004


if __name__ == "__main__":
    check_modular()
