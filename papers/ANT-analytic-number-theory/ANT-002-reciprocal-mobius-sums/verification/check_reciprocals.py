"""GTT-ANT-002. Small reciprocal sums and exact unit centering."""
from cmath import exp, pi
from math import isclose
from sympy import mobius

M = 23
primes = (23, 29, 31, 37, 41, 43)
mu = [0] + [int(mobius(n)) for n in range(1, M+1)]
values = {}
for p in primes:
    assert M <= p < 2*M
    # Multiply by p-1 to keep centering integral.
    delta = [(p-1)*int(n == 2)-int(n != 0) for n in range(p)]
    assert sum(delta) == 0 and delta[0] == 0
    for k in range(1, p):
        total = 0j
        for n in range(1, M+1):
            if n % p:
                inv = pow(n, -1, p)
                assert inv*n % p == 1
                total += mu[n]*exp(2j*pi*((inv*k) % p)/p)
            values[p, k, n] = abs(total)
    for k in range(1, p):
        for n in range(1, M+1):
            assert isclose(values[p,k,n], values[p,p-k,n], abs_tol=1e-11)

separate = sum(max(v for (q,k,n), v in values.items() if q == p)
               for p in primes)
common = max(sum(values[p,k,n] for p in primes)
             for k in range(1, min(primes)) for n in range(1, M+1))
assert separate > common + 1e-8
print(f"Prime-dependent maxima {separate:.6f}, common small k and N {common:.6f}")
