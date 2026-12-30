"""GTT-ANT-001. Exact quartic equality case, independent of root finding."""
import sympy as s

x, r, z, c = s.symbols("x r z c")
f = x**3 + 3*x**2 - 8
g = 4*c**3 - 21*c**2 + 24*c - 8
assert s.Poly(f).count_roots(1, 2) == 1
assert s.Poly(g).count_roots(3, 4) == 1 and s.discriminant(g, c) < 0
C = (3*x**2 + 12*x + 16)/(x**2 + 3*x + 4)
r2 = 3*x/((x+1)**2*(x+4))


def vanishes(expr):
    # All denominators in x are nonzero at the positive root.
    numerator, denominator = s.fraction(s.cancel(expr))
    assert s.gcd(denominator, f, x).is_number
    return s.rem(numerator, f, x) == 0


assert vanishes(g.subs(c, C))
P = (z+x*r)**2 * (z**2+C)
heat = P - P.diff(z, 2)/2 + P.diff(z, 4)/8
expected = (z-r)**3 * (z+(2*x+3)*r)
for a in s.Poly(heat-expected, z).all_coeffs():
    assert vanishes(s.rem(a, r**2-r2, r))
print("Verified cubic and triple collision for the quartic extremizer.")
