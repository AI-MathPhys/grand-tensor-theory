"""Incident-edge projections and a real mixing control on K4."""
from itertools import combinations
import sympy as sp

B = sp.zeros(4, 6)
for j,(a,b) in enumerate(combinations(range(4),2)):
    B[a,j], B[b,j] = -1, 1
P = sp.eye(6)-B.T*B/4
assert P*P == P and B*P == sp.zeros(4,6)
u, v = P[:,0], P[:,1]
assert u.dot(u) == v.dot(v) == sp.Rational(1,2)
assert u.dot(v) == -sp.Rational(1,4)
perp = v-u*(u.dot(v)/u.dot(u))
A, C = u*u.T, v*v.T
D = A*C-C*A
assert D != sp.zeros(6) and sp.trace(D**3) == 0
assert perp.dot(perp) == sp.Rational(3,8)
print("norm squared, overlap, residual squared", u.dot(u), u.dot(v), perp.dot(perp))
print("noncommuting real pair, cubic trace", sp.trace(D**3))
