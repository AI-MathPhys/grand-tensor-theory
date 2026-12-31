"""Intact competition. Compute marginals forward and bound both command effects backward."""
from itertools import combinations
import numpy as np

I = np.eye(4)
H = np.array([[2, 1, 0, 0], [1, -1, 0, -1], [0, 0, -1, 0], [0, -1, 0, 0]])
vals, basis = np.linalg.eigh(H)
U = (basis * np.exp(-1.75j*vals)) @ basis.T


def contest(bits):
    branches = []
    for bit, (i, j) in zip(bits, combinations(range(4), 2)):
        v = (I[i] - I[j]) / np.sqrt(2)
        c = abs(np.sqrt(2) + (2 if i == 0 else -2)) / 6
        branches.append(U @ (np.outer(v, v)/np.sqrt(2)
                             + (-1)**int(bit)*c*np.ones((4, 4))/4))

    def write(x, group=None, adj=False):
        ws = branches if group is None else branches[3*group:3*group+3]
        if adj:
            return sum(w.conj().T @ x @ w for w in ws)
        return sum(w @ x @ w.conj().T for w in ws)

    def back(x, group):
        return write(write(write(x, group, True), adj=True), adj=True)

    assert np.allclose(write(I), I) and np.allclose(write(I, adj=True), I)
    b = back(I, 0)
    x, y = 0*I, b
    rho, tau = I/4, 0*I
    paid = []
    for date in range(1, 6):
        a, t = write(write(rho)), write(write(tau))
        p = np.trace(write(t, 0)).real
        paid.append(p)
        assert abs(p - np.trace(x)/4) < 1e-12
        if date == 5:
            break
        rho = write(write(a, 0)) + p*I/4
        tau = write(write(a, 1)) + U @ write(t, 1) @ U.conj().T
        assert abs(np.trace(rho+tau) - 1) < 1e-12
        x, y = (back(write(x, adj=True), 0) + back(write(y, adj=True), 1),
                back(U.conj().T @ y @ U, 1) + np.trace(x)*b/4)
    lower, upper = [], []
    for effect in (x, y):
        diag = effect.diagonal().real
        off = effect - np.diag(diag)
        radius = (abs(off.real) + abs(off.imag)).sum(axis=1)
        lower.extend(diag - radius)
        upper.extend(diag + radius)
    return np.array(paid), min(lower), max(upper)


if __name__ == "__main__":
    g, _, hi = contest("000111")
    r, lo, _ = contest("100110")
    assert g[0] == r[0] == 0 and min((r-g)[1:]) > 0.0006
    assert hi < 0.23429 and lo > 0.23511
    print("Date  target      rival       difference")
    for n, (u, v) in enumerate(zip(g, r), 1):
        print(f"{n:4d}  {u:.8f}  {v:.8f}  {v-u:.8f}")
    print(f"Date 5 upper for target {hi:.8f}, lower for rival {lo:.8f}")
