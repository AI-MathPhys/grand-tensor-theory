"""Exact rational checks for the fixed four-collision channel, including witness margins."""
from fractions import Fraction as F
from math import isqrt, floor, ceil


def require(ok, what):
    if not ok:
        raise ArithmeticError(what)


def up(r):
    return F(1+isqrt(10**30*r.numerator//r.denominator),10**15)


def main():
    lo, hi = F(1,8704), F(1,8192)
    h, H = 7*lo, 7*hi
    g, G = F(1,8)+h, F(1,8)+H
    a, lam, q = F(1,16), F(15,16), F(7,8)
    t = 1-33*hi
    require(8192*(1+F(1,16))==1/lo and 33==1+2+2+12+8+8, "dimensions")
    require(t-F(27,32)>F(15,100) and t-F(3,4)-2*hi/8>0 and t-hi/8>0, "balance")
    require(G<=1296*lam**2*lo and F(9,16)*F(7,16)==F(63,256), "pairing")
    require(lam+a*q==F(127,128), "deadline three")
    rows=((F(1,10),F(9,10)),(F(3,5),F(2,5)))
    pi=(F(2,5),F(3,5))
    require(all(sum(pi[i]*row[j] for i,row in enumerate(rows))==pi[j] for j in range(2)), "stationary")
    require(min(r[j]/pi[j] for r in rows for j in range(2))==F(1,4), "fixed replacement")
    require(sum(min(pair) for pair in zip(*rows))==F(1,2), "variable replacement")
    print("PASS  Channel constants and binary example")
    require(1-8*H/G==F(975,1031) and H/(G+H)==F(7,1038), "peak endpoint")
    require(h/(g+h)==F(7,1102) and 256*h/(g+h)>1, "nonzero saving")
    require((ceil(1024*(1-8*H/G)),1024-floor(1024*H/(G+H)))==(969,1018), "example")
    print("PASS  Exact peak fractions and example [969, 1018]")
    require(t-F(29,32)>F(8,100) and F(1,256)<1134*lam**2*lo, "small increment")
    require(8*8*hi<F(255,256), "integer endpoint")
    print("PASS  Separate small-increment endpoint")
    eps=F(7,8*10**9)
    B=up((a*H+2*eps)/g)+up(eps/g)+2*up(eps/h)+up(eps)
    require(16*B*B<F("0.365")**2*(a-eps), "survivor bound")
    require((a-eps)*(1-F("0.365")**2)>F(1,32), "survivor probability")
    print("PASS  Reference tolerance 7/8 times 10^-9, RMS below 0.365")
    margin=F(1,10**6)
    b=(F(1,512)-margin)/(F(1,32)+H)
    budget=a*H+(F(1,32)+H)*lam*2*hi+margin
    require(b>F("0.0608") and lam*hi<F("0.000115") and budget<F("0.0000618"), "population bounds")
    require(10*512*hi/t<1, "contrast")
    c=1/g+1/(512*h)+(up(1/g)+up(1/h))**2/510
    require(c<F("13.28"), "weighted estimate")
    require(16*F("0.0000618")*F("13.28")<F("0.466")**2*F("0.0608"), "cross block")
    require(16*F("0.000115")<F("0.175")**2*F("0.0608"), "leakage")
    p=F("0.0608")*(1-F("0.641")**2)
    require(p>F(1,32),"population probability")
    require(a*(F(1,8)-F(3,32))==F(1,512), "ideal score")
    print("PASS  Population scores, RMS below 0.641 and probability above", float(p))



def extension():
    a,q,w0,w1 = F(1,16),F(7,8),F(1,1088),F(1,1024)
    ratio = lambda w:q*w/(F(1,8)+q*w)
    require(ratio(w0)==F(7,1095) and ratio(w1)==F(7,1031),"private rejection")
    e=F(1,10**9)
    b=up((a*w1+2*e)/255)+up(e/255)+2*up(1088*e)+up(e/256)
    require(b<F("0.0027") and a-e/256-16*b*b>F(1,32),"small increment tolerance")
    require(2+a+a/8==F(265,128),"mean stopping time")
    require(q*w0*(F(1,8)+q*w0)>4*F("0.005")**2,"clock cross coefficient")
    require(4*w1 < F("0.19")**2*q*(F(1,8)+q*w1),"window ratio")
    # Bound exp(13 + 1/24) by a Taylor polynomial and a geometric tail.
    z=F(13)+F(1,24)
    term=total=F(1)
    for n in range(1,70):
        term*=z/n
        total+=term
    upper=total+term*z/(70-z)
    require(a*169/(2*upper)>F(1,10**5),"late graph mass")
    require(F(30,12)+q+z/24<F("3.92"),"increment")
    scale=F("0.005")*F("0.95")*F(1,10**5)
    price=F("3.92")*F("0.19")/F("0.95")+F("1.01e-10")/scale
    require(price<F("0.79"),"frozen window")
    require((F(7,8)-price)*F(1,10**5)-F("2e-8")-F("3e-20")>F("1e-7"),"same histories")
    require(F("0.79")<1-F(9,128)-F("0.011"),"linear storage")
    require(4*F("1e-26") < F("1e-20")/2500,"integrated allowance")
    require(q*(F(1,8)+q*w1)/25 < F("0.96")*F("0.49")**2,"thinning")
    print("PASS  Private rejection, small increment, clock, integration and thinning margins")


def integrated_costs():
    """Theorem 8.6. Calendar a here is distinct from alpha in the channel."""
    a_max = F(1,25)
    t_min, t_max = a_max/2, a_max
    eta, tolerance = F("1e-26"), F("1e-20")
    bad = 2*eta/(tolerance*t_min**2)
    require(bad == F("0.005"), "scaled bad starts")
    good = 1 - 2*a_max - bad
    require(good == F("0.915") and good >= F("0.91"), "scaled good starts")
    mass = F("0.91") * F("1e-7")
    require(mass == F("9.1e-8") and mass*F("1e-8") == F("9.1e-16"), "first-cut charges")
    require(tolerance*t_min**2 == F("4e-24") and tolerance*t_max**2 == F("1.6e-23"),
            "guaranteed and necessary scales for at least two cuts")
    # Check both sides of the floor discontinuities using exact arithmetic.
    for n in (1,2,3,25,100,10**22,10**23,10**24):
        for z in (F(n), F(n)+F(999,1000)):
            a = a_max/z
            t = a*floor(z)
            count = floor(1+13*(1-a)/a) - ceil(1+12*(1-a)/a) + 1
            require(t_min <= t <= t_max and a*count >= 1-2*a, "calendar rounding")
            length = 1+floor(tolerance*t*t/a)
            require(a>F("4e-24") or length>=2, "two-cut sufficiency")
            require(a<=F("1.6e-23") or length==1, "two-cut necessity")
    require(2*F(56,1031)==F(112,1031) and (1-F(112,1031))/16>F(1,32), "conditional tail")
    require(F("1.001")*max(F(1,16),F(1,8)) < F("0.15"), "return capacities")
    for ratio in (8192,8704):
        alpha, h = F(1,16), F(7,ratio)
        g = F(1,8)+h
        require(16*h/g < F(1,2), "exact probability tail")
        require(1-F(1,16)-2*up(h/g)>F(3,4), "entropy coefficient")
        b, d2, d3 = alpha, alpha/8, alpha*g
        score = alpha*g-F(3,32)*b
        terminal = (513*d3-511*d3)/2-F(3,32)*b-512*(b-8*d2)
        require(score == terminal == F(1,512)+h/16, "inexact witness example")
        require(score-(F(1,512)-F("1e-6"))>50*F("1e-6"), "score margin")
    print("PASS  Window count, first-cut charges, persistence thresholds, exact tail and returns")


def response_calculations():
    """Arithmetic only, for the post-review response. The theorem statements are checked separately."""
    h0, h1, w1 = F(7,8704), F(7,8192), F(1,1024)
    g0 = F(1,8)+h0
    d2, d3 = F("1e-7"), F("1e-4")
    rms = 16*(up((h1/16+w1*d2)/g0) + up(d3*8/7)
              + (up(1/g0)+up(1/h0))*up(d2) + up(d2/8192))
    require(rms < F("0.694") and (1-F("0.694")**2)/16 > F(1,32),
            "response for exact public detectors")
    require(512-1 >= 510 and F("4.87e-10")*(1+F(3,32)+2*512) < F("5e-7"),
            "alternative population penalty")
    print("PASS  Separate post-review calculations for the response log")


if __name__ == "__main__":
    main()
    extension()
    integrated_costs()
    response_calculations()
