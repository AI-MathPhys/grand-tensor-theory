"""GTT-ANT-004. Two rational filters with d=1, x=2 and k=2."""
from fractions import Fraction as F


def moment(coeffs, y):
    return sum(F(b, (y+j)**2) for j, b in enumerate(coeffs))


bad = [-1, 4]
assert moment(bad, 1) == 0 and moment(bad, 2) == F(7, 36)
assert bad[0] < 0  # negative at infinity

# W(u)=1-40 exp(-u)+81 exp(-2u) is positive for u >= 4,
# since exp(4) > 40 by the Taylor lower bound.
from math import factorial
assert sum(F(4**j, factorial(j)) for j in range(6)) > 40
good = [1, -40, 81]
T = moment(good, 2)
assert moment(good, 1) == 0 and T > 0
assert sum(map(abs, good)) >= max(2*T/4**2, 6*T/4**3)
print("Feasible target at L=4", T)
