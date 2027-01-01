"""GTT-REN-014. Continuous-time thinning on random regular triples (stdlib only)."""
import argparse
import csv
from math import exp, log1p
from pathlib import Path
from random import Random
from statistics import fmean, median

N, BURN, WINDOW = 384, 100, 1200
DEGREES = (4, 8, 16, 32)
HERE = Path(__file__).resolve().parent


def triples(d, seed):
    """Each layer partitions all nodes. Reject layers repeating any earlier triple."""
    rng = Random(seed)
    edges = []
    seen = set()
    nodes = list(range(N))
    while len(edges) < d * N // 3:
        rng.shuffle(nodes)
        layer = [tuple(sorted(nodes[k:k+3])) for k in range(0, N, 3)]
        if seen.isdisjoint(layer):
            edges.extend(layer)
            seen.update(layer)
    return edges


def hazard(age):
    x = 3 * age
    return 3 * x * x / (2 + x * (2 + x))


def cdf(t, gamma):
    x = 3 * t if gamma else t
    return 1 - exp(-x) * (1 + x + x*x/2 if gamma else 1)


def runs(edges, d, seed, gamma, product):
    """One homogeneous Poisson envelope. Always reset the three ages together."""
    draw = Random(seed).random
    limit = (27 if product else 3) if gamma else 1
    rate = len(edges) * limit / d
    last = [0.] * N
    gaps = [[] for _ in range(N)]
    t = 0.
    events = 0
    while True:
        t -= log1p(-draw()) / rate
        if t >= BURN + WINDOW:
            break
        i, j, k = edges[int(draw() * len(edges))]
        if gamma:
            a, b, c = hazard(t-last[i]), hazard(t-last[j]), hazard(t-last[k])
            value = a*b*c if product else (a+b+c)/3
            if draw() * limit >= value:
                continue
        if t >= BURN:
            events += 1
        for u in (i, j, k):
            if last[u] >= BURN:
                gaps[u].append(t-last[u])
            last[u] = t
    return gaps, events


def summarize(gaps, events, gamma):
    ks, early, memory = [], [], []
    for seq in gaps:
        n = len(seq)
        if n < 2:
            raise ValueError("insufficient completed gaps")
        # Include both sides of every jump in the empirical distribution.
        values = [cdf(t, gamma) for t in sorted(seq)]
        ks.append(max(max(p-j/n, (j+1)/n-p) for j, p in enumerate(values)))
        early.append(sum(t < .25 for t in seq)/n)
        z = [t <= 1 for t in seq]
        memory.append(fmean(a*b for a, b in zip(z, z[1:])) -
                      fmean(z[:-1]) * fmean(z[1:]))
    return dict(events=events, gaps=sum(map(len, gaps)), rate=3*events/(N*WINDOW),
                median_ks=median(ks), early=fmean(early), lag_one=fmean(memory))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "runs.csv")
    args = parser.parse_args()
    rows = []
    for d in DEGREES:
        for rep in range(3):
            seed = 140000 + 100*d + rep
            edges = triples(d, seed)
            for gamma in (False, True):
                for product in (False, True):
                    # Both kernels share the identical exponential control stream.
                    stream = seed + 10000 * (1 + int(gamma) + int(gamma and product))
                    gaps, count = runs(edges, d, stream, gamma, product)
                    stats = summarize(gaps, count, gamma)
                    rows.append(dict(degree=d, replicate=rep, graph_seed=seed,
                                     event_seed=stream, target="gamma" if gamma else "exp",
                                     rule="product" if product else "additive", **stats))
            print(f"degree {d}, replicate {rep} complete", flush=True)
    with args.output.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
