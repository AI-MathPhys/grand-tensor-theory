"""Audit prefix costs and pair archived timing runs by their initial ages."""
import argparse
import csv
import math
from itertools import permutations, product
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
TABLE = ROOT.parent / 'paper' / 'paired-table.tex'


def prefix_check():
    """Enumerate all slot draws independently of the prefix formula."""
    u, v = (1., 0., 2., 3.), (0.2, 0., 1.6, 0.7)
    total = sum(u)
    labels = range(len(u))
    for k in (2, 3, 4):
        draws = reads = passed = 0.
        for seq in product(labels, repeat=k):
            mass = math.prod(u[i]/total for i in seq)
            if mass == 0:
                continue
            for j, i in enumerate(seq):
                draws += mass
                if i in seq[:j]:
                    break
                reads += mass
                mass *= v[i]/u[i]
            else:
                passed += mass
        expected_draws = expected_reads = 0.
        for j in range(k+1):
            survival = 0.
            for seq in permutations(labels, j):
                w = math.prod(v[i]/total for i in seq)
                survival += w
                if j < k:
                    expected_reads += w * sum(u[i] for i in labels if i not in seq)/total
            if j < k:
                expected_draws += survival
        for got, want in [(draws, expected_draws), (reads, expected_reads), (passed, survival)]:
            assert math.isclose(got, want, abs_tol=1e-12), (k, got, want)


def paired():
    samples = {}
    with (ROOT/'cohorts.csv').open(encoding='utf-8', newline='') as src:
        for row in csv.DictReader(src):
            name = row['method']
            if name not in ('window_product', 'capped'):
                continue
            key = int(row['n']), int(row['k'])
            pair = samples.setdefault(key, {}).setdefault(int(row['rep']), {})
            assert name not in pair and float(row['epsilon']) == 4.
            pair[name] = row
    assert set(samples) == {(512, 2), (512, 4), (512, 8), (8192, 8), (65536, 8)}
    for (n, k), starts in sorted(samples.items()):
        assert set(starts) == set(range(5))
        ratios = []
        for pair in starts.values():
            full, cap = pair['window_product'], pair['capped']
            assert full['initial_seed'] == cap['initial_seed']
            assert full['path_seed'] != cap['path_seed']
            ratios.append((float(full['seconds']) / int(full['events'])) /
                          (float(cap['seconds']) / int(cap['events'])))
        fields = [str(n), str(k)] + [f'{f(ratios):.2f}' for f in (min, median, max)]
        for method in ('window_product', 'capped'):
            rows = [pair[method] for pair in starts.values()]
            ne = sum(int(r['events']) for r in rows)
            fields.extend(f"{sum(int(r[field]) for r in rows)/ne:.3f}"
                          for field in ('reads', 'blocks'))
        yield ' & '.join(fields) + r' \\'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    prefix_check()
    rows = '\n'.join(paired()) + '\n'
    if args.write:
        TABLE.write_text(rows, encoding='ascii', newline='\n')
    assert TABLE.read_text(encoding='ascii') == rows
    print(rows, end='')
