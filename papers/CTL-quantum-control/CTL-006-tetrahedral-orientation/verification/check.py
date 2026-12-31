"""Check angular momentum recoupling, timing noise and finite spin packets."""

import math

import numpy as np
from sympy import Rational
from sympy.physics.wigner import wigner_6j


def check_recoupling(n):
    """Build the second Casimir independently by Wigner recoupling."""
    j = Rational(n, 2)
    k = np.arange(n + 1)
    U = np.array([[math.sqrt((2 * r + 1) * (2 * s + 1))
                   * float(wigner_6j(j, j, r, j, j, s))
                   for s in range(n + 1)] for r in range(n + 1)])
    assert np.linalg.norm(U @ U.T - np.eye(n + 1)) < 2e-13
    A = np.diag(k * (k + 1))
    B = U @ A @ U.T
    Q = 0.25j * (A @ B - B @ A)
    u = k[1:].astype(float)
    v = u**2 * ((n+1)**2 - u**2) / (4*np.sqrt(4*u**2 - 1))
    assert np.max(np.abs(abs(Q) - np.diag(v, 1) - np.diag(v, -1))) < 2e-11
    assert np.max(abs(Q + Q.conjugate())) < 1e-12
    return np.diag(A), B, Q


def check_clock(n, sigma, rng):
    A, B, Q = check_recoupling(n)
    t = np.pi * (2*np.arange(2*n) + 1) / (4*n)
    k = np.arange(-n+1, n+1)
    w = np.exp(-2j*np.outer(t, k)) @ (1j*k/n*np.exp(2*sigma**2*k**2)) / (2*n)
    assert np.max(abs(w.imag)) < 1e-11
    w = w.real
    if sigma == 0:
        assert max(abs(w - (-1.)**np.arange(2*n)/(4*n*n*np.sin(t)**2))) < 1e-12
    assert abs(abs(w).sum()/math.exp(2*sigma**2*n**2)-1) < 1e-12
    # Compare the entire recovered operator to the signed triple product.
    freq = A[:, None] - A[None, :]
    h = np.exp(-sigma**2*freq**2/2)
    op = sum(z * np.exp(1j*x*freq) for x, z in zip(t, w)) * h * B / (n*(n+1))
    q = 2*Q/(n**2*(n+1))
    assert np.max(abs(op-q)) < 2e-12
    vec = rng.normal(size=n+1) + 1j*rng.normal(size=n+1)
    vec = vec/np.linalg.norm(vec)
    assert abs(np.vdot(vec,B@vec)-np.vdot(vec.conj(),B@vec.conj())) < 1e-11
    assert abs(np.vdot(vec,q@vec)+np.vdot(vec.conj(),q@vec.conj())) < 1e-12
    return np.max(abs(op-q))


def check_packets():
    """Illustrate convergence of fixed-width packet expectations and tail bounds."""
    c, p = 0.8, 9
    levels = np.arange(1, p+1)
    sine = np.sqrt(2/(p+1))*np.sin(np.pi*levels/(p+1))
    def a(n, k):
        k = np.asarray(k, dtype=float)
        return k**2*((n+1)**2-k**2)/(2*n**2*(n+1)*np.sqrt(4*k**2-1))
    def envelope(x):
        return x*(1-x**2)/2
    target = envelope(c)*math.cos(math.pi/(p+1))
    print("Packet and tail at k/n = 0.8, width 9")
    for n in (100, 1000, 10000):
        K = int(c*n)
        packet = 2*np.dot(sine[1:]*sine[:-1], a(n, K+levels[:-1]))
        tail = 2*np.max(a(n, np.arange(K+1,n+1)))
        print(f"  n={n:5d}   packet={packet:.7f}   row bound={tail:.7f}")
    print(f"  limits    packet={target:.7f}   row bound={envelope(c):.7f}")
    assert abs(packet-target) < 5e-4 and abs(tail-envelope(c)) < 5e-4


if __name__ == "__main__":
    rng = np.random.default_rng(215)
    err = max(check_clock(n, s, rng) for n in range(1, 13) for s in (0., 0.05, 0.1))
    print(f"Maximum operator reconstruction error {err:.3g}")
    check_packets()
