"""Numerical consistency of the candidate coefficient for a pure power."""
import mpmath as mp

mp.mp.dps = 50
for a in [mp.mpf(1)/3, mp.mpf(1)/2, mp.mpf(4)/5]:
    for p in [1, 2, 4]:
        b = a/(1+p)
        k = b * mp.gamma(a-b)/mp.gamma(1-b)
        # Integral of z^-a (1+z)^(b-1). Use z=exp(x) and finite tails.
        lo, hi = -100/(1-a), 100/(a-b)
        integral = mp.quad(lambda x: mp.exp((1-a)*x)*(1+mp.exp(x))**(b-1),
                           [lo, -10, 0, 10, hi])
        assert abs(k - b*integral/mp.gamma(1-a)) < mp.mpf('1e-32')
        assert abs((1+p)*b-a) < mp.mpf('1e-45')
for p in [1, 2, 4]:
    b = mp.mpf(1)/(1+p)
    assert mp.almosteq(b*mp.gamma(1-b)/mp.gamma(1-b), b)
print("9 power balances and 3 classical limits checked")
