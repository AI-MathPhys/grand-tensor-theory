"""Exact rank check for timelike probes in signature (-+++)."""
from itertools import combinations, combinations_with_replacement
from sympy import Matrix, eye, diag

g = diag(-1, 1, 1, 1)
pairs = list(combinations_with_replacement(range(4), 2))
trace = Matrix([[g[i, j] for i, j in pairs]])
basis = eye(3).columnspace()
spatial = [s * v for v in basis for s in (1, -1)]
spatial += [v + w for v, w in combinations(basis, 2)]
axes = [Matrix([2, *v]) for v in spatial] + [Matrix([1, 0, 0, 0])]


def contraction(v):
    length = -(v.T * g * v)[0]
    assert length > 0
    return Matrix([[(1 if i == j else 2)*v[i]*v[j]/length for i, j in pairs]])


D = Matrix.vstack(*(contraction(v) for v in axes))
T = Matrix.ones(10, 1) * trace
paired = Matrix.vstack((D + T)[:9, :], (D + 2*T)[0, :])
ranks = [X.rank() for X in (paired, D + T, 4*D + T, T)]
assert ranks == [10, 10, 9, 1]
print("paired, single, trace-blind, scalar-only ranks", ranks)
