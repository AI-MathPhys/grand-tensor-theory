"""Pilot for complete pools with product hazards. Python 3.13, standard library.
This script implements our own comparators, not published package benchmarks.
"""
from bisect import bisect_right
from itertools import accumulate, combinations
from math import comb, exp, expm1, fsum, log1p, prod, sqrt
from random import Random
from statistics import median
from time import perf_counter
from pathlib import Path
import csv
import argparse

HERE = Path(__file__).resolve().parent
M, L = 3., 4.5
EPS = 1.0
METHODS = ('global', 'window_max', 'window_product', 'budget_product')
T = 4.


def h(a):
    x = 3*a
    return 3*x*x/(2+x*(2+x))


def ages0(n, seed):
    # Equilibrium ages of independent unit-mean Erlang(3,3) clocks.
    # These are merely initial ages of the interacting process.
    r = Random(seed)
    return [r.gammavariate(r.randint(1, 3), 1/3) for _ in range(n)]


def path(ages, k, horizon, seed, method, stop_first=False, epsilon=EPS):
    """All k-subsets have rate prod(h_i)/binom(n-1,k-1).
    Scalar proposals draw a uniform ordered tuple without replacement, lazily.
    Product proposals sample with replacement and reject repeated vertices.
    The true hazard is tested in each lane, short-circuiting on failure.
    """
    n = len(ages)
    assert n >= k >= 2 and method in METHODS and epsilon > 0
    draw = Random(seed).random
    last = [-a for a in ages]
    t = 0.
    Q = n/k
    distinct = prod(1-i/n for i in range(k))
    scalar = method in ('global', 'window_max')
    capped = method == 'budget_product'
    dt = epsilon/(2*L*k) if capped else epsilon/(L*k)
    budget = n*epsilon/(2*k)
    seen_at = [0]*n
    real = candidates = reads = blocks = collisions = budget_stops = 0
    first = None
    while t < horizon:
        blocks += 1
        end = horizon if method == 'global' else min(horizon, t+dt)
        if scalar:
            cap = M if method == 'global' else h(end-min(last))
            bound = Q * cap**k
        else:
            u = [h(end-x) for x in last]
            cdf = list(accumulate(u))
            w = cdf[-1]
            bound = Q*(w/n)**k/distinct
        spent = 0.
        while True:
            if not bound:
                t = end
                break
            t -= log1p(-draw())/bound
            if t >= end:
                t = end
                break
            candidates += 1
            ids = []
            for _ in range(k):
                if scalar:
                    i = int(draw()*n)
                    while i in ids:
                        i = int(draw()*n)
                    upper = cap
                else:
                    i = min(n-1, bisect_right(cdf, draw()*w))
                    if i in ids:
                        collisions += 1
                        break
                    upper = u[i]
                reads += 1
                actual = h(t-last[i])
                if actual > upper+1e-13:
                    raise ArithmeticError('invalid bound')
                if draw()*upper >= actual:
                    break
                ids.append(i)
            else:
                real += 1
                if first is None:
                    first = (t, tuple(sorted(ids)))
                    if stop_first:
                        return first
                for i in ids:
                    last[i] = t
                    if capped and seen_at[i] != blocks:
                        spent += u[i]
                        seen_at[i] = blocks
                if capped and spent >= budget:
                    budget_stops += 1
                    break
    if stop_first:
        return None
    return dict(events=real, proposals=candidates, reads=reads, blocks=blocks,
                collisions_seen=collisions, budget_stops=budget_stops)


