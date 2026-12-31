"""Exact scalar spot checks for GTT-QIN-001. Run with Python 3, without -O."""
from fractions import Fraction as F
from math import comb

alpha, lam, q = F(1, 16), F(15, 16), F(7, 8)
assert alpha*q == F(7, 128)
if not __debug__:
    raise SystemExit("Use Python without -O")
for d in (131072, 139263, 139264, 10**6, 10**9):
    m = d//8192
    N, x = m*m, F(m, d)
    w, t0 = 8*x, 1-33*x
    assert F(1, 1088) < w <= F(1, 1024)
    for prob in (q, F(1, 16), F(1, N)):
        e = 1-prob
        g = e+prob*w
        # Worst sector subtraction for the balancing preparation.
        loss = max(F(1,2), F(3,32), e/4+F(21,32), F(27,32))
        assert t0-loss >= (F(15,100) if prob==q else F(8,100))
        # Sufficient density comparisons for the two successive extractions.
        assert t0-loss >= F(1001,1000)*alpha
        assert t0-loss >= (F(1001,1000)*e if prob==q else prob)
        assert 1-F(3,4)/t0 >= F(24,100)
        assert 1+(x+2*x*e)/t0 <= F(1001,1000)
        if prob == q:
            assert 8*prob*w/g < F(55,1000)
            c2 = prob*w*g/4
            assert c2 > F(5,1000)**2 and w*w < F(19,100)**2*c2
        if prob == F(1,N):
            assert 8*w/g < F(8,1000)
            assert alpha*(1-8*w/g) > F(6,100)
print("PASS  sector bounds, deficit and peak constants (5 dimensions)")


def b(i,k,a):
    return comb(k,i)*a**i*(1-a)**(k-i)


def envelope(k,a):
    # Only 0, 1, 2 and 3 jumps can still contribute to survival.
    return 1-b(0,k,a)-b(1,k,a)-alpha*b(2,k,a)-alpha*(1-q)*b(3,k,a)


for den, H in ((25,1), (100,4), (250,7)):
    a = F(1,den)
    for k in (12*(den-1)+1, 13*(den-1)+1):
        B = alpha*b(2,k,a)
        assert B > F(1,100000)
        t = a*H
        delta = envelope(k+H,a)-envelope(k,a)
        increments = sum(a*(lam*b(1,i,a)+alpha*q*b(2,i,a)+alpha*(1-q)*b(3,i,a))
                         for i in range(k,k+H))
        assert delta == increments and 0 < delta <= F(392,100)*t*B
        assert t*(1-a)**(H-1) >= F(95,100)*t
print("PASS  binomial envelope, window mass and increment (6 windows)")

# Two-emission example. Columns are vec(T_j T_i) in time order 00, 01, 10, 11.
T = [[[8,0],[0,4]], [[0,7],[1,0]]]
W = [[F(sum(T[j][o][k]*T[i][k][r] for k in range(2)),65)
      for i in range(2) for j in range(2)] for r in range(2) for o in range(2)]
M = [[F(4225,2304),0,0,-F(8957,2016)],
     [0,F(845,288),-F(169,72),0],
     [0,-F(169,72),F(845,288),0],
     [-F(8957,2016),0,0,F(10985,882)]]
for i in range(4):
    for j in range(4):
        value = sum(W[i][k]*M[k][l]*W[j][l] for k in range(4) for l in range(4))
        assert value == (F([49,1][i%2],50) if i == j else 0)
for i,j in [(0,3),(1,2)]:
    assert 0 < M[i][i] < 16
    assert M[i][i]*M[j][j] > M[i][j]**2
    assert (16-M[i][i])*(16-M[j][j]) > M[i][j]**2
assert (M[1][1]+M[2][2]+2*M[0][3])/2 == -F(169,112)
print("PASS  qubit reset at 1/16 and partial transpose witness -169/112")
