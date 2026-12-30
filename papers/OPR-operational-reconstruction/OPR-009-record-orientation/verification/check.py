"""Orientation tests for a three-edge loop and a two-state sampler."""
from itertools import product
from sympy import Matrix, Rational, eye

flip = Matrix([[0, 1], [1, 0]])
pos = (3*eye(2)+flip)/4
neg = flip*pos
assert pos.det() == Rational(1, 2) and neg.det() == -pos.det()
seen = set()
for cw, first in product([1, 2], [pos, neg]):
    edges = [first, pos, pos]
    loop = edges[2]*edges[1]*edges[0]
    seen.add((cw**3, loop.det()))
    for U in product([eye(2), flip], repeat=3):
        K = [U[(i+1)%3]*edges[i]*U[i].T for i in range(3)]
        assert (K[2]*K[1]*K[0]).det() == loop.det()
assert len(seen) == 4
# Symmetric rate 1 at t = log(2), then at the first jump.
fixed = (eye(2)+flip)/2 + (eye(2)-flip)/8
assert fixed.det() == Rational(1, 4) and flip.det() == -1
print("4 combinations, 8 label choices each. Fixed and stopped determinants", fixed.det(), flip.det())
