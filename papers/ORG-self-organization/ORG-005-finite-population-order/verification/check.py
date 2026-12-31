"""GTT-ORG-005. A controlled phase offset on a single edge.

Run with Python 3, NumPy, SciPy. No datasets or network required.
Source: AI-MathPhys/grand-tensor-theory at dc2b8aef131b85c3494df263493e12588edfd36c,
draft_notes/Collective_Emergence_and_Memory_V3.tex.
Lines 666-686 define B=u+iv, the update and saturating field.
Lines 712-732 give the fixed-marginal timing assignments.
Lines 1961-1983 specify exchange and the eight-state clock lift.
Lines 2076-2097 give the reference XY reduction without an offset.

New intervention: in the weak exchange term, replace z_j by exp(i A_ij) z_j,
A_12 = A = -A_21. The first site receives the positive rotation. The
stationary law is computed by finite-state linear algebra in double precision.
This is a pilot for the extended model, not a proof of large-M behaviour.

The lifted strength has the correct conditional *mean* and therefore the
same spin-path law for feedback via z alone. Its two-point marginal differs
from the original continuous strength law. The fixed-marginal comparison
is between the underlying assignments, with theta = 4 delta in the source.
"""

from itertools import combinations_with_replacement, product
from math import comb

import numpy as np
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu
from scipy.sparse.csgraph import connected_components

M = 2
ETA = 0.5
G = 1.0
BETA = 12.0  # saturation b
KAPPA = 0.10
SHIFTS = (0.0, np.pi / 4, np.pi / 2)
OBSERVABLES = ("|z1|^2", "Re W", "Re W^2", "Re W^3")


def model(A, kappa=KAPPA, delta=-0.25, m=M):
    """Column generator and observables in the two-site occupation basis."""
    # Types 0,...,3 have an expired flag. Types 4,...,7 have a fresh flag.
    # Within either group successive values are a quarter-turn apart.
    values = (1 + 1j) * 1j ** (np.arange(8) % 4)
    states = list(combinations_with_replacement(range(8), m))
    index = {x: a for a, x in enumerate(states)}
    n = len(states)
    assert n == comb(m + 7, 7)
    means = [values[list(x)].mean() for x in states]
    rows, cols, rates, obs = [], [], [], []
    pmin = 1.0
    for i, j in product(range(n), repeat=2):
        src = i*n + j
        z1, z2 = means[i], means[j]
        w = z1.conjugate() * np.exp(1j*A) * z2
        obs.append([abs(z1)**2, w.real, (w**2).real, (w**3).real])
        for side, site, z, y, angle in ((0, i, z1, z2, A), (1, j, z2, z1, -A)):
            h = G*z/(1 + BETA*abs(z)**2) + kappa/m * (np.exp(1j*angle)*y - z)
            # Iterating repeated entries counts the multiplicity of each jump.
            for slot, x in enumerate(states[site]):
                r = x // 4
                a = ETA + delta*(2*r - 1)
                # q'=-q implies B'=+iB or -iB. The first has u'=-v, hence
                # P(+iB)=(1-v*d)/2=(1+a+Im(conj(B)*h))/2.
                p = (1 + a + np.imag(values[x].conjugate()*h))/2
                pmin = min(pmin, p, 1-p)
                jumps = [(4 + (x+1) % 4, p), (4 + (x-1) % 4, 1-p)]
                if r:
                    jumps.append((x-4, 1.0))  # independent unit-rate expiration
                for typ, rate in jumps:
                    new = list(states[site])
                    new[slot] = typ
                    dest = index[tuple(sorted(new))]
                    target = dest*n+j if side == 0 else i*n+dest
                    rows.extend((target, src))
                    cols.extend((src, src))
                    rates.extend((rate, -rate))
    assert pmin > 0
    Q = csc_matrix((rates, (rows, cols)), shape=(n*n, n*n))
    assert np.max(np.abs(Q.sum(axis=0))) < 1e-12
    assert connected_components(Q, connection="strong", return_labels=False) == 1
    return Q, np.asarray(obs), pmin


def stationary(Q):
    """Solve Q pi=0 with one coordinate temporarily pinned, then normalize."""
    solver = splu(Q[1:, 1:])
    pi = np.r_[1.0, solver.solve(-Q[1:, 0].toarray().ravel())]
    pi /= pi.sum()
    residual = np.max(np.abs(Q @ pi))
    assert pi.min() > 0 and residual < 1e-12
    return pi, residual, solver


def expansion(A, delta, order=4):
    """Taylor coefficients (not derivatives) about kappa=0."""
    Q0, obs, _ = model(A, kappa=0.0, delta=delta)
    Q1, _, _ = model(A, kappa=KAPPA, delta=delta)
    V = (Q1 - Q0) / KAPPA  # affine dependence, exact up to rounding
    pi0, _, solver = stationary(Q0)
    pi = pi0
    result = [pi @ obs]
    for _ in range(order):
        rhs = -(V @ pi)
        raw = np.r_[0.0, solver.solve(rhs[1:])]
        pi = raw - raw.sum() * pi0
        assert abs(pi.sum()) < 1e-11
        assert np.max(np.abs(Q0 @ pi - rhs)) < 1e-11
        result.append(pi @ obs)
    return np.asarray(result)


def main():
    print("M =", M, "kappa =", KAPPA, "delta = -0.25")
    print("Offset (degrees)   " + "    ".join(OBSERVABLES))
    result = []
    for A in SHIFTS:
        Q, obs, _ = model(A)
        assert Q.shape == (1296, 1296)
        pi, _, _ = stationary(Q)
        result.append(pi @ obs)
        print(f"{np.degrees(A):4.0f}", *(f"{x:+.9f}" for x in result[-1]))
    diff = result[0] - result[1]
    np.testing.assert_allclose(result[0], result[2], rtol=0, atol=1e-12)
    np.testing.assert_allclose(
        diff, [1.98899194e-7, 3.30957011e-7, -8.48758632e-6, 2.79309749e-2],
        rtol=1e-6, atol=1e-13,
    )
    assert result[0][3] > 0 > result[1][3]
    print("First allowed coefficients, 0 degrees minus 45 degrees")
    for delta, target in [(-0.25, 0.31312748), (0.0, 0.29856956), (0.25, 0.28526229)]:
        C = expansion(0, delta) - expansion(np.pi/4, delta)
        for n in range(4):
            # Quarter-turn symmetry forbids offset dependence before r = 4-n.
            assert np.max(np.abs(C[:4-n, n])) < 1e-11
            assert abs(C[4-n, n]) > 1e-7
        np.testing.assert_allclose(C[1, 3], target, rtol=0, atol=1e-8)
        print(f"delta={delta:+.2f}", *(f"{C[4-n,n]:+.8f}" for n in range(4)))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    main()
