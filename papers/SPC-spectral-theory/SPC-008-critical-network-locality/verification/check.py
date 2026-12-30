"""Exact gradient and winding checks on a lazy triangle."""
from sympy import Matrix, diag, symbols, eye, ones, log, diff, exp

t = symbols("t", positive=True)
z = symbols("z", real=True)
P = (ones(3)+eye(3))/4
phi = [0, 1, -1]
D = diag(*(t**v for v in phi))
L = Matrix(3, 3, lambda i, j: P[i,j]*t**(phi[j]-phi[i]))
assert L == D.inv()*P*D
C = Matrix(3, 3, lambda i, j: P[i,j]*t**([0,1,-1][(j-i)%3]))
rho = (2+t+1/t)/4
assert C*ones(3, 1) == rho*ones(3, 1)
assert (D.inv()*C*D).charpoly().as_expr().simplify() == C.charpoly().as_expr().simplify()
pressure = log(rho.subs(t, exp(z)))
d4 = diff(pressure, z, 4).subs(z, 0)
# Steps have law (-1, 0, 1) with probabilities (1/4, 1/2, 1/4).
second = diff(pressure, z, 2).subs(z, 0)
assert 2*second == 1 and d4 == second-3*second**2 and 4*d4 == -1
print("gradient cancels. Circulation fourth cumulant", d4)
