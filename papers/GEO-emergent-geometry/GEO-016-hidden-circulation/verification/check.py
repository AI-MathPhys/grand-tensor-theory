"""GTT-GEO-016. Check matched geometry, feedback growth and passive transport."""

from itertools import combinations, product

import numpy as np
from scipy.sparse.linalg import expm_multiply


def lattice(a, kind="cycle", L=4):
    """Build a row generator on the torus and check the geometry at every site."""
    vertices = np.vstack((np.zeros(3, dtype=int), np.eye(3, dtype=int)))
    points = np.array(list(product(range(L), repeat=3)))
    n = len(points)
    Q = np.zeros((n, n))
    beta = np.zeros((n, 3))
    moment = np.zeros((n, 3, 3))
    cycle = {(0, 1): 1, (1, 2): 1, (2, 3): 1, (0, 3): -1}
    triangle = {(0, 1): 1, (1, 2): 1, (0, 2): -1}
    assert kind in ("cycle", "layer") and L % 4 == 0 and 0 <= a < 1
    for i, j in combinations(range(4), 2):
        r = vertices[j] - vertices[i]
        for x, pos in enumerate(points):
            y = np.ravel_multi_index((pos + r) % L, (L, L, L))
            if kind == "cycle":
                u = a * cycle.get((i, j), 0)
            else:
                u = a * (-1) ** int(pos[2]) * triangle.get((i, j), 0)
            for p, q, rate, step in [(x, y, 1 + u, r), (y, x, 1 - u, -r)]:
                Q[p, q] += rate
                Q[p, p] -= rate
                beta[p] += rate * step
                moment[p] += rate * np.outer(step, step)
    np.testing.assert_allclose(Q.sum(axis=0), 0, atol=1e-13)
    np.testing.assert_allclose(Q.sum(axis=1), 0, atol=1e-13)
    np.testing.assert_allclose(beta, 0, atol=1e-13)
    expected = np.tile(8 * np.eye(3) - 2, (n, 1, 1))
    np.testing.assert_allclose(moment, expected, atol=1e-13, rtol=0)
    if kind == "cycle":
        mode = 1j ** (points @ np.array([1, 2, -1]))
        np.testing.assert_allclose(Q @ mode, (-16 + 8j * a) * mode, atol=1e-13, rtol=0)
    return Q


def geometry():
    """Compare the full 128-dimensional response with the proposed maximum."""
    g = 2
    Q0 = lattice(0)
    I = np.eye(len(Q0))
    cases = [(0, "cycle"), (np.sqrt(33) / 8, "cycle"), (0.75, "cycle"), (0.75, "layer")]
    print("current   a          growth      bound")
    for a, kind in cases:
        Q = lattice(a, kind)
        np.testing.assert_allclose((Q + Q.T) / 2, Q0, atol=1e-13, rtol=0)
        lam = np.linalg.eigvals(Q)
        assert np.max(abs(lam.imag) + a * lam.real / 2) < 1e-12
        assert np.min(lam.real) >= -16 - 1e-12
        assert abs(np.max((-1 + g * lam).real) + 1) < 1e-12
        response = np.block([[-I, I], [g * Q, -I]])
        growth = np.linalg.eigvals(response).real.max()
        bound = -1 + np.sqrt(8 * g * (np.sqrt(1 + a**2 / 4) - 1))
        # The double root at -1 can split under rounding.
        assert growth <= bound + 2e-7
        if kind == "cycle":
            np.testing.assert_allclose(growth, bound, atol=2e-7, rtol=0)
        elif kind == "layer":
            assert growth < 0
        print(f"{kind:7} {a:9.6f} {growth:11.6f} {bound:11.6f}")


def bandwidth():
    """Track one smooth input under passive evolution on three finer grids."""
    a, t, K = 0.75, 0.2, 2.0
    print(" L   transport error    bound")
    for L in (8, 16, 32):
        h = 2 * np.pi / L
        assert h * K < np.pi
        # The triangle current alternates between layers. On the invariant
        # subspace exp(i h(x1+2 x2)) b(x3), only the layer vector b evolves.
        I = np.eye(L)
        up = np.roll(I, 1, axis=1)
        z = np.exp(1j * h)
        shifts = [z * I, z**2 * I, up, z * I, up / z, up / z**2]
        Q0 = sum(U + U.conj().T - 2 * I for U in shifts) / h**2
        skew = 2j * a * (2 * np.sin(h) - np.sin(2 * h)) / h**2
        C = skew * np.diag((-1.0) ** np.arange(L))
        f = np.ones(L) / np.sqrt(L)
        if L == 8:
            # Check the reduction on the entire layer subspace using the full Q.
            wave = np.kron(z ** np.arange(L), z ** (2 * np.arange(L))) / L
            embedding = np.kron(wave[:, None], I)
            full = lattice(a, "layer", L) / h**2
            np.testing.assert_allclose(
                full @ embedding, embedding @ (Q0 + C), atol=1e-11, rtol=0
            )
        assert np.linalg.norm(C @ f) <= 2 * a * h * K**3
        error = np.linalg.norm(expm_multiply(t * (Q0 + C), f) - expm_multiply(t * Q0, f))
        bound = 2 * a * h * K**3 * t
        print(f"{L:2}   {error:.6e}    {bound:.6f}")
        assert error <= bound


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    geometry()
    bandwidth()
