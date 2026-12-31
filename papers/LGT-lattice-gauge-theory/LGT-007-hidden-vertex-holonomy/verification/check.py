"""Check Schur elimination and the loss bound for chains of two-component filters."""

import math

import numpy as np


def polar(M):
    U, _, Vh = np.linalg.svd(M)
    return U @ Vh


def check_holonomy():
    """Check positive block elimination, a return path, and a continuum example."""
    I, O = np.eye(2), np.zeros((2,2))
    A = np.diag([2.,1.])
    B = np.array([[2.,1.],[1.,2.]])
    K = np.block([[8*I,-A,O,-I],[-A,8*I,-B,O],[O,-B,8*I,-I],[-I,O,-I,8*I]])
    assert np.min(np.linalg.eigvalsh(K)) > 0
    keep = [0,1,4,5,6,7]
    X = K[keep,:][:,2:4]
    S = K[np.ix_(keep,keep)] - X @ np.linalg.solve(K[2:4,2:4], X.T)
    W = polar(-S[:2,4:]) @ polar(-S[4:,2:4]) @ polar(-S[2:4,:2])
    theta = np.arctan2(W[1,0], W[0,0])
    assert np.linalg.norm(polar(B) @ polar(A) - I) < 1e-13
    assert abs(theta-math.atan(1/6)) < 1e-13
    print(f"Schur loop angle {theta:.10f} rad; normalized trace {np.trace(W)/2:.9f}")
    # Products on open paths, in matrix notation. X=diag(1,-1), Y=sigma_x.
    for N in (10, 1000, 100000):
        h = 1/math.sqrt(N)
        P = np.diag(np.exp([h,-h]))
        T = I*math.cosh(h)+np.array([[0.,1.],[1.,0.]])*math.sinh(h)
        U = polar(np.linalg.matrix_power(P@T@np.linalg.inv(P)@np.linalg.inv(T),N))
        ang = math.atan2(U[1,0],U[0,0])
        print(f"  N={N:6d}   polar angle={ang:.9f} (limit -2 rad)")
    assert abs(ang+2) < 1e-4


def check_polygon():
    """Regular hyperbolic polygons saturate the fixed-length filter bound.

    Use m=L-1 filters on L-gon. Omit the last boost: it is the polar closure.
    The budget C bounds the negative log of the least amplitude, not a mean.
    """
    def hermsqrt(M):
        e, V = np.linalg.eigh(M)
        return (V * np.sqrt(e)) @ V.T
    I = np.eye(2)
    print("Optimal polar defect at cost C=1")
    for C in (0.2,1.,3.,6.):
        for L in (3,4,6,16,64,256):
            x = math.pi/L
            r = math.asinh(math.sinh(C/L)/math.sin(x))
            def vertex(i):
                z, w = math.cos(2*x*i), math.sin(2*x*i)
                return math.cosh(r)*I + math.sinh(r)*np.array([[z,w],[w,-z]])
            G = hermsqrt(vertex(0))
            P = I
            for i in range(1,L):
                inv = np.linalg.inv(G)
                T = hermsqrt(inv @ vertex(i) @ inv.T)
                G = G @ T
                P = P @ (T/np.linalg.eigvalsh(T)[-1])
            U = polar(P)
            measured = abs(math.atan2(U[1,0],U[0,0]))
            half_area = L*math.acos(math.cos(x)/math.cosh(C/L))-math.pi
            assert abs(math.cos(measured)-math.cos(half_area)) < 3e-10
            assert abs(math.log(np.linalg.svd(P,compute_uv=False)[-1])+C)<3e-10
            if C==1:
                print(f"  m={L-1:3d}  measured={measured:.7f}  bound={half_area:.7f}")
    print(f"  many-filter limit {math.hypot(math.pi,1)-math.pi:.7f}")


def check_random_filters(rng):
    """Stress test the upper bound with complex, noncoplanar boosts."""
    basis = np.array([[[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
    count = 0
    for m in (2,3,5,9,14):
        for _ in range(150):
            P = np.eye(2, dtype=complex)
            for _ in range(m):
                axis = rng.normal(size=3)
                X = np.einsum("a,aij->ij",axis/np.linalg.norm(axis),basis)
                s = rng.uniform(.003,.36)
                F = math.exp(-s)*(np.eye(2)*math.cosh(s)+X*math.sinh(s))
                P = P@F
            C = -math.log(np.linalg.svd(P,compute_uv=False)[-1])
            L = m+1
            bound = min(math.pi,L*math.acos(math.cos(math.pi/L)/math.cosh(C/L))-math.pi)
            theta = math.acos(np.clip(np.trace(polar(P)).real/2,-1,1))
            assert theta <= bound+1e-9
            count += 1
    print(f"Complex filter chains within the angle bound: {count}")


if __name__ == "__main__":
    check_holonomy()
    check_polygon()
    check_random_filters(np.random.default_rng(215))
