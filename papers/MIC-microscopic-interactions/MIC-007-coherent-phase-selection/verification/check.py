"""A finite-time orientation control, independent of stationary counting."""
from sympy import Matrix, I, symbols, expand, factorial

u = symbols("u", nonzero=True)
gamma = symbols("gamma", nonnegative=True)
H = Matrix([[0,1,u],[1,0,1],[1/u,1,0]])  # u = exp(i Phi)


def step(rho):
    off = Matrix(3, 3, lambda i,j: rho[i,j] if i != j else 0)
    return -I*(H*rho-rho*H)-gamma*off


rho = Matrix.diag(1,0,0)
for n in range(4):
    coeff = expand((rho[1,1]-rho[2,2])/factorial(n))
    assert rho.trace().expand() == int(n == 0)
    if n < 3:
        assert coeff == 0
    rho = step(rho)
assert expand(coeff-I*(u-1/u)) == 0
assert coeff.subs(u, I) == -2 and coeff.subs(u, -I) == 2
print("triangle population imbalance, cubic coefficient at +/- pi/2", -2, 2)
