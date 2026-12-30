"""Dimension budgets and restricted kernels, without a geometric realization."""
from math import comb
import sympy as sp

target = sum(comb(4,p)*comb(4,p+2) for p in range(3))
assert target == 28
for d in (3,9):
    q, remainder = divmod(16*d*(d+1), d+9)
    assert not remainder
    lower = q-2+2*8
    print("d, Euler, minimum Ext2, minimum kernel", d, q, lower, lower-target)

# In dimension 30, project onto the first 28 coordinates.
I = sp.eye(30)
sigma = I[:28,:]
for i, expected in [(1,0),(28,1)]:
    B = I[:,[0,i,0]]  # one redundant column
    lost = B.rank()-(sigma*B).rank()
    assert lost == expected
    print("source rank, image rank, invisible dimension", B.rank(), (sigma*B).rank(), lost)
