"""GTT-ANT-005. Synthetic contact only, no L-function computation."""
import sympy as s

x, t, b, u = s.symbols("x t b u", positive=True)
m = 1-b*s.exp(-t)*s.cos(x)
assert s.simplify(m.diff(t)-m.diff(x, 2)) == 0
assert s.simplify(m.subs({t: s.log(b), x: 0})) == 0
# At t=log(b)-h the positive half-width u obeys h=-log(cos u).
h = -s.log(s.cos(u))
mass = 2*(s.tan(u)-u)
assert s.limit(2*u/s.sqrt(h), u, 0, dir="+") == 2*s.sqrt(2)
assert s.limit(mass/h**s.Rational(3, 2), u, 0, dir="+") == 4*s.sqrt(2)/3
print("Verified the two contact asymptotics on one period.")
