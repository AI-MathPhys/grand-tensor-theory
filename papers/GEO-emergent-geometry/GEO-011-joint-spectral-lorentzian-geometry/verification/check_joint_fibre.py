"""Check the finite current constraints of GTT-GEO-011 in edge coordinates.

Use one unknown per undirected link with the orientation chosen below.
In a row at x, the outgoing and incoming edge currents contribute with
opposite signs to the rate sum and equal signs to the rate difference.
Positive mass and mesh factors merely rescale each row.
"""
from fractions import Fraction
from itertools import product

roots = ((1,0,0), (0,1,0), (0,0,1), (-1,1,0), (-1,0,1), (0,-1,1))

def nullities(L):
    """Return dimensions after stationarity and after both moment tests."""
    if L < 3:
        raise ValueError("Distinct oriented neighbors require L >= 3")
    sites = list(product(range(L), repeat=3))
    edge = {(x,a): i for i,(x,a) in enumerate(product(sites,range(6)))}
    pivots = {}

    def add(row):
        # Reduce this sparse row against a basis with unit leading entries.
        v = {i: Fraction(x) for i,x in row.items() if x}
        while v:
            p = min(v)
            if p not in pivots:
                pivots[p] = {i: z/v[p] for i,z in v.items()}
                break
            scale = v[p]
            for i,z in pivots[p].items():
                t = v.get(i,0) - scale*z
                if t:
                    v[i] = t
                else:
                    v.pop(i,None)

    def impose(weights, sign):
        for x in sites:
            row = {}
            for a,r in enumerate(roots):
                y = tuple((u-v)%L for u,v in zip(x,r))
                row[edge[x,a]] = weights[a]
                row[edge[y,a]] = sign*weights[a]
            add(row)

    impose([1]*6,-1)
    spectral = len(edge)-len(pivots)
    for i in range(3):
        for j in range(i,3):
            impose([r[i]*r[j] for r in roots],-1)
    for i in range(3):
        impose([r[i] for r in roots],1)
    return spectral, len(edge)-len(pivots)

if __name__ == "__main__":
    print("L  edges  spectral  joint")
    for L in (3, 4, 5):
        spectral, joint = nullities(L)
        print(L, 6 * L**3, spectral, joint)
        if (spectral, joint) != (5 * L**3 + 1, 4 * L - 1):
            raise AssertionError(f"Dimension conjecture failed at L={L}")
