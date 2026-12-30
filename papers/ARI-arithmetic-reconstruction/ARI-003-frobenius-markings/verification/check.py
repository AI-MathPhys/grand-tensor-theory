"""A marked symplectic chart in characteristic zero. No arithmetic data are used."""
import sympy as sp

I = sp.eye(2)
Z = sp.zeros(2)
form = Z.row_join(I).col_join((-I).row_join(Z))
F = Z.row_join(-I).col_join(I.row_join(Z))
S = sp.Matrix([[2,3],[3,-1]])
shear = I.row_join(S).col_join(Z.row_join(I))
assert shear.T*form*shear == form
G = shear*F*shear.inv()
assert F.charpoly().all_coeffs() == G.charpoly().all_coeffs()
chart = lambda M: M[:2,:2]*M[2:,:2].inv()
D = chart(G)-chart(F)
assert D == S and chart(F) == Z
q = lambda a,b: (sp.Matrix([[a,b]])*D*sp.Matrix([a,b]))[0]
u, v, w = q(1,0), q(0,1), q(1,1)
assert (w-u-v)/2 == S[0,1]
print("fixed spectrum, three coordinate probes", u, v, w)
