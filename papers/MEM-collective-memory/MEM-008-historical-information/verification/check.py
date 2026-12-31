"""Label-sensitive memory under two port permutations. No random sampling."""
from collections import Counter
from itertools import product
from math import comb, log, log2, prod


def exact_window(reverse):
    # Four observations of three channels contain two complete source rows.
    ports = range(2, -1, -1) if reverse else range(3)
    law, paired = Counter(), [Counter() for _ in ports]
    for x in product((-1, 1), repeat=12):
        def readings(order):
            return tuple(prod(x[3*(t+j)+k] for j, k in enumerate(order))
                         for t in range(2))

        # Row density relative to fair bits is 1 + (3/5) * parity.
        weight = prod(5 + 3*w for w in readings(ports))
        law[readings(range(3))] += weight
        for skip in range(3):
            paired[skip][tuple(v for i, v in enumerate(x) if i % 3 != skip)] += weight
    total = 25 * 2**12
    assert sum(law.values()) == total
    for pair in paired:
        assert len(pair) == 256 and set(pair.values()) == {total // 256}
    for i, j in product((-1, 1), repeat=2):
        a = 0 if reverse else 3
        assert 100 * law[i, j] == total * (5 + a*i) * (5 + a*j)
    return sum(i*p for (i, j), p in law.items()) / total


def mean_time(b):
    n, p = 41, 0.2
    q = sum(comb(n, j) * p**j * (1-p)**(n-j) for j in range(n//2+1, n+1))
    return 2 / (1 - b * (1 - 2*q))


if __name__ == "__main__":
    aligned, reversed_ports = map(exact_window, (False, True))
    print(f"Reader means  {aligned:.2f}  {reversed_ports:.2f}")
    print(f"Information per complete row  {1+.8*log2(.8)+.2*log2(.2):.6f} bits")
    for c in (1.0, 0.99):
        print(f"c={c:.2f}  mean times  {mean_time(c):.2f}  {mean_time(0):.2f}")
    print(f"c=1  log growth  {log(1.2):.6f}  {(log(1.2)+log(.6))/2:.6f}")
