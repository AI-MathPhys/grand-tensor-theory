"""Product effects versus one joint real measurement on two rebits."""
import sympy as sp

J = sp.Matrix([[0,-1],[1,0]])
panel = [sp.diag(1,0), sp.diag(0,1), sp.ones(2)/2]
K = sp.kronecker_product(J, J)
rho = [(sp.eye(4)+s*K)/4 for s in (1,-1)]
for state in rho:
    assert state.T == state and state.trace() == 1
    assert state.is_positive_semidefinite
    assert state[:2,:2]+state[2:,2:] == sp.eye(2)/2
for A in panel:
    for B in panel:
        assert sp.trace(sp.kronecker_product(A, B)*(rho[0]-rho[1])) == 0
effect = (sp.eye(4)+K)/2
assert effect*effect == effect
probs = [sp.trace(effect*s) for s in rho]
assert probs == [1,0]
print("all 9 product tests agree, joint probabilities", *probs)
