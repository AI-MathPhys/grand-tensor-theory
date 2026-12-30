"""Compare the original matrix with a primitive two-bit shift."""
from sympy import Matrix, eye, ones, zeros

A = Matrix([[0,0,1,1],[1,1,0,0],[1,0,0,1],[0,1,1,0]])/2
B = Matrix([[1,1,0,0],[0,0,1,1],[1,1,0,0],[0,0,1,1]])/2
I = eye(4)
U = ones(4)/4
assert B**2 == U
for P, expected in [(A, 3), (B, 2)]:
    assert U*P == P*U == U
    Z = (I-P+U).inv()-U
    M = Z+Z.T-(I-U)
    assert M == Z.T*(I-P.T*P)*Z and M.rank() == expected
    if P == B:
        h = Matrix([0, 0, 1, 1])
        f = (I-P)*h
        assert f == Matrix([0, -1, 1, 0]) and M*f == zeros(4, 1)
print("centered response ranks 3 and 2. The shift has a nonzero null current.")
