"""Check the endpoint of the conditional slab estimate with rational arithmetic."""
from fractions import Fraction as F

e, s = F(39, 250), F(2, 3)
assert 2*e+s < 1
root_discriminant = F(44, 375)
assert (1-s)**2-4*e*e == root_discriminant**2
r = (1-s-root_discriminant)/(2*e)
assert 0 < r < 1 and e*r*r-(1-s)*r+e == 0
assert r == F(9,13)
print("row bound", 2*e+s, "decaying root", r)
