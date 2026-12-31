"""Interval checks for the scalar estimates in GTT-QIN-001 v2. Python 3.9+, no dependencies."""
from fractions import Fraction as F
from math import isqrt


def require(condition, name):
    if not condition:
        raise ValueError(name)


def root_up(r):
    """Upper bound a nonnegative square root by an integer grid, using exact comparisons."""
    scale = 10**15
    n = isqrt((r.numerator * scale**2) // r.denominator)
    result = F(n+1, scale)
    require(result**2 >= r, "rounding")
    return result


def main():
    lo, hi = F(1,8704), F(1,8192)
    a, q, eps = F(1,16), F(7,8), F(1,10**12)
    lam, e, t = 1-a, 1-q, 1-33*hi
    hmin, hmax = 8*q*lo, 8*q*hi
    gmin, gmax = e+hmin, e+hmax
    # For m=floor(d/8192), d/m is largest at the top of each floor interval.
    # The relaxed upper bound 8192*(1+1/m) decreases for m >= 16.
    min_m=131072//8192
    require(min_m>=16 and 8192*(1+F(1,min_m))<=1/lo and F(1,8192)==hi,"floor interval")
    require(1+2+2+12+8+8==33 and t>0, "partition")
    require(lam+a*q==F(127,128) and a*e==F(1,128), "deadline masses")
    loss=max(F(1,2), 3*a/2, F(27,32), e/4+F(21,32))
    require(t-loss>=F(15,100), "balancing preparation")
    require(t-F(3,4)-2*hi*e/8>0 and t-hi/8>0, "positive residuals")
    require(1+hi*(1+2*e)/t <= F(1001,1000), "F2, F3 upper bounds")
    require(F(15,100)>F(1001,1000)*max(a,e), "returning preparations")
    require(16**2*a**2*8*q/F(63)==F(1,9), "kappa squared equals x g/9")
    require(gmax <= 1296*lam**2*lo, "available replacement mass")
    require((F(9,16)*F(7,16))==F(63,256), "off-diagonal cancellation")
    bmin=a-eps
    require(16*hmax/gmax<F(33,100)**2,"zero-error bound by monotonicity of h/(e+h)")
    require(16*hmax/e<F(331,1000)**2,"relaxed zero-error bound")
    B=root_up((a*hmax+2*eps)/gmin)+root_up(eps/gmin)+2*root_up(eps/hmin)+root_up(eps)
    require(16*B**2 < F(34,100)**2*bmin, "root mean square distance")
    prob=bmin*(1-F(34,100)**2)
    require(prob>F(1,32), "probability")
    print("PASS  Scalar interval estimates for all 1/8704 <= m/d <= 1/8192")
    print("PASS  RMS < 0.34 and large-memory probability >", float(prob), "> 1/32")


if __name__ == "__main__":
    main()
