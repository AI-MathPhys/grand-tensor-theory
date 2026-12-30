"""An exact instantaneous Fourier triad and its conjugate on the 3-torus."""
import sympy as s

V = s.Matrix
u = {(1,0,0): V([0,1,0]), (0,2,0): V([1,0,0]),
     (1,2,0): s.I*V([2,-1,0])}
u.update({tuple(-V(k)): v.conjugate() for k, v in u.items()})
K = E = Y = D = J = total = 0
for k, v in u.items():
    assert V(k).dot(v) == 0
    lam = s.sqrt(V(k).dot(V(k)))
    # Leray projection drops out of the inner product with v.
    nonlinear = s.zeros(3, 1)
    for p, w in u.items():
        q = tuple(V(k)-V(p))
        if q in u:
            nonlinear -= s.I*w.dot(V(q))*u[q]
    transfer = s.re(v.conjugate().dot(nonlinear))
    energy = v.conjugate().dot(v)
    K += energy
    E += lam*energy
    Y += lam**2*energy
    D += lam**3*energy
    total += transfer
    J += lam*transfer
assert total == 0 and J != 0
var = D-Y**2/E
assert var > 0 and Y**2/E > E**3/K**2
nu = s.Symbol("nu", positive=True)
slope = 2*(J-nu*D)
residual = J**2/var - 2*nu*slope - 4*nu**2*Y**2/E
assert s.simplify(residual-(J-2*nu*var)**2/var) == 0
print("kinetic transfer", total, "critical transfer", J)
print("strict dispersion and square identity verified")
