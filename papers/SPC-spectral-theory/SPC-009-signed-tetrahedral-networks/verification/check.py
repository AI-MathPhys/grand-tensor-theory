"""Compare the signed transfer on pairs with its two blocks in every tree gauge."""
from itertools import combinations, product
import numpy as np


def enumerate_sectors(n, edges):
    degree = 2 * len(edges) // n
    assert all(sum(i in edge for edge in edges) == degree for i in range(n))
    # One representative for each class, with all tree labels positive.
    seen, tree = {0}, set()
    while len(seen) < n:
        edge = next(e for e in edges if len(seen.intersection(e)) == 1)
        tree.add(edge)
        seen.update(edge)
    chords = [e for e in edges if e not in tree]
    weights = []
    for signs in product([1, -1], repeat=len(chords)):
        labels = dict(zip(chords, signs))
        base = np.zeros((n, n))
        full = np.kron(np.eye(n), np.eye(2) - np.ones((2, 2)))
        for i, j in edges:
            a = labels.get((i, j), 1)
            base[i, j] = base[j, i] = a
            full[2*i:2*i+2, 2*j:2*j+2] = -a
            full[2*j:2*j+2, 2*i:2*i+2] = -a
        full /= 2 * degree + 1
        eig = np.linalg.eigvalsh(full)
        pred = np.sort(np.r_[np.ones(n), -1 - 2*np.linalg.eigvalsh(base)])
        assert np.allclose(eig, pred/(2*degree+1), atol=1e-12, rtol=0)
        assert np.isclose(max(abs(eig)), 1) == all(x == 1 for x in signs)
        direct = [np.linalg.norm(np.linalg.matrix_power(full, t), 'fro')**2
                  for t in (0, 1, 5, 20)]
        assert np.allclose(direct, [sum(eig**(2*t)) for t in (0, 1, 5, 20)])
        weights.append(direct)
    fraction = weights[0]/np.sum(weights, axis=0)
    assert np.allclose(fraction[:2], 1/len(weights))
    print(n, len(weights), *(f"{p:.6f}" for p in fraction))


enumerate_sectors(4, list(combinations(range(4), 2)))
enumerate_sectors(6, list(product(range(3), range(3, 6))))
enumerate_sectors(8, [(i, j) for i, j in combinations(range(8), 2)
                      if (i ^ j).bit_count() == 1])
