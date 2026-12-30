"""Check the 16-point law and a qubit reference test exactly."""
from itertools import product
from sympy import Matrix, Rational, symbols, diag, expand

m = symbols("m", real=True)
space = list(product((0, 1), repeat=4))
p = {x: (1+m*(-1)**(x[0]+x[2]))/16 for x in space}
assert expand(sum(p.values())) == 1
for side in (0, 2):
    for pair in product((0, 1), repeat=2):
        assert sum(p[x] for x in space if x[side:side+2] == pair) == Rational(1,4)
for k in (0, 1):
    corr = sum(p[x]*(-1)**(x[k]+x[k+2]) for x in space)
    assert expand(corr) == (m if k == 0 else 0)
v = Matrix([1, 0, 0, 1])
bell = v*v.T/2
dephased = diag(1,0,0,1)/2
assert (bell*dephased).trace() == Rational(1,2)
assert sum(abs(x)*n for x,n in (bell-dephased).eigenvals().items()) == 1
print("mass 1, uniform marginals, correlations m and 0, Bell trace distance 1/2")
