"""Two hard-core excitations in two complete graphs joined by one edge."""
from itertools import combinations, product
from math import cos, pi, sin, sqrt
import numpy as np


def reduced(m, g):
    # Each clique is represented by its bridge bit and ordinary population.
    states = [s for s in product(range(2), range(3), range(2), range(3))
              if sum(s) == 2]
    h = np.zeros((len(states), len(states)))
    initial = np.zeros(len(states))
    for k, (a, i, b, j) in enumerate(states):
        h[k, k] = (i*(m-1-i) + j*(m-1-j)
                   + g*((a+i == 2) + (b+j == 2) + a*b))
        if not a and i:
            h[k, states.index((1, i-1, b, j))] = sqrt(i*(m-i))
        if not b and j:
            h[k, states.index((a, i, 1, j-1))] = sqrt(j*(m-j))
        if a and not b:
            h[k, states.index((0, i, 1, j))] = 1
        if a+i == b+j == 1:
            initial[k] = sqrt((1 if a else m-1)*(1 if b else m-1))/m
    h += h.T - np.diag(h.diagonal())
    return states, h, initial


def compare_full(m, g):
    states, h, initial = reduced(m, g)
    pairs = list(combinations(range(2*m), 2))

    def edge(u, v):
        return u//m == v//m or {u, v} == {0, m}

    full = np.zeros((len(pairs), len(pairs)))
    lift = np.zeros((len(pairs), len(states)))
    for r, (x, y) in enumerate(pairs):
        a, b = int(x == 0), int(m in (x, y))
        left = int(x < m) + int(y < m)
        lift[r, states.index((a, left-a, b, 2-left-b))] = 1
        full[r, r] = g * edge(x, y)
        for s, pair in enumerate(pairs):
            moved = {x, y}.symmetric_difference(pair)
            if len(moved) == 2 and edge(*moved):
                full[r, s] = 1
    lift /= np.linalg.norm(lift, axis=0)
    assert np.linalg.norm(full @ lift - lift @ h) < 1e-12
    assert np.allclose(lift @ initial, [int(x < m <= y)/m for x, y in pairs])


def double(m, g):
    states, h, initial = reduced(m, g)
    vals, vecs = np.linalg.eigh(h - 2*(m-1)*np.eye(len(h)))
    evolved = vecs @ (np.exp(1j * vals * m*pi/4) * (vecs.T @ initial))
    assert abs(np.linalg.norm(evolved) - 1) < 1e-12
    return sum(abs(v)**2 for v, (a, i, b, j) in zip(evolved, states) if a+i != 1)


if __name__ == "__main__":
    for g in (-1, 1, 2):
        compare_full(4, g)
    print("m     double occupancy at g = -1, +1, 2")
    for m in (16, 64, 256, 1024):
        row = [double(m, g) for g in (-1, 1, 2)]
        print(f"{m:4d}", *(f"{p:.6f}" for p in row))
    assert max(row[:2]) < 0.001 and row[2] > 0.999
    # A different, supplied return experiment. Evaluate its proposed limit only.
    s = 0.4
    p = [(1 + cos(s)**2 - 2*cos(s)*sin(g*s))/8 for g in (-1, 1)]
    mixer = np.array([[1, 1j], [1j, 1]]) / sqrt(2)
    for g, target in zip((-1, 1), p):
        amps = np.array([np.exp(1j*g*s), -cos(s)]) / 2
        assert abs(abs(amps[0])**2 - 0.25) < 1e-12
        assert abs(abs((mixer @ amps)[0])**2 - target) < 1e-12
    assert abs(p[0] - p[1] - sin(2*s)/4) < 1e-12
    print("Predicted return at g = -1, +1", *(f"{x:.6f}" for x in p))
