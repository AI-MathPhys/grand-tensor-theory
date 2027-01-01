"""Enumerate coupled accept/reject laws. All probabilities use rational arithmetic."""
from fractions import Fraction as Q
from math import log2, sqrt, isclose
import csv
import sys

HALF = Q(1, 2)
PRIOR = (Q(1, 2), Q(3, 4))
CHEAP = Q(1, 20)
EXTRA = Q(1)


def law(p, shared):
    # joint probabilities of (high, low) given the early signal
    both = min(p, HALF) if shared else p * HALF
    pmf = {(1, 1): both, (1, 0): p - both, (0, 1): HALF - both,
           (0, 0): 1 - p - HALF + both}
    assert sum(pmf.values()) == 1 and min(pmf.values()) >= 0
    assert sum(a * w for (a, _), w in pmf.items()) == p
    assert sum(b * w for (_, b), w in pmf.items()) == HALF
    return pmf


def check(m, shared):
    d = v = z = numerator = info = Q()
    for theta in PRIOR:
        delta = theta ** m / 2
        p = HALF + delta
        info += (1 + float(p) * log2(float(p)) + float(1-p) * log2(float(1-p))) / 2
        # Balanced early sign for the information and unconditional variance check.
        raw = [((a-b), w/2) for sign in (-1, 1)
               for (a, b), w in law(HALF + sign*delta, shared).items()]
        assert sum(x*w for x, w in raw) == 0
        assert sum(x*x*w for x, w in raw) == (delta if shared else HALF)
        # Positive observed sign for Bayesian inference. Use a uniform prior.
        z += p / 2
        numerator += theta*p / 2
        d += (delta if shared else HALF) / 2
        for r in (Q(1, 8), HALF, Q(1)):
            joint = [(b + j*(a-b)/r, w*prob) for (a, b), w in law(p, shared).items()
                     for j, prob in [(0, 1-r), (1, r)]]
            assert sum(x*w for x, w in joint) == p
            second = sum(x*x*w for x, w in joint)
            assert second == p + (1/r-1)*(delta if shared else HALF)
    v = z*(1-z)
    assert HALF < numerator/z < PRIOR[1]
    rstar = min(1., sqrt(float(CHEAP*d/(EXTRA*(v-d))))) if v > d else 1.
    def loss(r):
        return (float(v) + (1/r-1)*float(d)) * (float(CHEAP) + r*float(EXTRA))
    assert all(loss(rstar) <= loss(j/1000)+1e-12 for j in range(1, 1001))
    assert isclose(loss(1.), float(v*(CHEAP+EXTRA)))
    return [m, "shared" if shared else "independent",
            *[f"{float(a):.9f}" for a in
              [info, d, z, numerator/z, rstar, loss(rstar), v*EXTRA/loss(rstar)]]]


if __name__ == "__main__":
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["steps", "coupling", "mean_bits", "disagreement", "evidence",
                  "posterior_mean", "continuation", "variance_cost", "relative_efficiency"])
    for m in (1, 2, 4, 8, 16):
        for shared in (True, False):
            out.writerow(check(m, shared))