def validate():
    # Small-pool oracle. Numerical integration of total rate along a no-event
    # trajectory and cause-specific probabilities on each grid interval.
    ages, k, horizon = [.03, .16, .4, .7, 1.1, 2.4], 3, .65
    edges = list(combinations(range(len(ages)), k))
    def rates(t):
        return [prod(h(ages[i]+t) for i in edge)/10 for edge in edges]
    def oracle(m):
        # Midpoint-constant hazard in each tiny bin. Repeat at double resolution.
        s = 1.
        mark = [0.] * len(edges)
        for j in range(m):
            rates_j = rates((j+.5)*horizon/m)
            total = fsum(rates_j)
            mass = -s*expm1(-total*horizon/m)
            for b, x in enumerate(rates_j):
                mark[b] += mass*x/total
            s -= mass
        return [s, *mark]
    p, p2 = oracle(4096), oracle(8192)
    assert max(abs(x-y) for x,y in zip(p,p2)) < 1e-7
    repetitions = 16000
    print('Oracle no-event probability', round(p2[0], 8), 'first-mark replications', repetitions)
    for j, method in enumerate(METHODS):
        counts = [0]*len(p)
        for r in range(repetitions):
            z = path(ages, k, horizon, 8110000+100000*j+r, method, True)
            counts[0 if z is None else 1+edges.index(z[1])] += 1
        zmax = max(abs(c-repetitions*x)/sqrt(repetitions*x*(1-x)) for c,x in zip(counts,p2))
        tv = sum(abs(c/repetitions-x) for c,x in zip(counts,p2))/2
        print(method, 'no event', counts[0]/repetitions, 'TV', round(tv,5), 'max |z|', round(zmax,3))
        assert zmax < 5
    # Direct comparison to the certificate for random boxes, including zero ages.
    rng = Random(39850)
    for k in range(2,6):
        for n in (k+1, 13, 40):
            if k == 5 and n == 40:
                continue
            for rep in range(8):
                a = [0 if rep == 0 else rng.random()*2 for i in range(n)]
                u = [h(x+EPS/(2*L*k)) for x in a]
                v = [h(x+rng.random()*EPS/(2*L*k)) for x in a]
                spent = 0
                for i in range(n):
                    if spent+u[i] < n*EPS/(2*k):
                        v[i] = 0.
                        spent += u[i]
                x, y = sum(v)/n, sum(u)/n
                assert y-x <= EPS/k+1e-12
                c = prod(1-i/n for i in range(k))
                r = fsum(prod(e) for e in combinations(v, k))/comb(n, k)
                b = y**k/c
                beta = comb(k,2)*M/n
                assert b+1e-12 >= r
                if beta < 1:
                    assert b-r <= (exp(EPS)-1+beta)/(1-beta)*max(1,r)+1e-10
    print('Finite examples of the bound passed.')


def summarize(rows):
    print('n k method   real   proposals/event   microseconds/event   rate/node')
    for n in sorted(set(int(x['n']) for x in rows)):
        for k in sorted(set(int(x['k']) for x in rows)):
            for method in METHODS:
                rr = [r for r in rows if int(r['n'])==n and int(r['k'])==k and r['method']==method]
                events = sum(int(r['events']) for r in rr)
                overhead = sum(int(r['proposals']) for r in rr)/events
                micros = 1e6*median(float(r['seconds'])/int(r['events']) for r in rr)
                print(n,k,method,events,round(overhead,3),round(micros,2),round(events*k/(n*T*len(rr)),4))


def experiment(out, reps):
    rows = []
    for n in (128,512):
        for k in (2,4,6,8):
            for r in range(reps):
                init = 900000+1000*n+100*k+r
                ages = ages0(n,init)
                methods = list(METHODS)
                Random(init+99).shuffle(methods)
                for method in methods:
                    seed = init+1000000*(1+METHODS.index(method))
                    start = perf_counter()
                    stats = path(ages,k,T,seed,method)
                    seconds = perf_counter()-start
                    rows.append(dict(n=n,k=k,rep=r,method=method,initial_seed=init,
                                     path_seed=seed,**stats,seconds=seconds))
            print(n,k,'done',flush=True)
    with Path(out).open('w',encoding='utf8',newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    summarize(rows)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--run',type=Path)
    p.add_argument('--reps',type=int,default=6)
    p.add_argument('--validate',action='store_true')
    p.add_argument('--summary',type=Path)
    a = p.parse_args()
    if a.run: experiment(a.run,a.reps)
    if a.validate: validate()
    if a.summary:
        with a.summary.open(encoding='utf8') as f:
            summarize(list(csv.DictReader(f)))
