"""Exact event-count first loss at fixed stationary mass."""
from fractions import Fraction as F

q = F(1,4)
for eps in [F(1), F(1,4)]:
    a, b = eps*q, eps*(1-q)
    assert (1-q)*a == q*b
    assert a/(a+b) == q
    assert a/b == F(1,3)
    alive = F(1)
    for t in range(1, 9):
        alive *= (1-a)
        assert alive == (1-eps*q)**t
    print("refresh", eps, "stationary loss mass", q, "mean attempts", 1/a,
          "survive 8", alive)
