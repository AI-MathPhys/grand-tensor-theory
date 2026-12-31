"""GTT-OPR-011. Finite checks for the two signed Erlang networks."""

from itertools import product

import numpy as np


A = np.array([[-7/4, 3/4], [-3/2, 1/2]])
GAIN = 4.0
SAMPLES = (-0.27 + 1.2j, 1j, 0.2, 2j, 1 + 0.5j)
MULTIPLIERS = (np.ones((2, 2)), np.array([[0.5, 1.2], [1.7, 0.9]]))


def realize(orders):
    """Build y' = T y + E tanh(B y) at the critical gain, with x = B y."""
    n = int(orders.sum())
    assert n == 16
    T, E, B = -np.eye(n), np.zeros((n, 2)), np.zeros((2, n))
    start = 0
    for i, j in product(range(2), repeat=2):
        stop = start + orders[i, j]
        E[start, j] = 1
        B[i, stop - 1] = GAIN * A[i, j]
        for a in range(start + 1, stop):
            T[a, a - 1] = 1
        start = stop
    return T, E, B


def linear_checks(d, orders, T, E, B):
    """Check matrix factorization, basis cycles and the full determinant."""
    I = np.eye(len(T))
    J = T + E @ B
    for s in SAMPLES:
        z = 1 + s
        target = z**8 * (z**4 + GAIN) * (z**4 + GAIN/4)
        assert abs(np.linalg.det(s*I - J) - target) < 1e-9 * (1 + abs(target))
        K = B @ np.linalg.solve(s*I - T, E) / GAIN
        np.testing.assert_allclose(K, A * z**(-orders), atol=1e-12)
        D = np.diag(z**(-d))
        for multiplier in MULTIPLIERS:
            measured = K * multiplier
            reference = A * multiplier / z**4
            np.testing.assert_allclose(measured, D @ reference @ np.linalg.inv(D),
                                       atol=1e-12, rtol=1e-10)
            # The only simple cycles are the two self-loops and the round trip.
            np.testing.assert_allclose(np.diag(measured), np.diag(reference))
            np.testing.assert_allclose(measured[0, 1] * measured[1, 0],
                                       reference[0, 1] * reference[1, 0])


def critical_mode(d, T, E, B):
    """Project the full state-space cubic onto the critical left eigenvector."""
    J = T + E @ B
    vals, right = np.linalg.eig(J)
    k = np.argmin(abs(vals - 1j))
    assert abs(vals[k] - 1j) < 1e-12
    critical = abs(vals.real) < 1e-10
    assert critical.sum() == 2 and vals.real[~critical].max() < -0.25
    r = right[:, k].copy()
    r *= (1 + 1j)**(-d[0]) / (B @ r)[0]
    # A repeated root at -1 can be defective. Solve the left problem directly.
    roots, left = np.linalg.eig(J.T)
    ell = left[:, np.argmin(abs(roots - 1j))].copy()
    ell /= ell @ r  # algebraic left row, no further conjugation
    u = B @ r
    np.testing.assert_allclose(u, (1 + 1j)**(-d), atol=1e-12)
    # tanh has no quadratic term. Three permutations cancel the cubic factor 1/3.
    b = -ell @ E @ (u * abs(u)**2)
    slope = ell @ E @ u / GAIN
    sens = (ell @ E) * u
    np.testing.assert_allclose(sens, (1 + 1j)/4 * np.array([2., -1.]), atol=1e-12)
    np.testing.assert_allclose(slope, (1 + 1j)/16, atol=1e-12)
    return abs(u[0] / u[1]), b, slope


def main():
    for shifts, ratio_target, cubic_target in [((2, 0), 0.5, 1/8), ((0, 2), 2, -7/16)]:
        d = np.array(shifts)
        orders = 4 + d[:, None] - d[None, :]
        T, E, B = realize(orders)
        linear_checks(d, orders, T, E, B)
        ratio, b, slope = critical_mode(d, T, E, B)
        np.testing.assert_allclose([ratio, b], [ratio_target, cubic_target * (1 + 1j)],
                                   atol=1e-12, rtol=1e-10)
        print(f"d={shifts}  ratio={ratio:g}  Re b={b.real:+.4f}  speed={slope.real:.4f}")
    print("Both 16-state networks passed the linear and cubic checks.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    main()
