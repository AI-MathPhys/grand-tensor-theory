"""Untimed implementation of the budgeted cohort scheme with alias draws."""
from collections import OrderedDict
from math import fsum, prod, log1p
from random import Random

from cohorts import Roster
from pilot import L, M, ages0, h


class Alias:
    """Two-outcome columns of equal mass. Zero-weight blocks remain unsampled."""
    def __init__(self, weights):
        total, n = fsum(weights), len(weights)
        if total <= 0 or min(weights) < 0:
            raise ValueError("need nonnegative weights of positive sum")
        q = [n * x / total for x in weights]
        small = [j for j in range(n) if q[j] < 1]
        large = [j for j in range(n) if q[j] >= 1]
        self.keep, self.other = [1.] * n, list(range(n))
        while small and large:
            i, j = small.pop(), large.pop()
            self.keep[i], self.other[i] = q[i], j
            q[j] -= 1 - q[i]
            (small if q[j] < 1 else large).append(j)

    def draw(self, rng):
        i = rng.randrange(len(self.keep))
        return i if rng.random() < self.keep[i] else self.other[i]

    def check(self, weights):
        n, total = len(weights), fsum(weights)
        mass = [0.] * n
        for i, (a, j) in enumerate(zip(self.keep, self.other)):
            assert 0 <= a <= 1
            mass[i] += a/n
            mass[j] += (1-a)/n
        assert max(abs(x/total-y) for x, y in zip(weights, mass)) < 1e-12


def simulate(ages, k, horizon, seed, eps=4., check=False, emit=None):
    """emit(time, ids) receives each accepted group in draw order, if requested."""
    n, rng = len(ages), Random(seed)
    if not (2 <= k <= n and eps > 0 and horizon >= 0 and min(ages) >= 0):
        raise ValueError("invalid pool, tolerance or horizon")
    last, marked = [-a for a in ages], [0]*n
    m = max(1, int(n*eps/(3*M*k)))
    bins = Roster(last, m)
    scale = (n/k)/prod(1-j/n for j in range(k))
    t, accepted, proposed, tables, stops = 0., 0, 0, 0, 0
    while t < horizon:
        end = min(horizon, t+eps/(3*L*k))
        tables += 1
        upper = [h(end-b) for b in bins.birth]
        weights = [u*len(g) for u, g in zip(upper, bins.groups)]
        total = fsum(weights)
        rate = scale*(total/n)**k
        if not rate:
            t = end
            continue
        alias = Alias(weights)
        if check:
            alias.check(weights)
        pending, spent = OrderedDict(), 0.
        while True:
            t -= log1p(-rng.random())/rate
            if t >= end:
                t = end
                break
            proposed += 1
            if check:
                assert all(h(t-last[i]) <= upper[bins.idx[i]//m]+1e-12 for i in range(n))
                assert (total-fsum(h(t-s) for s in last))/n <= eps/k+1e-12
            group = []
            for _ in range(k):
                b = alias.draw(rng)
                i = rng.choice(bins.groups[b])
                if marked[i] == proposed or rng.random()*upper[b] >= h(t-last[i]):
                    break
                marked[i] = proposed
                group.append(i)
            else:
                accepted += 1
                for i in group:
                    last[i] = t
                    if i in pending:
                        pending.move_to_end(i)
                    else:
                        pending[i] = None
                        spent += upper[bins.idx[i]//m]
                if emit is not None:
                    emit(t, tuple(group))
                if spent >= n*eps/(3*k):
                    stops += 1
                    break
        bins.update(list(pending), last)
        if check:
            assert len(bins.log) < 2*n and len(pending) <= n
            order = [i for j, i in enumerate(bins.log) if bins.idx[i] == j]
            assert sorted(order) == list(range(n))
            assert [last[i] for i in order] == sorted(last)
    return accepted, proposed, tables, stops


if __name__ == "__main__":
    for w in ([0., 0., 1., 0.], [1.], [1., 1., 1.], [1., 12., .001, 0., 32.]):
        Alias(w).check(w)
    print("n k accepted candidates tables early_stops")
    for size in (11, 43, 128, 512):
        for arity in (2, 5, 8):
            stats = simulate(ages0(size, 444+size), arity, 9., 44+size+arity, 3., check=True)
            print(size, arity, *stats)
