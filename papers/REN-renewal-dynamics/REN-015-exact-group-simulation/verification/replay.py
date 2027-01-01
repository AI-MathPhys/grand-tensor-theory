"""Regenerate all four experiments in scratch space and compare non-timing fields."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
RUNS = (('pilot', 'results', 192), ('sensitivity', 'sensitivity', 240),
        ('cohorts', 'cohorts', 95), ('cavity', 'cavity', 16000))


def read(path):
    with path.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        if float(row.pop('seconds')) <= 0:
            raise ValueError(f'Nonpositive elapsed time in {path.name}')
    return rows


def compare():
    with TemporaryDirectory() as scratch:
        for program, name, n in RUNS:
            recorded = ROOT / (name + '.csv')
            output = Path(scratch) / recorded.name
            subprocess.run([sys.executable, '-B', str(ROOT / (program + '.py')), '--run', str(output)],
                           cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
            actual, expected = read(output), read(recorded)
            if len(expected) != n or len(actual) != n:
                raise ValueError(f'{name} expected {n} rows, got {len(expected)}, {len(actual)}')
            for line, (x, y) in enumerate(zip(actual, expected), start=2):
                if x != y:
                    raise ValueError(f'{name}, line {line} differs: {x} vs {y}')
            print(f'{name} matched all non-timing fields in {n} rows.', flush=True)


if __name__ == '__main__':
    compare()
