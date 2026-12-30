"""Use the rational polynomial in u=z^(1/3) to isolate the rank change."""
from fractions import Fraction as F
from math import log, prod


def poly(u):
    return 1 + u**8 - 2*u**3


lo, hi = F(4, 5), F(9, 10)
assert poly(lo) > 0 > poly(hi)
for _ in range(80):
    mid = (lo + hi)/2
    if poly(mid) > 0:
        lo = mid
    else:
        hi = mid
assert (hi-lo) < F(1, 10**24)
z = float(((lo+hi)/2)**3)
print(f"z {z:.12f}  kappa {-log(z)/12:.12f}")


def moments(u):
    z = u**3
    nodes = [z, z*z, u**8]
    weights = [(1-z)**2, (1-z)**4/2, poly(u)**2/4]
    m = [sum(w*x**i for w, x in zip(weights, nodes)) for i in range(5)]
    det = (m[0]*m[2]*m[4] + 2*m[1]*m[2]*m[3] - m[2]**3
           - m[4]*m[1]**2 - m[0]*m[3]**2)
    assert det == prod(weights)*prod((x-y)**2 for j,x in enumerate(nodes)
                                     for y in nodes[:j])
    assert m[0]*m[2] > m[1]**2
    return m, det


m, det = moments((lo+hi)/2)
assert 0 < det < F(1, 10**40)
assert moments(F(3,4))[1] > 0
print(f"normalized variance near the root {float(m[2]/m[0]-(m[1]/m[0])**2):.10f}")
