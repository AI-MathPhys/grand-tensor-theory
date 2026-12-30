"""Enumerate the binary-cell filling and the commutator Gram polynomials."""
from itertools import combinations, combinations_with_replacement, product
import sympy as sp

bits = list(product([0, 1], repeat=4))
planes = list(combinations(range(4), 2))
rows = [(b, i) for b in bits for i in range(4) if not b[i] and any(b[i+1:])]
cols = [(b, i, j) for b in bits for i, j in planes if not b[i] and not b[j]]
R = sp.zeros(len(rows), len(cols))
for a, (b, i) in enumerate(rows):
    for j in range(i+1, 4):
        if b[j]:
            R[a, cols.index((b[:j]+(0,)*(4-j), i, j))] = 1
assert R.shape == (17, 24)
# Sylvester's criterion, exact arithmetic.
M = 6*sp.eye(17)-R*R.T
assert all(M[:j, :j].det() > 0 for j in range(1, 18))
T = R*sp.Matrix([[int(p == (i, j)) for p in planes] for _, i, j in cols])
eig = sorted((T.T*T).eigenvals().items())
assert eig == [(2, 3), (4, 1), (6, 1), (8, 1)]
# Expand in the ten Gram entries. The 4 by 4 determinant relation is degree 4.
G = {(i, j): sp.Symbol(f"g{i}{j}") for i, j in combinations_with_replacement(range(4), 2)}


def g(i, j):
    return G[min(i, j), max(i, j)]


monomials = [a*b for a,b in combinations_with_replacement(G.values(), 2)]
poly = [sp.Poly(g(i,k)*g(j,l)-g(i,l)*g(j,k), *G.values())
        for (i,j),(k,l) in combinations_with_replacement(planes, 2)]
rank = sp.Matrix([[p.coeff_monomial(m) for m in monomials] for p in poly]).rank()
assert rank == 20
print("filling shape", R.shape, "strict norm bound verified")
print("Gram eigenvalues and multiplicities", eig)
print("pairings and rank", len(poly), rank)
