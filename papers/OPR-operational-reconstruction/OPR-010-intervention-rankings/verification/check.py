"""Policy rankings in matched temporal networks. Run with Python 3.10+.

All finite histories and Bellman recursions are checked with exact fractions.
The final continuous-time matrix calculation uses floating point and the
standard library only. Run with assertions enabled. No input data are needed.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, log, prod


def check_two_windows():
    """Index 0,1,2 denotes availability of X,Y,Z in each successive window."""
    worlds = []
    for sign in (1, -1):
        law = {}
        for z in product((0, 1), repeat=6):
            s = tuple(2*x-1 for x in z)
            interaction = s[0]*s[2]*s[3]*s[4]*s[5]
            law[z] = (1+F(1,25)*s[0]*s[2]+sign*F(4,5)*interaction)/64
        assert sum(law.values()) == 1 and min(law.values()) > 0
        worlds.append(law)

    def joint(law, cols):
        answer = defaultdict(F)
        for row, p in law.items():
            answer[tuple(row[i] for i in cols)] += p
        return answer

    for k in range(1, 5):
        for cols in combinations(range(6), k):
            assert joint(worlds[0], cols) == joint(worlds[1], cols)
    for pair in combinations((3, 4, 5), 2):
        cols = (0, 1, 2)+pair
        assert joint(worlds[0], cols) == joint(worlds[1], cols)
        first = joint(worlds[0], (0, 1, 2))
        for row, p in joint(worlds[0], cols).items():
            assert 4*p == first[row[:3]]

    def hit(z, t, h):
        i = 3*t
        return z[i+h]*max(z[i+1-h], z[i+2])

    for index, law in enumerate(worlds):
        def mean(g):
            return sum(p*g(z) for z, p in law.items())

        def lead(z):
            return hit(z, 0, 0)-hit(z, 0, 1)

        for prefix, mass in joint(law, (0, 1, 2)).items():
            w = (2*prefix[0]-1)*(2*prefix[2]-1)
            actual = law[prefix+(1, 1, 1)]/mass
            assert actual == F(1,8)+(1-2*index)*F(w,10)/(1+F(w,25))
        assert mean(lambda z: int(lead(z)!=0)) == F(1,4)
        initial = [mean(lambda z: hit(z, 0, h)) for h in (0, 1)]
        final = [mean(lambda z: max(hit(z, 0, h), hit(z, 1, h))) for h in (0, 1)]
        audit = mean(lambda z: lead(z)*prod(z[3:]))
        assert initial == [F(38,100), F(37,100)]
        assert final == [[F(5,8), F(19,32)], [F(3,5), F(99,160)]][index]
        assert final[0]-final[1] == mean(lead)/2+audit
        print(f"World {index+1}   first {float(initial[0]):.2%} vs {float(initial[1]):.2%}"
              f"   by second {float(final[0]):.3%} vs {float(final[1]):.3%}"
              f"   contrast {float(final[0]-final[1]):+.3%}")
    print("All marginals on up to four bits and all conditional pairs agree.")


def check_dynamic_bound():
    """General predictable triple probability between 0 and a per window."""
    checked = 0
    # State 0: neither route has succeeded. 1: X only. 2: Y only. 3: both.
    for a in (F(1,4), F(1,8), F(1,16), F(1,40)):
        laws = []
        for q in (F(0), a):
            weights = [1-3*a-q, q, a-q, q]
            law = {z: weights[sum(z)] for z in product((0, 1), repeat=3)}
            assert min(law.values()) >= 0 and sum(law.values()) == 1
            for i, j in combinations(range(3), 2):
                assert sum(p*z[i] for z, p in law.items()) == 2*a
                assert sum(p*z[i]*z[j] for z, p in law.items()) == a
            laws.append(law)
        values = [F(0), F(1), F(-1), F(0)]
        for n in range(1, 41):
            def continuation(state, law):
                result = F(0)
                for (x,y,z), p in law.items():
                    mask = x*max(y,z)+2*y*max(x,z)
                    result += p*values[state | mask]
                return result
            values = [max(continuation(i, law) for law in laws) for i in range(4)]
            expected = ((1-a)**n+(1-3*a)**n)/2-(1-2*a)**n
            assert values == [expected, (1-a)**n, -(1-2*a)**n, 0]
            checked += 1
    print(f"Exact dynamic optimization agrees at {checked} horizons and rates.")


def check_continuous_bound():
    """Uniformize the extremal jump chain at total rate 4, with a=1."""
    worst = 0.
    for t in (0.05, 0.4, 1., log(3), 2., 5.):
        weight = exp(-4*t)
        for sign in (1,-1):
            # Until a success, any one of three pairs can fire. Once X
            # alone leads, the positive extremizer slows Y. Reverse for Y.
            vector = [1., 0., 0., 0.]
            total = 0.
            poisson = weight
            for k in range(171):
                b, x, y, both = vector
                total += poisson*(x-y)
                sx, sy = (.75,.5) if sign == 1 else (.5,.75)
                vector = [b/4, b/4+sx*x, b/4+sy*y,
                          both+b/4+(1-sx)*x+(1-sy)*y]
                assert abs(sum(vector)-1) < 2e-14
                poisson *= 4*t/(k+1)
            predicted = sign*exp(-t)*(1-exp(-t))**2/2
            worst = max(worst, abs(total-predicted))
    assert worst < 1e-13
    print(f"Continuous-time uniformization maximum discrepancy {worst:.3g}")
    print(f"Peak advantage in either direction {2/27:.4%}")


def check_observation_design():
    """Minimize worst-case variance for two known strata and fixed costs."""
    # Under the conditional pair constraints, q in each stratum lies in
    # [0, 1/4]. Independent Bernoulli audits have maximum variance 3/16.
    def variance(positive, negative):
        return F(3, 16) * (F(13, 100)**2 / positive + F(12, 100)**2 / negative)

    for budget, cost, expected in [(25, 1, (13, 12)), (60, 4, (20, 10))]:
        # One positive audit costs 1, a negative audit costs "cost".
        plans = [(i, j) for i in range(1, budget + 1)
                 for j in range(1, budget + 1) if i + cost * j <= budget]
        best = min(variance(i, j) for i, j in plans)
        optimal = [(i, j) for i, j in plans if variance(i, j) == best]
        assert optimal == [expected]
        print(f"Budget {budget}, costs (1, {cost}): optimal (+, -) = {expected}, "
              f"worst variance = {float(best):.8f}")



if __name__ == "__main__":
    check_two_windows()
    check_observation_design()
    check_dynamic_bound()
    check_continuous_bound()
