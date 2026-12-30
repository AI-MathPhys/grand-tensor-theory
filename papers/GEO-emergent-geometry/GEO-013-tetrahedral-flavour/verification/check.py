"""Tetrahedral rank, CP controls and antiunitary convention."""
from sympy import Matrix, I, eye, diag, im

V = Matrix([[1,0,0],[0,1,0],[-1,-1,0],[0,0,1],[1,0,-1],[0,1,1]])
rows = [(V.row(i).T*V.row(i)).reshape(1, 9) for i in range(V.rows)]
assert Matrix.vstack(*rows).rank() == 6
G = V.T*V
matched = [G.inv()*(V.row(i).T*V.row(i) + V.row(5-i).T*V.row(5-i)) for i in range(3)]
assert all(x*y == y*x for x in matched for y in matched)


def cp(a, b):
    return im(((a*b-b*a)**3).trace())


A = diag(1, 2, 4)
B = Matrix([[4, 1, -I], [1, 5, 1], [I, 1, 6]])
assert B.is_positive_definite
assert cp(A, B) != 0 and cp(A, B.conjugate()) == -cp(A, B)
assert cp(A, B.applyfunc(lambda z: z.as_real_imag()[0])) == 0
assert cp(diag(1, 1, 4), B) == 0
J = diag(I, -I)
E = (eye(2)-I*J)/2
assert J.conjugate() == -J and E.conjugate() == E
print("rank 6, commuting matchings, CP pair", cp(A, B), cp(A, B.conjugate()))
