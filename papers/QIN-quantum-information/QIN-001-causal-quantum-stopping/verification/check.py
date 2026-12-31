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


if __name__ == "__main__":
    main()
