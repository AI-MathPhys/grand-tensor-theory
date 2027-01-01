"""Joint waiting-time and mark diagnostic on multi-event histories.
Only Python standard library. Run python -B path_checks.py from this directory.
"""
from itertools import combinations
from math import comb, expm1, fsum, prod, sqrt
from random import Random
from statistics import correlation
from cohorts import run
from pilot import h, ages0


def integrated(last,l,r,pieces):
    # At k=3 use Newton's identity (independent of simulation tables).
    denom = 6*comb(len(last)-1,2)
    def value(t):
        a = b = c = 0.
        for s in last:
            v = h(t-s)
            a += v
            b += v*v
            c += v*v*v
        return (a**3-3*a*b+2*c)/denom
    step = (r-l)/pieces
    v = fsum((4 if j%2 else 2)*value(l+j*step) for j in range(1,pieces))
    return (value(l)+value(r)+v)*step/3


def distance(u):
    x = sorted(u)
    n = len(x)
    return max(max((i+1)/n-v,v-i/n) for i,v in enumerate(x))


def diagnostic(method,j):
    n,k,count = 24,3,2000
    seed = 875773+j*10000
    ages = ages0(n,seed)
    trace = []
    run(ages,k,350.,seed+1,method,4.,check=True,trace=trace)
    assert len(trace) >= count
    rng = Random(seed+2)
    edges = list(combinations(range(n),k))
    index = {e:i for i,e in enumerate(edges)}
    last,t = [-x for x in ages],0.
    times,marks = [],[]
    drift = 0.
    for end,edge in trace[:count]:
        i1,i2 = (integrated(last,t,end,b) for b in (24,48))
        drift = max(drift,abs(i1-i2))
        times.append(-expm1(-i2))
        values = [h(end-s) for s in last]
        probs = [values[a]*values[b]*values[c] for a,b,c in edges]
        i = index[edge]
        marks.append((fsum(probs[:i])+rng.random()*probs[i])/fsum(probs))
        for a in edge: last[a]=end
        t = end
    d1,d2 = distance(times),distance(marks)
    r1,r2 = (correlation(u[1:],u[:-1]) for u in (times,marks))
    r3 = correlation(times,marks)
    print(method,'KS time/mark',round(d1,5),round(d2,5),'corr time lag1/mark lag1/same step',
          round(r1,5),round(r2,5),round(r3,5),'quadrature drift',format(drift,'.3g'))
    assert max(d1,d2)<.06 and max(abs(r) for r in (r1,r2,r3))<.12 and drift<.0001


if __name__=='__main__':
    for j,m in enumerate(('cohort','capped','dp')):
        diagnostic(m,j)
    print('Collision-only overhead with equal weights on s active agents for k=8')
    for s in (512,128,64,32,16,8):
        print(s,round(1/prod(1-i/s for i in range(8)),3))
