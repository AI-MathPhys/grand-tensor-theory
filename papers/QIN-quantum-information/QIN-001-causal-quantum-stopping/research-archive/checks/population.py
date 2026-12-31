"""Check archived scalar implications, not the quantum reduction. Run with Python 3.10+."""
from fractions import Fraction as F
from math import isqrt


def upper_root(x):
    unit = 10**15
    return F(isqrt((unit**2*x.numerator)//x.denominator)+1, unit)


def require(test):
    if not test:
        raise ArithmeticError("Failed interval comparison")


lo, hi = F(1, 8704), F(1, 8192)
h, g = 7*lo, F(1, 8)+7*lo
a, lam = F(1, 16), F(15, 16)
margin = F(1, 10**6)
threshold = F(1, 512) - margin
# Round 19, k=1. The upper endpoints maximize the budget and minimize
# the lower bound on b. The lower endpoints maximize reciprocal factors.
b = threshold/(F(1, 32) + 7*hi)
mu = lam*hi
budget = a*7*hi + (F(1, 32)+7*hi)*lam*2*hi + margin
require(b > F("0.0608") and mu < F("0.000115") and budget < F("0.0000618"))
require(10*512*hi/(1-33*hi) < 1)
c = 1/g+1/(512*h)+(upper_root(1/g)+upper_root(1/h))**2/510
require(c < F("13.28"))
require(16*F("0.0000618")*F("13.28") < F("0.466")**2*F("0.0608"))
require(16*F("0.000115") < F("0.175")**2*F("0.0608"))
floor = F("0.0608")*(1-F("0.641")**2)
require(floor > F(1,32))
print("PASS  Round 19 scalar bounds at k=1. Probability lower estimate assuming the archived inequalities", float(floor))
# Round 20, stationary and free replacement weights in the binary example.
rows = ((F(1, 10), F(9, 10)), (F(3, 5), F(2, 5)))
pi = (F(2, 5), F(3, 5))
require(all(sum(pi[i]*row[j] for i, row in enumerate(rows)) == pi[j] for j in range(2)))
require(min(row[j]/pi[j] for row in rows for j in range(2)) == F(1, 4))
require(sum(min(pair) for pair in zip(*rows)) == F(1, 2))
print("PASS  Round 20 binary example. Fixed target 1/4, optimized target 1/2.")
