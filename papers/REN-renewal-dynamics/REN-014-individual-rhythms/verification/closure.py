"""Independent quadrature for the Gamma(3, rate 3) additive closure.

Run with --write to regenerate paper/closure-table.tex. Default checks it.
"""
import argparse
from math import exp, inf, log1p, sqrt, tanh, cosh
from pathlib import Path

from scipy.integrate import quad
from scipy.optimize import brentq


def H(t):
    x = 3 * t
    return x - log1p(x * (1 + x / 2))


def integral(f):
    value, error = quad(f, 0, inf, epsabs=2e-12, epsrel=2e-12)
    assert error < 1e-10
    return value


def solve(m):
    def residual(r):
        if m == inf:
            return integral(lambda u: exp(-u) * (u - H(u / r)))
        return m * (integral(lambda u: exp(-u + (u - H(u / r)) / m)) - 1)

    r = brentq(residual, 0.1, 3, xtol=1e-13)
    assert abs(residual(r)) < 5e-12

    def survival(t):
        return exp(-r * t + (r * t - H(t)) / m)

    if m < inf:
        assert abs(r * integral(survival) - 1) < 2e-11
        # Independent check via stationary mean bare intensity.
        assert abs(integral(lambda t: 3 * (3*t)**2 / (2+6*t+(3*t)**2)
                            * survival(t)) - 1) < 2e-11
    return r, 1 - survival(0.25)


def check_constants():
    x = brentq(lambda z: z * tanh(z/2) - 1, 1, 2)
    theta = x / (4 * cosh(x/2)**2)
    assert round(theta, 6) == 0.223872
    rho = 1 / (0.5 + 0.5 / 1.1)
    assert (1 - theta * 0.1 - 2 * 1.05**2 * 0.05) / rho**2 > 0.790
    assert (1 - 0.1/(3*sqrt(3))) / 1.1**2 - 0.2*1.1**2 > 0.568
    assert abs(integral(lambda t: exp(-H(t))) - 1) < 1e-11
    assert (0.96/1.04)**3 > 2/3


def table():
    rows = []
    for m in (2, 3, 4, 8, inf):
        r, short = solve(m)
        label = str(m) if m < inf else r"$\infty$"
        rows.append(f"{label} & {r:.6f} & {short:.6f}" + r"\\")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    check_constants()
    path = Path(__file__).resolve().parents[1] / "paper" / "closure-table.tex"
    rows = table()
    if args.write:
        path.write_text(rows, encoding="ascii", newline="\n")
    assert rows == path.read_text(encoding="ascii")
    print(rows, end="")
