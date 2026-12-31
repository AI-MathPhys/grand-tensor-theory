"""Finite ideal receiver. Tensor order is resident label, resident word, outgoing word."""
from itertools import combinations, product
import numpy as np


def writer():
    eye = np.eye(4)
    blocks = [np.zeros((4, 4))]  # label zero means no new record
    for i, j in combinations(range(4), 2):
        v = (eye[i] - eye[j]) / np.sqrt(2)
        sigma = 1 if i == 0 else -1
        blocks.append(np.outer(v, v) / np.sqrt(2)
                      + (np.sqrt(2) + 2*sigma) * np.ones((4, 4)) / 24)
    return np.vstack(blocks)


def branch(r, c, a, w):
    grant = int(c and a and r <= 3)
    swap = np.eye(16).reshape(4, 4, 16).transpose(1, 0, 2).reshape(16, 16)
    blank = np.eye(28, 4)
    action = np.kron(w if not c or grant else blank, np.eye(4))
    return (r, c, a, grant), action @ swap if grant else action


def minimum_grants(w, count):
    # The worst incoming label can delay the first grant.
    available = np.flatnonzero(np.linalg.norm(w.reshape(7, -1), axis=1) > 0)
    costs = [0]*7
    for _ in range(count):
        costs = [1 + min(costs[i] for i in available) if r <= 3 else costs[0]
                 for r in range(7)]
    return min(costs)


if __name__ == "__main__":
    w = writer()
    flags = set()
    for r, c, a in product(range(7), range(2), range(2)):
        flag, op = branch(r, c, a, w)
        assert flag not in flags
        flags.add(flag)
        assert np.linalg.norm(op.T @ op - np.eye(16)) < 1e-12
        for x, y in product(range(4), repeat=2):
            resident, out = (y, x) if flag[-1] else (x, y)
            goal = np.eye(28, 4)[:, x] if c and not flag[-1] else w[:, resident]
            assert np.allclose(op[:, 4*x+y], np.kron(goal, np.eye(4)[:, out]))
    print(f"Orthogonal flag sectors  {len(flags)}")
    # Flip a relative phase. All label effects survive, coherent overlap does not.
    changed = w.copy()
    changed[16:] *= -1
    for v, u in zip(w.reshape(7, 4, 4), changed.reshape(7, 4, 4)):
        assert np.allclose(v.T @ v, u.T @ u)
    fidelity = abs(np.trace(w.T @ changed) / 4)**2
    assert fidelity < 0.1
    print(f"Writer fidelity after phase flip  {fidelity:.6f}")
    # Entangle the arrival with an inaccessible reference, then force refusal.
    bell = np.eye(4).ravel() / 2
    op = branch(5, 1, 1, w)[1]
    psi = np.kron(op, np.eye(4)) @ np.kron(np.eye(4)[0], bell)
    actual = np.linalg.norm(psi.reshape(28, 16) @ bell)**2
    substitute = bell @ (np.eye(16)/16) @ bell
    assert np.isclose(actual, 1) and np.isclose(substitute, 1/16)
    print(f"Return and substitute Bell tests  {actual:.4f}  {substitute:.4f}")
    minima = [minimum_grants(w, n) for n in range(1, 13)]
    assert minima == [n//2 for n in range(1, 13)]
    print("Minimum grants for 1 to 12 intact offers ", *minima)
