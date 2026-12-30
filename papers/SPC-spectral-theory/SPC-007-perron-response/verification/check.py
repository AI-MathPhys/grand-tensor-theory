"""Check Perron curvature by independent projector differentiation."""
from sympy import Matrix, eye, Rational, symbols, trace

u, v = symbols("u v", real=True)
r = Matrix([1+u, 1-u])
l = Matrix([[1+v, 1-v]])/2
P = r*l/(l*r)[0]
L = (eye(2)+P)/2
base = {u: 0, v: 0}
P0 = P.subs(base)
Q = eye(2)-P0
S = (L.subs(base)-eye(2)+P0).inv()*Q
assert L.trace().simplify() == Rational(3, 2) and L.det().simplify() == Rational(1, 2)
a, b = [P.diff(x).subs(base) for x in (u, v)]
direct = trace(P0*(a*b-b*a))
x, y = [L.diff(t).subs(base) for t in (u, v)]
terms = [trace(P0*(x*S**n*y-y*S**n*x)) for n in (1, 2)]
assert direct == terms[1] == -1 and terms[0]*2 == 1
print("direct, one resolvent, two resolvents", direct, *terms)
