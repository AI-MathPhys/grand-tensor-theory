"""Small study of the REN-014 conditional survival functional.
Direct early stopping versus Poisson products on paths suppressing one node.
A fixed post-event preparation, complete triple pool, unit-mean target.
"""
import argparse
import csv
from bisect import bisect_right
from itertools import accumulate
from math import comb, factorial, log1p, sqrt
from pathlib import Path
from random import Random
from statistics import mean, variance
from time import perf_counter
from pilot import h, L, ages0

N,K,T = 24,3,1.
DEN = comb(N-1,K-1)
TRIALS = 4000
METHODS = ('direct','probe1','probe4','integrated4')


def estimate(ages,seed,mode):
    # Participants 0,1,2 have just met, other initial ages are fixed.
    direct = mode=='direct'
    draw = Random(seed).random
    probe = Random(seed+700000).random
    alpha = 1 if mode=='probe1' else 4
    offset = 0 if direct else 1
    last = [-a for a in ages[offset:]]
    t = 0.
    delta = 4/(L*K)
    weight = 1.
    nprobes = 0
    while t<T:
        end = min(t+delta,T)
        u = [h(end-x) for x in last]
        cdf = list(accumulate(u))
        w = cdf[-1]
        base = w**K/(factorial(K)*DEN)
        # The nonincident and probing Poisson processes are generated independently.
        # Merge their times. Probes never modify the environment or its schedule.
        if not direct:
            high = h(end)
            rate = alpha*high*w**(K-1)/(factorial(K-1)*DEN)
            p = t-log1p(-probe())/rate
        else:
            p = end
        while True:
            candidate = t-log1p(-draw())/base
            while p<min(candidate,end):
                nprobes += 1
                if mode=='integrated4':
                    # Average over all partner marks analytically, K=3.
                    v = [h(p-x) for x in last]
                    ratio = h(p)/high * (sum(v)**2-sum(x*x for x in v))/w**2
                else:
                    i = bisect_right(cdf,probe()*w)
                    j = bisect_right(cdf,probe()*w)
                    ratio = 0. if i==j else (h(p)/high)*(h(p-last[i])/u[i])*(h(p-last[j])/u[j])
                assert -1e-12<=ratio<=1+1e-12
                weight *= 1-ratio/alpha
                p -= log1p(-probe())/rate
            if candidate>=end:
                t = end
                break
            t = candidate
            ids = []
            for _ in range(K):
                i = bisect_right(cdf,draw()*w)
                if i in ids or draw()*u[i]>=h(t-last[i]): break
                ids.append(i)
            else:
                if direct and 0 in ids: return 0.,0
                for i in ids: last[i]=t
    return weight,nprobes


def experiment(out):
    rows = []
    ages = [0.]*K + ages0(N-K,9810)
    for r in range(TRIALS):
        jobs = list(METHODS)
        Random(360000+r).shuffle(jobs)
        for mode in jobs:
            # Independent baseline. The product estimates use the same environment.
            seed = 87530000+r+(250000 if mode=='direct' else 0)
            start = perf_counter()
            result,nprobes = estimate(ages,seed,mode)
            elapsed = perf_counter()-start
            rows.append(dict(rep=r,method=mode,seed=seed,estimate=result,probes=nprobes,seconds=elapsed))
    with Path(out).open('w',encoding='utf8',newline='') as f:
        w = csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return rows


def report(rows):
    print('method mean SE variance mean_probes mean_us relative_efficiency')
    for m in METHODS:
        r = [z for z in rows if z['method']==m]
        y = [float(z['estimate']) for z in r]
        v = variance(y)
        sec = mean(float(z['seconds']) for z in r)
        if m=='direct':
            baseline = v*sec
            ref = mean(y)
            refvar = v/len(y)
        print(m,round(mean(y),6),round(sqrt(v/len(y)),6),round(v,6),
              round(mean(int(z['probes']) for z in r),2),round(sec*1e6,2),round(baseline/(v*sec),3))
        assert abs(mean(y)-ref)<5*sqrt(refvar+v/len(y))


if __name__=='__main__':
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--run',type=Path)
    g.add_argument('--summary',type=Path)
    a = p.parse_args()
    if a.run: report(experiment(a.run))
    else:
        with a.summary.open(encoding='utf8') as f: report(list(csv.DictReader(f)))
