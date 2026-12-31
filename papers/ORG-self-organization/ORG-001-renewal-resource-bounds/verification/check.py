"""Entropy deficit per scheduled 144-dimensional readable output slot."""
from math import isclose, log2


def bound(rank, grant, error):
    q = rank / 144
    p = max(q, grant*(1-error))
    if p == 1:
        return -log2(q)
    return p*log2(p/q) + (1-p)*log2((1-p)/(1-q))


if __name__ == "__main__":
    print("grant  error  fixed sign  either sign  (bits per slot)")
    for grant, error in [(1, 0), (.5, .01), (.01, .01)]:
        a, b = [bound(r, grant, error) for r in (4, 8)]
        assert a >= b >= 0
        print(f"{grant:.2f}   {error:.2f}   {a:.6f}    {b:.6f}")
    assert isclose(bound(4, 1, 0), log2(36))
    assert bound(8, .01, .01) == bound(4, .01, .01) == 0
    for rank in (4, 8):
        # Compare binary divergence with a full state flat on each subspace.
        p = .495
        probs = [p/rank]*rank + [(1-p)/(144-rank)]*(144-rank)
        deficit = log2(144) + sum(x*log2(x) for x in probs)
        assert abs(deficit - bound(rank, .5, .01)) < 1e-12
