"""Exploratory window-width sensitivity study. Run from this directory."""
from pilot import path, ages0, T
from random import Random
from time import perf_counter
from pathlib import Path
from statistics import median
import argparse
import csv

METHODS = ('window_max', 'window_product')
WIDTHS = (.5, 1., 2., 4., 8., 16.)
N = 512


def sweep(output, reps=5):
    rows = []
    for k in (2,4,6,8):
        for r in range(reps):
            init = 28500000+100*k+r
            a = ages0(N,init)
            jobs = [(m,e) for m in METHODS for e in WIDTHS]
            Random(init+99).shuffle(jobs)
            for method,eps in jobs:
                seed = init+10000*WIDTHS.index(eps)+100000*METHODS.index(method)
                seed += 1000000
                start = perf_counter()
                stats = path(a,k,T,seed,method,epsilon=eps)
                elapsed = perf_counter()-start
                rows.append(dict(n=N,k=k,rep=r,method=method,epsilon=eps,initial_seed=init,
                                 path_seed=seed,**stats,seconds=elapsed))
        print('Finished',k,flush=True)
    with Path(output).open('w',encoding='utf8',newline='') as f:
        w = csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return rows


def report(rows):
    print('Median us/event for width multipliers', WIDTHS)
    for k in (2,4,6,8):
        for m in METHODS:
            v = []
            for e in WIDTHS:
                sample = [1e6*float(z['seconds'])/int(z['events']) for z in rows
                          if z['method']==m and int(z['k'])==k and float(z['epsilon'])==e]
                v.append(round(median(sample),2))
            print(k,m,*v)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument('--run',type=Path)
    g.add_argument('--summary',type=Path)
    a = p.parse_args()
    if a.run: report(sweep(a.run))
    else:
        with a.summary.open(encoding='utf8') as f: report(list(csv.DictReader(f)))
