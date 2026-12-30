"""GTT-ANT-003. Exact singular diagonal and a finite Schur control."""
import sympy as s

x, y = s.symbols("x y")
for n in range(9):
    p = s.legendre(n, x)
    divided = s.cancel((p-p.subs(x, y))/(x-y))
    Dp = (s.integrate(divided, (y, -1, x))
          - s.integrate(divided, (y, x, 1)))/2
    assert s.expand(Dp-s.harmonic(n)*p) == 0

# Positive low projection, coercive complement, negative exact Schur value.
H = s.Matrix([[1, 2], [2, 3]])
low, cross, high = H[0,0], H[0,1], H[1,1]
schur = low-cross**2/high
assert low > 0 and high > 0 and schur < 0
assert low-cross**2/2 <= schur <= low
print("Verified degrees 0 through 8 and the Schur counterexample.")
