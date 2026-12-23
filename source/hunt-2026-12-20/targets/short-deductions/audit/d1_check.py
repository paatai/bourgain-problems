"""Independent checks for claim D1 (P291).  One core, about a minute.

1. r_3(m^2) by direct counting against Hurwitz's formula, all m <= 400.
2. r_4(E) by direct counting against Jacobi: r_4(E) = 8*sigma(E) for odd E, E <= 3000.
3. growth of r_3(m^2)/m along products of primes 3 mod 4 and of r_4(E)/E along odd primorials.
4. residue counts mod p of integral ternary and quaternary forms (used in the auditor's
   extension to all rational tori), against the closed formulas.
5. the chain of inequalities of D1 on T^3: ratio ||f_E||_6^6 / ||f_E||_2^6 computed exactly as a
   lattice count (number of additive sextuples on the sphere), against the lower bound of the proof.
"""
import itertools
import math
from collections import defaultdict

import numpy as np
from sympy import divisor_sigma, factorint, jacobi_symbol, primerange, Matrix


def r2_table(X):
    t = np.zeros(X + 1, dtype=np.int64)
    s = int(math.isqrt(X))
    for a in range(-s, s + 1):
        bmax = math.isqrt(X - a * a)
        b = np.arange(-bmax, bmax + 1)
        np.add.at(t, a * a + b * b, 1)
    return t


def r3(n, t2):
    s = math.isqrt(n)
    a = np.arange(-s, s + 1)
    return int(t2[n - a * a].sum())


def hurwitz(m):
    out = 6
    for p, a in factorint(m).items():
        if p == 2:
            continue
        chi = 1 if p % 4 == 1 else -1
        out *= int(divisor_sigma(p**a)) - chi * int(divisor_sigma(p ** (a - 1)))
    return out


M = 400
t2 = r2_table(M * M)
bad = [m for m in range(1, M + 1) if r3(m * m, t2) != hurwitz(m)]
print("1. Hurwitz's formula, m <=", M, "failures:", bad)

X = 3000
t2s = t2[: X + 1]
bad = []
for E in range(1, X + 1, 2):
    r4 = int((t2s[: E + 1] * t2s[E::-1][: E + 1]).sum())
    if r4 != 8 * int(divisor_sigma(E)):
        bad.append(E)
print("2. r_4(E) = 8 sigma(E), odd E <=", X, "failures:", bad)

m = 1
print("3. r_3(m^2)/m:", end=" ")
for p in [p for p in primerange(3, 120) if p % 4 == 3]:
    m *= p
    print(f"{p}:{hurwitz(m)/m:.2f}", end=" ")
print()
E = 1
print("   r_4(E)/E:", end=" ")
for p in primerange(3, 120):
    E *= p
    print(f"{p}:{8*int(divisor_sigma(E))/E:.2f}", end=" ")
print()

ternary = [
    Matrix([[1, 0, 0], [0, 2, 0], [0, 0, 5]]),
    Matrix([[2, 1, 0], [1, 3, 1], [0, 1, 4]]),
]
quaternary = [
    Matrix.diag(1, 1, 2, 3),
    Matrix([[2, 1, 0, 0], [1, 2, 1, 0], [0, 1, 3, 1], [0, 0, 1, 5]]),
]
bad = []
for A in ternary + quaternary:
    n = A.shape[0]
    d = int(A.det())
    B = np.array(A.tolist(), dtype=np.int64)
    for p in primerange(3, 14):
        if d % p == 0:
            continue
        grid = np.array(list(itertools.product(range(p), repeat=n)), dtype=np.int64)
        val = np.einsum("ij,jk,ik->i", grid, B, grid) % p
        cnt = np.bincount(val, minlength=p)
        if n == 3:
            for a in range(1, p):
                want = p * p + p * int(jacobi_symbol((-d * a) % p, p))
                if cnt[a] != want:
                    bad.append((n, d, p, a))
        else:
            chi = int(jacobi_symbol(d % p, p))
            if cnt[0] != p**3 + chi * (p * p - p):
                bad.append((n, d, p, 0))
print("4. residue counts of sample forms, failures:", bad)

print("5. T^3, normalized measure: E, r, ||f||_6/||f||_2 (exact), (||f||_6/||f||_2)/(r/E^(1/2))^(1/2)")
for m in (1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21):
    E = m * m
    s = m
    pts = [
        (a, b, c)
        for a in range(-s, s + 1)
        for b in range(-s, s + 1)
        for c in range(-s, s + 1)
        if a * a + b * b + c * c == E
    ]
    r = len(pts)
    P = np.array(pts, dtype=np.int64)
    L = 6 * s + 3
    code = lambda v: ((v[:, 0] + 3 * s) * L + (v[:, 1] + 3 * s)) * L + (v[:, 2] + 3 * s)
    S2 = (P[:, None, :] + P[None, :, :]).reshape(-1, 3)
    c2 = defaultdict(int)
    u, k = np.unique(code(S2), return_counts=True)
    vec = np.stack([u // (L * L) - 3 * s, (u // L) % L - 3 * s, u % L - 3 * s], axis=1)
    S3 = (vec[:, None, :] + P[None, :, :]).reshape(-1, 3)
    w = np.repeat(k, r)
    c3 = np.bincount(code(S3), weights=w)
    six = float((c3**2).sum()) ** (1 / 6)
    ratio = six / math.sqrt(r)
    print(f"   {E:4d} {r:4d} {ratio:.4f} {ratio/ math.sqrt(r/m):.4f}")
