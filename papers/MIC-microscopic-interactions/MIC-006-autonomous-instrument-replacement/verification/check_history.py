"""GTT-MIC-006. Logical checks for the registered A1 construction.

Run with python3 and SymPy, with assertions enabled. No graph propagation
is simulated here. Overapproximating the write support is conservative
for lower bounds, even if some labels have zero amplitude on a given input.
"""
from itertools import combinations, product

import sympy as sp


def check_instrument():
    eye = sp.eye(4)
    s = sp.ones(4, 1) / 2
    S = s * s.T
    edges = list(combinations(range(4), 2))
    K, unsigned = [], []
    for i, j in edges:
        d = (eye[:, i] - eye[:, j]) / sp.sqrt(2)
        c = (sp.sqrt(2) + (2 if i == 0 else -2)) / 6
        D = d * d.T / sp.sqrt(2)
        K.append(D + c*S)
        unsigned.append(D + abs(c)*S)
    for op, sign in [(K, -1), (unsigned, 1)]:
        assert sum((b.H*b for b in op), sp.zeros(4)).applyfunc(sp.simplify) == eye
        for e, f in combinations(range(6), 2):
            if set(edges[e]).isdisjoint(edges[f]):
                assert (op[e].H*op[f] - sign*S/18).applyfunc(sp.simplify) == sp.zeros(4)
    star = sum((b.H*b for b in K[:3]), sp.zeros(4))
    leaf = sp.Matrix([0, 1, -1, 0])/sp.sqrt(2)
    center = sp.Matrix([3, -1, -1, -1])/sp.sqrt(12)
    assert sp.simplify((leaf.H*star*leaf)[0]) == sp.Rational(1, 4)
    assert sp.simplify((center.H*star*center)[0]) == 1
    # One-based records 3 and 4 correspond to edges 14 and 23.
    v = (s + (eye[:, 1]-eye[:, 2])/sp.sqrt(2))/sp.sqrt(2)
    for op, sign in [(K, -1), (unsigned, 1)]:
        assert sp.simplify(2*(v.H*op[2].H*op[3]*v)[0]) == sp.Rational(sign, 18)


def step(state, command, offered, mark=True, request_link=True):
    # Stored label 0 means retry. A written label is in 1,...,6.
    # Receipt 1 is neutral, 2 no request, 0 unmarked, 3 marked.
    request = offered and request_link and state <= 3
    receipt = (3 if mark else 0) if request else (2 if offered else 1)
    paid = command == "R" and receipt == 3
    if command == "C" or paid:
        targets = range(1, 7)
    else:
        targets = (0,) if offered else (state,)
    return receipt, int(paid), targets


def advance(cost, command, offered):
    # Minimum payment count reaching each possible stored label.
    out = {}
    for r, n in cost.items():
        _, paid, targets = step(r, command, offered)
        for t in targets:
            out[t] = min(out.get(t, n+paid), n+paid)
    return out


def check_counts():
    initial = dict.fromkeys(range(1, 7), 0)  # initial write
    masks = 0

    def visit(cost, k, offers):
        nonlocal masks
        if k:
            masks += 1
            assert min(cost.values()) >= offers//2
        if k < 14:
            for o in (0, 1):
                visit(advance(cost, "R", o), k+1, offers+o)

    visit(initial, 0, 0)
    assert masks == 32766
    # C always writes. V is a vacant R. Split into runs at C.
    mixed = 0
    for k in range(1, 9):
        for word in product("CRV", repeat=k):
            cost = initial
            for symbol in word:
                cost = advance(cost, "C" if symbol == "C" else "R", symbol != "V")
            bound = sum(run.count("R")//2 for run in "".join(word).split("C"))
            assert min(cost.values()) >= bound
            mixed += 1
    cost = initial
    for n in range(1, 101):
        for cmd in "CRR":
            cost = advance(cost, cmd, True)
        assert min(cost.values()) >= n
    # A marked continuing write does not displace a client.
    assert step(1, "C", True)[:2] == (3, 0)
    assert step(1, "R", True, mark=False)[:2] == (0, 0)
    assert step(1, "R", True, request_link=False)[:2] == (2, 0)
    assert step(5, "R", True)[2] == (0,)
    assert step(0, "R", False)[2] == (0,)
    assert step(0, "R", True)[:2] == (3, 1)
    print(f"{masks} offer masks, {mixed} mixed patterns, 100 CRR prefixes passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks.")
    check_instrument()
    print("Signed isometry, interference and first-request controls passed.")
    check_counts()
