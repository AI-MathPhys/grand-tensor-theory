"""A sign ambiguity for a trace pairing on the rank-four symplectic Lie algebra."""
import sympy as sp

J = sp.zeros(4)
J[:2,2:] = sp.eye(2)
J[2:,:2] = -sp.eye(2)
X = sp.zeros(4)
X[0,2] = 1
Y = X.T
Z = X*Y-Y*X
basis = (X, Y, Z)
assert all(B.T*J+J*B == sp.zeros(4) for B in basis)
assert all(sp.trace(A*B) == sp.trace((-A)*(-B)) for A in basis for B in basis)
cubic = lambda x,y,z: sp.trace((x*y-y*x)*z)
assert cubic(X,Y,Z) == 2 and cubic(-X,-Y,-Z) == -2
print("triple before and after negation", cubic(X,Y,Z), cubic(-X,-Y,-Z))
