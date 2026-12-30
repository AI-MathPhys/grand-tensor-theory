"""Exact record erasure and first-return checks for a qubit reset."""
from sympy import Matrix, Rational, eye, zeros, kronecker_product

J = kronecker_product(eye(2), eye(2)/2)
for rate in [0, Rational(1, 4), Rational(3, 4), 1]:
    branches = [rate*J, (1-rate)*J]
    assert sum(branches, zeros(4)) == J
    for n in range(1, 10):
        hits = sum(rate*(1-rate)**i for i in range(n))
        assert hits+(1-rate)**n == 1
# Columns stand for silence, plus and minus.
D = Matrix([[1, 0, 0], [0, 1, 1]])
event, plus = Matrix([[0, 1, 1]]), Matrix([[0, 1, 0]])
assert D.col_join(event).rank() == 2
assert D.col_join(plus).rank() == 3
delta = D.nullspace()[0]
assert (event*delta)[0] == 0 and (plus*delta)[0] != 0
print("4 reset refinements, 9 horizons. Occurrence identifiable, score ambiguous.")
