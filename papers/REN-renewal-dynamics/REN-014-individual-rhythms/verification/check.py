"""Run from any directory. Raise on failure even if Python disables assertions."""
import argparse
import csv
from collections import Counter
from itertools import product
from math import exp, fsum, gamma, isclose, pi, sqrt
from pathlib import Path
from statistics import fmean
from simulate import HERE, WINDOW, N, DEGREES, triples, hazard, cdf, summarize


def require(test, label):
    if not test:
        raise ValueError(label)


def close(a, b):
    require(isclose(a, b, rel_tol=1e-11, abs_tol=1e-12), f"{a} != {b}")


def examples():
    # At a typical focal event, each other stream has at most one point
    # in the two adjacent windows. Enumerate their three possible outcomes.
    for d in (2, 4, 8):
        for s, t in ((.25, .25), (.05, .2), (.4, .01)):
            prob = (1-(s+t)/d, s/d, t/d)
            joint = 0.
            for outcomes in product(range(3), repeat=d-1):
                if 1 in outcomes and 2 in outcomes:
                    mass = 1.
                    for x in outcomes:
                        mass *= prob[x]
                    joint += mass
            left, right = (1-s/d)**(d-1), (1-t/d)**(d-1)
            cov = (1-(s+t)/d)**(d-1)-left*right
            require(cov < 0, "adjacent short gaps")
            close(joint-(1-left)*(1-right), cov)
    # Equal-mean example. The second law is Weibull with shape 3.
    c = 3*(gamma(4/3)/sqrt(pi/2))**3
    close((3/c)**(1/3)*gamma(4/3), sqrt(pi/2))
    require(abs(exp(-c/3)-exp(-.5)) > .08, "survival separation")
    # Direct enumeration over marks, without using the covariance formula.
    eps, rho = .8, .75
    for u, v in [(.5, .5), (.1, .75), (.9, .3)]:
        for k in range(1, 9):
            joint = 0.
            for b in product((-1, 1), repeat=k+1):
                mass = .5
                for x, y in zip(b, b[1:]):
                    mass *= (1+rho*x*y)/2
                joint += mass*(u+b[0]*eps*u*(1-u))*(v+b[-1]*eps*v*(1-v))
            close(joint-u*v, rho**k*eps**2*u*(1-u)*v*(1-v))
    # Independent, bounded, two-point exposures test both tails of the bound.
    for h in (.001, .1, 1, 5, 100, 1000):
        for d in (1, 2, 4, 8):
            for p in (.25, .4, .5, .6, .75):
                m = 2*p*h
                var = 4*p*(1-p)*h*h/d
                survival = (1-p+p*exp(-2*h/d))**d
                upper = exp(-h/2)*abs(m-h) + (.5*exp(-h/4)+16/h**2)*var
                require(-1e-12 <= survival-exp(-m) <= var/2+1e-12, "Taylor")
                require(abs(survival-exp(-h)) <= upper+1e-12, "uniform bound")
    for x in (0., .001, .25, 1., 4., 10.):
        survival = (1+3*x+4.5*x*x)*exp(-3*x)
        close(1-cdf(x, True), survival)
        close(survival*hazard(x), 13.5*x*x*exp(-3*x))
        require(0 <= hazard(x) < 3, "thinning envelope")
    trial = summarize([[.1, .5, 2.]], 3, False)
    close(trial["early"], 1/3)
    close(trial["median_ks"], 2/3-cdf(.5, False))
    close(trial["lag_one"], 0.)


def read(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def validate(rows):
    index = {(int(r["degree"]), int(r["replicate"]), r["target"], r["rule"]): r
             for r in rows}
    require(len(index) == len(rows) == 48, "incomplete or repeated rows")
    for d, rep in product(DEGREES, range(3)):
        seed = 140000 + 100*d + rep
        edges = triples(d, seed)
        require(len(set(edges)) == len(edges) == N*d//3, "edge count")
        require(all(len(set(e)) == 3 for e in edges), "repeated node")
        require(Counter(v for e in edges for v in e) == {i: d for i in range(N)},
                "node degrees")
        for target, rule in product(("exp", "gamma"), ("additive", "product")):
            row = index[d, rep, target, rule]
            stream = 1 if target == "exp" else (2 if rule == "additive" else 3)
            require(int(row["graph_seed"]) == seed and
                    int(row["event_seed"]) == seed+10000*stream, "seed")
            count = int(row["events"])
            require(int(row["gaps"]) == 3*count-N, "completed gaps")
            close(float(row["rate"]), 3*count/(N*WINDOW))
            require(0 < float(row["early"]) < 1 and 0 < float(row["median_ks"]) < 1
                    and abs(float(row["lag_one"])) <= .25, "diagnostics")
        control = index[d, rep, "exp", "additive"].copy()
        control["rule"] = "product"
        require(control == index[d, rep, "exp", "product"], "control mismatch")


def series(rows, target, rule, key):
    return [[float(r[key]) for r in rows if r["target"] == target
             and r["rule"] == rule and int(r["degree"]) == d] for d in DEGREES]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", type=Path, help="CSV from a fresh simulation")
    args = parser.parse_args()
    examples()
    rows = read(HERE / "runs.csv")
    validate(rows)
    tex = (HERE.parent / "paper" / "main.tex").read_text(encoding="utf-8")
    table = tex.split(r"\label{tab:runs}", 1)[1].split(r"\bottomrule", 1)[0]
    printed = [line.replace(r"\phantom{-}", "").split("&")[1:]
               for line in table.splitlines() if line.count("&") == 5 and "Rule" not in line]
    expected = []
    for rule in ("additive", "product"):
        fields = [series(rows, "gamma", rule, key)
                  for key in ("rate", "median_ks", "early", "lag_one")]
        for d, rate, ks, early, lag in zip(DEGREES, *fields):
            expected.append([str(d), f"{fmean(rate):.4f}", f"{fmean(ks):.4f}",
                             f"{fmean(early):.4f}", f"{1000*fmean(lag):.3f}"])
    require([[v.strip(" $"+chr(92)) for v in row] for row in printed] == expected,
            "Table 1 differs from simulation records")
    if args.compare:
        replay = read(args.compare)
        validate(replay)
        for r, s in zip(rows, replay):
            for field, value in r.items():
                if field in ("rate", "median_ks", "early", "lag_one"):
                    close(float(value), float(s[field]))
                else:
                    require(value == s[field], field)
    print("Analytical and simulation checks passed.")
    print("Target P(T < 1/4):", cdf(.25, True))
    print("target rule degree     rate    median_ks     early     lag_one")
    for target, rule in (("gamma", "additive"), ("gamma", "product"), ("exp", "product")):
        values = [series(rows, target, rule, key)
                  for key in ("rate", "median_ks", "early", "lag_one")]
        for d, *groups in zip(DEGREES, *values):
            print(target, rule, d, *(f"{fmean(a):.6f}" for a in groups))


if __name__ == "__main__":
    main()
