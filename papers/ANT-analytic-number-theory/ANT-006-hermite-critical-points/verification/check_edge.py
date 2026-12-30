"""GTT-ANT-006. Rational isolation for s=t=c0=1."""
import sympy as s

z = s.Symbol("z")
for m in [1, 2, 4, 8, 16]:
    p = s.Poly(z*s.prod((z+1+2*j)**2+1 for j in range(m)), z)
    he = [s.Poly(1, z), s.Poly(z, z)]
    for n in range(1, p.degree()):
        he.append(he[1]*he[n]-n*he[n-1])
    via_hermite = sum(p.nth(j)*he[j] for j in range(p.degree()+1))
    term = p.set_domain(s.QQ)
    total = term
    for j in range(1, m+1):
        term = term.diff().diff().mul_ground(-s.Rational(1, 2*j))
        total += term
    assert (total-via_hermite).is_zero
    intervals = via_hermite.intervals(eps=s.Rational(1, 10**10))
    (lo, hi), mult = intervals[-1]
    assert via_hermite.count_roots(hi+1/s.Integer(10**10), s.oo) == 0
    offset = s.N((lo+hi)/2-s.log(m), 9)
    print(m, (lo, hi), "multiplicity", mult, "offset", offset)
