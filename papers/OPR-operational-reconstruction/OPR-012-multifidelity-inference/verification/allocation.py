"""Exact finite strata for the fixed-positive-source evidence example."""
from argparse import ArgumentParser
from fractions import Fraction as F
from itertools import product
from pathlib import Path

TABLE = Path(__file__).with_name("allocation.csv")
BUDGET = F(2, 25)
COST = F(1, 20)


def moments(depth, rule):
    """Integrate over the prior, B, and both conditional continuations."""
    first = second = exact = spent = 0
    for theta, b in product([F(1, 2), F(3, 4)], [0, 1]):
        error = (1-b)*theta**depth
        r = rule(theta, b)
        assert 0 <= r <= 1 and (r or not error)
        spent += r/4
        exact += (b+error)/4
        # A=1 whenever B=1. Given B=0 the correction is Bernoulli.
        for delta, prob in [(1, error), (0, 1-error)]:
            for cont, weight in [(1, r), (0, 1-r)]:
                if prob*weight == 0:
                    continue
                w = b + (delta/r if cont else 0)
                first += prob*weight*w/4
                second += prob*weight*w*w/4
    assert spent == BUDGET and first == exact
    return first, second-first**2


def generate():
    yield "depth,evidence,constant_variance,B_variance,B_theta_variance,exact_relative_efficiency"
    for depth in (2, 4, 8, 16):
        roots = [t**(depth//2) for t in (F(1, 2), F(3, 4))]
        z, flat = moments(depth, lambda t, b: BUDGET)
        _, cheap = moments(depth, lambda t, b: (1-b)*2*BUDGET)
        _, both = moments(depth, lambda t, b: (1-b)*4*BUDGET*t**(depth//2)/sum(roots))
        v = z*(1-z)
        d = sum(x*x for x in roots)/4
        assert flat == v-d+d/BUDGET
        assert cheap == v-d+d/(2*BUDGET)
        assert both == v-d+(sum(roots)/4)**2/BUDGET
        assert v < both < cheap < flat
        values = [z, flat, cheap, both, v/((COST+BUDGET)*both)]
        yield str(depth)+','+','.join(f'{float(x):.7f}' for x in values)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    text = '\n'.join(generate())+'\n'
    if args.write:
        TABLE.write_text(text, encoding='ascii', newline='\n')
    assert TABLE.read_text(encoding='ascii') == text
    print(text, end='')
