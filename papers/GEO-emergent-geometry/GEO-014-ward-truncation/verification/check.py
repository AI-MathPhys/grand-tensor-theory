"""Check the frozen Ward defect by exact traces and moving frames."""
import sympy as sp

a, gap, t, u = sp.symbols("a gap t u", positive=True)
D = sp.diag(a, a+gap)
R = sp.Matrix([[0,1],[-1,0]])
N = sp.Matrix([[0,1],[1,0]])
C = D.inv()


def comm(A, B):
    return A*B - B*A


assert sp.simplify(sp.trace(C*N*C*comm(R,D)-C*comm(R,N))) == 0
O = sp.Matrix([[sp.cos(t),sp.sin(t)],[-sp.sin(t),sp.cos(t)]])
family = O*(D+u*N)*O.T
e = sp.Matrix([1,0])


def mixed(v):
    return sp.simplify(sp.diff(-sp.log((v.T*family*v)[0]), t, u).subs({t:0,u:0}))


frozen, moving = mixed(e), mixed(O*e)
assert frozen == -2/a and moving == 0
assert sp.simplify(comm(R/gap, D)) == N
assert sp.simplify(frozen/gap+2/(a*gap)) == 0
print("frozen", frozen, "moving", moving)
print("fixed commutator", sp.simplify(frozen/gap))
