"""Exact finite checks for the hypothetical two-field update in GTT-GEO-017."""

from fractions import Fraction
from itertools import combinations


PERIOD = 6
# One firing phase per site, read from the top of each plot downwards.
SCRAMBLED = (4, 1, 3, 0, 5, 2, 0, 3, 5, 1, 4, 2)
SYNCHRONY = (2,) * 12
WAVE = tuple(range(PERIOD)) * 2
BALANCED = (0, 1, 5, 3, 2, 4, 5, 1, 0, 4, 3, 2)
X = ((0, 1), (1, 0))
Z = ((1, 0), (0, -1))


def channels(phases):
    """Read each undirected ring edge once, including the closing edge."""
    for left, right in zip(phases, phases[1:] + phases[:1]):
        gap = abs(left - right)
        lag = min(gap, PERIOD - gap)
        if lag:
            yield X if lag == 1 else Z


def mix(a, r):
    """Compute (3 A + R A R^T) / 4 independently of the contraction formula."""
    def entry(i, j):
        conjugate = sum(r[i][k] * a[k][l] * r[j][l] for k in range(2) for l in range(2))
        return Fraction(3 * a[i][j] + conjugate, 4)

    return tuple(tuple(entry(i, j) for j in range(2)) for i in range(2))


def check_schedule(name, phases, expected):
    rows = [[t % PERIOD == p for t in range(18)] for p in phases]
    assert len(rows) == 12 and all(sum(row) == 3 for row in rows)
    totals = list(map(sum, zip(*rows)))
    assert totals == ([0, 0, 12, 0, 0, 0] * 3 if name == "Synchrony" else [2] * 18)

    steps = tuple(channels(phases))
    nx, nz = steps.count(X), steps.count(Z)
    assert (nx, nz) == expected
    a = ((3, 1), (1, 1))
    for cycle in range(1, 4):
        for r in steps:
            a = mix(a, r)
        x = Fraction(a[0][0] - a[1][1], 2)
        y = a[0][1]
        assert a[0][0] + a[1][1] == 4 and y == a[1][0]
        assert (x, y) == (Fraction(1, 2 ** (cycle * nx)), Fraction(1, 2 ** (cycle * nz)))
        assert x * x + y * y < 4  # positive definiteness at half-trace 2
        if cycle == 1:
            print(f"{name}: X={nx}, Z={nz}, x={x}, y={y}, factor={max(x, y)}")


def tensor(weights):
    """Sum the six weighted outer products in the Euclidean D3 chart."""
    out = [[0] * 3 for _ in range(3)]
    for (i, j), weight in zip(combinations(range(3), 2), weights, strict=True):
        for sign, w in zip((1, -1), weight, strict=True):
            out[i][i] += w
            out[j][j] += w
            out[i][j] += sign * w
            out[j][i] += sign * w
    return out


def check_incidence():
    # Six limiting half-traces of 2. Rates are per orientation at unit mesh.
    g = tensor([(2, 2)] * 3)
    assert g == [[8, 0, 0], [0, 8, 0], [0, 0, 8]]
    for rate, expected_gap in [(1, 0), (Fraction(1, 2), 4)]:
        b = tensor([(2 * rate, 2 * rate)] * 3)
        # Both tensors are scalar, so the operator norm is the diagonal gap.
        assert all(g[i][j] - b[i][j] == (expected_gap if i == j else 0)
                   for i in range(3) for j in range(3))
        print(f"Rate {rate}: G = 8 I, B = {b[0][0]} I, gap = {expected_gap}")


if __name__ == "__main__":
    check_schedule("Scrambled", SCRAMBLED, (1, 11))
    check_schedule("Synchrony", SYNCHRONY, (0, 0))
    check_schedule("Wave", WAVE, (12, 0))
    check_schedule("Balanced", BALANCED, (6, 6))
    check_incidence()
