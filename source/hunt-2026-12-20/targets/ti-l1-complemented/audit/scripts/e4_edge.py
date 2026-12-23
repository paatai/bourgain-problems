"""Item E for Theorem 7, Corollary 7.1, Example 7.2 and Theorem 6 (cyclic groups / the integers).

Part A  kappa_n = sup_t |sum_{j<=n} sin(jt)/j| <= 1 + pi (grid plus derivative bound), for n <= 2000.
Part B  the edge constant e_n = min{||mu||_1 on Z/M : mu^(-j) >= 1, mu^(j) = 0, 1 <= j <= n, other coefficients free}
        (complex measures, polygonal LP: v <= e_n <= v / cos(pi/K)) against the bound H_n / (2(1+pi)).
Part C  explicit edges, exact integer arithmetic: Bohr sets {m : {m sqrt2} in [a,b)}, squarefree numbers.
Part D  Example 6.2 (evidence only): eps(L) for {n : {n^2 sqrt2} < beta} by FFT; density in residue classes.
"""
from fractions import Fraction as Fr
from math import cos, gcd, isqrt, pi

import numpy as np
from scipy.optimize import linprog


def part_A():
    worst = 0
    for n in list(range(1, 60)) + [100, 200, 500, 1000, 2000]:
        t = np.linspace(0, pi, 20 * n + 1)
        s = np.zeros_like(t)
        for j in range(1, n + 1):
            s += np.sin(j * t) / j
        # derivative of the sum is bounded by n, grid spacing pi/(20 n): error <= pi/40
        worst = max(worst, float(np.abs(s).max()) + pi / 40)
    print(f"  sup over tested n of kappa_n <= {worst:.4f}  <  1 + pi = {1 + pi:.4f}")
    assert worst < 1 + pi


def edge_constant(n, M, K=32):
    pts = np.arange(M)
    C = np.exp(-2j * pi * np.outer(np.r_[-np.arange(1, n + 1), np.arange(1, n + 1)], pts) / M)
    I, O = C[:n], C[n:]
    Aub, bub = [], []
    for k in range(K):
        w = np.exp(-2j * pi * k / K)
        Aub.append(np.hstack([w.real * np.eye(M), -w.imag * np.eye(M), -np.eye(M)]))
        bub.append(np.zeros(M))
    re = lambda R: np.hstack([R.real, -R.imag, np.zeros((len(R), M))])
    im = lambda R: np.hstack([R.imag, R.real, np.zeros((len(R), M))])
    Aub.append(-re(I))
    bub.append(-np.ones(n))
    Aeq = np.vstack([re(O), im(O), im(I)])
    r = linprog(np.r_[np.zeros(2 * M), np.ones(M)], A_ub=np.vstack(Aub), b_ub=np.concatenate(bub), A_eq=Aeq,
                b_eq=np.zeros(len(Aeq)), bounds=[(None, None)] * (2 * M) + [(0, None)] * M, method="highs")
    assert r.status == 0
    return r.fun, r.fun / cos(pi / K)


def part_B():
    for n in (1, 2, 4, 8, 16, 32):
        M = max(4 * n + 1, 9)
        lo, hi = edge_constant(n, M)
        H = sum(1 / j for j in range(1, n + 1))
        print(f"  n={n:3d}, M={M:4d}: e_n in [{lo:.4f}, {hi:.4f}],  H_n/(2(1+pi)) = {H / (2 * (1 + pi)):.4f}")
        assert lo >= H / (2 * (1 + pi))


# ----- exact arithmetic with sqrt 2
def frac_in(m, a, b):
    """is {m sqrt2} in [a,b), a,b rational?  Exact: {m sqrt2} >= c iff m sqrt2 >= floor(m sqrt2) + c."""
    fl = isqrt(2 * m * m) if m >= 0 else -isqrt(2 * m * m) - (1 if m else 0)

    def ge(c):                    # m sqrt2 >= r with r rational
        r = fl + c
        if m >= 0:
            return r <= 0 or Fr(2 * m * m) >= r * r
        return r <= 0 and Fr(2 * m * m) <= r * r
    return ge(Fr(a)) and not (Fr(b) < 1 and ge(Fr(b)))


def squarefree(m):
    m = abs(m)
    if m == 0:
        return False
    q = 2
    while q * q <= m:
        if m % (q * q) == 0:
            return False
        q += 1
    return True


def part_C():
    for a, b in [(Fr(0), Fr(1, 2)), (Fr(1, 5), Fr(7, 10)), (Fr(0), Fr(9, 10)), (Fr(1, 3), Fr(2, 5))]:
        for n in (3, 10, 30):
            eta = float(min(b - a, 1 - (b - a))) / (n + 2)
            d = next(d for d in range(1, 10 ** 6) if 0 < (d * 2 ** .5) % 1 < eta)
            e = (d * 2 ** .5) % 1
            B = next(B for B in range(0, 10 ** 7) if ((B * 2 ** .5 - float(b)) % 1) < e / 2)
            ok = all(frac_in(B - j * d, a, b) and not frac_in(B + j * d, a, b) for j in range(1, n + 1))
            print(f"  Bohr set [a,b)=[{a},{b}), n={n}: d={d}, B={B}, edge verified exactly: {ok}")
            assert ok
    for n in (1, 2, 3, 4):
        found = None
        for d in ([1] if n == 1 else [1, 4, 36]):
            for B in range(n * d + 1, 400000):
                if all(not squarefree(B + j * d) for j in range(1, n + 1)) and all(squarefree(B - j * d) for j in range(1, n + 1)):
                    found = (B, d)
                    break
            if found:
                break
        print(f"  squarefree numbers, n={n}: B={found[0]}, d={found[1]}: B-jd squarefree, B+jd not, j=1..{n}")


def part_D():
    for beta in (Fr(3, 10), Fr(1, 2)):
        out = []
        for p in range(8, 18, 3):
            L = 2 ** p
            n = np.arange(-L, L + 1, dtype=object)
            ind = np.array([1.0 if frac_in(int(k) ** 2, Fr(0), beta) else 0.0 for k in n])
            F = np.fft.fft(ind - float(beta), 8 * L)
            out.append(f"L=2^{p}: {np.abs(F).max() / L:.4f}")
        print(f"  beta={beta}: eps(L) on a grid of 8L points: " + ", ".join(out))


if __name__ == "__main__":
    print("Part A")
    part_A()
    print("Part B")
    part_B()
    print("Part C")
    part_C()
    print("Part D")
    part_D()
    print("DONE")
