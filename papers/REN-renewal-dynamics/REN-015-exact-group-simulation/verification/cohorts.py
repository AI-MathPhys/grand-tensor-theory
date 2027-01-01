"""Age cohorts, a refreshed elementary-symmetric-polynomial comparator and tests.
The pilot processes an all-to-all pool of k-participant meetings. Standard library.
"""
import argparse
import csv
from bisect import bisect_right
from itertools import combinations
from math import comb, expm1, fsum, log1p, prod, sqrt
from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter

from pilot import h, L, M, ages0, path, T


class Roster:
    """Insertion log in order of last reset. Buckets have random access.
    Deletion leaves a tombstone in the log. Compact every n appends.
    birth[b] remains an upper age certificate after any number of deletions.
    """
    def __init__(self,last,m):
        self.n, self.m = len(last), m
        self.idx = [0]*self.n
        self.offset = [0]*self.n
        self.rebuild(sorted(range(self.n),key=last.__getitem__),last)

    def rebuild(self,order,last):
        m = self.m
        self.log = order
        self.groups = [order[j:j+m] for j in range(0,self.n,m)]
        self.birth = [last[g[0]] for g in self.groups]
        for p,i in enumerate(order):
            self.idx[i] = p
            self.offset[i] = p%m

    def update(self,resets,last):
        # Resets are ordered by actual time. If an ID occurs twice, use only
        # its last occurrence to assign a birth timestamp to a new block.
        if len(resets)>1:
            resets = reversed(dict.fromkeys(reversed(resets)))
        for i in resets:
            g = self.groups[self.idx[i]//self.m]
            j = self.offset[i]
            g[j] = g[-1]
            self.offset[g[j]] = j
            g.pop()
            self.idx[i] = len(self.log)
            if len(self.log)%self.m == 0:
                self.groups.append([])
                self.birth.append(last[i])
            self.log.append(i)
            self.offset[i] = len(self.groups[-1])
            self.groups[-1].append(i)
        if len(self.log) >= 2*self.n:
            self.rebuild([i for p,i in enumerate(self.log) if self.idx[i]==p],last)

    def table(self,end):
        cdf = []
        rates = []
        total = 0.
        for g,born in zip(self.groups,self.birth):
            u = h(end-born)
            rates.append(u)
            total += u*len(g)
            cdf.append(total)
        return cdf,rates,total


def symmetric(u,k):
    # dp[j][i] = jth elementary symmetric polynomial of u[:i].
    dp = [[1.]*(len(u)+1)]
    for j in range(1,k+1):
        previous = dp[-1]
        row = [0.]*j
        total = 0.
        for i in range(j-1,len(u)):
            total += previous[i]*u[i]
            row.append(total)
        dp.append(row)
    return dp


def run(ages,k,horizon,seed,method,eps=4.,stop_first=False,check=False,trace=None):
    """cohort: fixed width eps/(L*k), width-independent block size n/(k*M).
    capped: three parts of a total error budget eps. dp: same windows
    as window_product, exactly sample the distinct envelope by dynamic programming.
    """
    if method == 'window_product':
        return path(ages,k,horizon,seed,method,stop_first,eps)
    n = len(ages)
    assert n>=k>=2 and eps>0 and method in ('cohort','capped','dp')
    dp = method=='dp'
    cap = method=='capped'
    m = max(1,int(n*(eps/3 if cap else 1)/(k*M)))
    dt = eps/((3 if cap else 1)*L*k)
    limit = n*eps/(3*k)
    draw = Random(seed).random
    last = [-a for a in ages]
    if not dp: bins = Roster(last,m)
    scale = (n/k)/prod(1-j/n for j in range(k))
    denom = comb(n-1,k-1)
    seen = [0]*n
    t = 0.
    events = proposals = blocks = reads = collisions = stops = 0
    while t<horizon:
        blocks += 1
        end = min(t+dt,horizon)
        resets = []
        spent = 0.
        if dp:
            u = [h(end-s) for s in last]
            poly = symmetric(u,k)
            bound = poly[k][n]/denom
        else:
            cdf,up,total = bins.table(end)
            bound = scale*(total/n)**k
            if check:
                assert sorted(i for g in bins.groups for i in g)==list(range(n))
                assert all(bins.birth[b] <= last[i] for b,g in enumerate(bins.groups) for i in g)
                assert all(bins.birth[b+1] >= last[i] for b,g in enumerate(bins.groups[:-1]) for i in g)
                assert total-sum(h(end-s) for s in last) <= m*M+1e-8
        while bound>0:
            t -= log1p(-draw())/bound
            if t>=end:
                t = end
                break
            proposals += 1
            if check and cap:
                assert 0 <= total/n-sum(h(t-s) for s in last)/n+1e-13 <= eps/k+1e-10
            chosen = []
            r = n
            for j in range(k,0,-1):
                if dp:
                    row = poly[j]
                    r = bisect_right(row,draw()*row[r],j,r+1)-1
                    i,upper = r,u[r]
                else:
                    x = draw()*total
                    b = bisect_right(cdf,x)
                    g = bins.groups[b]
                    upper = up[b]
                    ix = int((x-(cdf[b-1] if b else 0.))/upper)
                    i = g[min(ix,len(g)-1)]
                    if i in chosen:
                        collisions += 1
                        break
                reads += 1
                value = h(t-last[i])
                if value > upper+1e-13: raise ArithmeticError('invalid envelope')
                if draw()*upper>=value: break
                chosen.append(i)
            else:
                events += 1
                if stop_first: return (t,tuple(sorted(chosen)))
                if trace is not None: trace.append((t,tuple(sorted(chosen))))
                for i in chosen:
                    last[i] = t
                    if not dp and seen[i]!=blocks:
                        seen[i] = blocks
                        resets.append(i)
                        if cap: spent += up[bins.idx[i]//m]
                    elif not dp:
                        resets.append(i)
                if cap and spent >= limit:
                    stops += 1
                    break
        if not bound: t=end
        if not dp and resets: bins.update(resets,last)
    if stop_first: return None
    return dict(events=events,proposals=proposals,reads=reads,blocks=blocks,
                collisions_seen=collisions,budget_stops=stops)


def validate():
    # Force compactions, partial chunks, repeated IDs and early endings.
    for n in (11,43,128,512):
        for k in (2,5,8):
            for method in ('cohort','capped'):
                run(ages0(n,444+n),k,9.,44+n+k,method,3.,check=True)
    a = [.03,.16,.4,.7,1.1,2.4]
    horizon = .65
    edges = list(combinations(range(6),3))
    s,probs = 1.,[0.]*20
    for j in range(8192):
        q = [prod(h(a[i]+(j+.5)*horizon/8192) for i in e)/10 for e in edges]
        z = fsum(q)
        mass = -s*expm1(-z*horizon/8192)
        for i,v in enumerate(q): probs[i] += mass*v/z
        s -= mass
    probs = [s]+probs
    trials = 16000
    for b,method in enumerate(('cohort','capped','dp')):
        counts = [0]*21
        for r in range(trials):
            mark = run(a,3,horizon,53000000+100000*b+r,method,4.,True)
            counts[0 if mark is None else 1+edges.index(mark[1])] += 1
        peak = max(abs(c-trials*p)/sqrt(trials*p*(1-p)) for c,p in zip(counts,probs))
        tv = sum(abs(c/trials-p) for c,p in zip(counts,probs))/2
        print(method, 'no event',counts[0]/trials,'TV',round(tv,5),'max |z|',round(peak,3))
        assert peak < 5.
    print('Cohort roster, bound and first-event checks passed.')


def experiment(output):
    rows = []
    for n in (512,8192,65536):
        for k in ((2,4,8) if n==512 else (8,)):
            for r in range(5):
                init = 45000000+10*n+100*k+r
                a = ages0(n,init)
                methods = ['window_product','cohort','capped','dp']
                jobs = methods.copy() if n<65536 else methods[:3]
                Random(init+555).shuffle(jobs)
                for method in jobs:
                    seed = init+(1+methods.index(method))*1000000
                    start = perf_counter()
                    result = run(a,k,T,seed,method)
                    elapsed = perf_counter()-start
                    rows.append(dict(n=n,k=k,rep=r,method=method,epsilon=4.,initial_seed=init,
                                     path_seed=seed,**result,seconds=elapsed))
            print(n,k,'done',flush=True)
    with Path(output).open('w',encoding='utf8',newline='') as f:
        w = csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return rows


def report(rows):
    print('n k method  proposals per event  microseconds per event')
    for n,k in sorted({(int(z['n']),int(z['k'])) for z in rows}):
        for m in ('window_product','cohort','capped','dp'):
            sample = [z for z in rows if int(z['n'])==n and int(z['k'])==k and z['method']==m]
            if not sample:continue
            cost = [1e6*float(z['seconds'])/int(z['events']) for z in sample]
            ratio = sum(int(z['proposals']) for z in sample)/sum(int(z['events']) for z in sample)
            print(n,k,m,round(ratio,3),round(median(cost),2))


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--validate',action='store_true')
    p.add_argument('--run',type=Path)
    p.add_argument('--summary',type=Path)
    a = p.parse_args()
    if a.validate: validate()
    if a.run: report(experiment(a.run))
    if a.summary:
        with a.summary.open(encoding='utf8') as f: report(list(csv.DictReader(f)))
