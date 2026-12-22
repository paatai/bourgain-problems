#!/usr/bin/env python3
"""Auditor's own check of Section 6 (general integral forms q) and of the pointwise identity in Lemma 4, in exact integers.

q(m) = sum_{i<=j} q_ij m_i m_j, H = Hessian (2q = x^T H x), D = det H.  For a prime s not dividing 2D the text claims
  even n:  N_s = s^{n-1} + chi (s-1) s^{n/2-1},  chi = ((-1)^{n/2} D / s),
           S_s(l) = chi s^{n/2-1} ( s 1_{q*(l)=0} - 1 )  for l != 0,   with exactly N_s - 1 vectors l != 0 with q*(l) = 0,
           where q* is the inverse form (here: q*(l) = 0  iff  l^T adj(H) l = 0 mod s; adj(H) needs no diagonalisation);
  n = 3 :  N_s = s^2 and N_{s^2} = s^4 + s^3 - s^2.
S is computed by listing the zeros b of q and counting l.b mod s:  S_s(l) = c_0 - c_1  (c_t constant on t != 0; verified).
"""
import itertools
from fractions import Fraction as F
import numpy as np
from sympy import Matrix, legendre_symbol


def hess(qij, n):
    H = np.zeros((n, n), dtype=np.int64)
    for (i, j), c in qij.items():
        if i == j:
            H[i, i] += 2 * c
        else:
            H[i, j] += c
            H[j, i] += c
    return H


def grid(M, n):
    return np.stack(np.meshgrid(*[np.arange(M)] * n, indexing="ij"), -1).reshape(-1, n).astype(np.int64)


def qval(qij, X, M):
    v = np.zeros(len(X), dtype=np.int64)
    for (i, j), c in qij.items():
        v = (v + c * X[:, i] * X[:, j]) % M
    return v


def sums_prime(qij, n, s):
    X = grid(s, n)
    Z = X[qval(qij, X, s) == 0]
    S = np.empty(len(X), dtype=np.int64)
    step = max(1, 20_000_000 // max(1, len(Z)))
    for a in range(0, len(X), step):
        P = (X[a:a + step] @ Z.T) % s
        c = np.stack([(P == t).sum(1) for t in range(s)], 1)
        assert (c[:, 1:] == c[:, 1:2]).all()
        S[a:a + step] = c[:, 0] - c[:, 1]
    return X, len(Z), S


forms = {
    "x^2+y^2+z^2": (3, {(0, 0): 1, (1, 1): 1, (2, 2): 1}),
    "A3 (x^2+y^2+z^2+xy+yz)": (3, {(0, 0): 1, (1, 1): 1, (2, 2): 1, (0, 1): 1, (1, 2): 1}),
    "x^2+2y^2+5z^2+xz": (3, {(0, 0): 1, (1, 1): 2, (2, 2): 5, (0, 2): 1}),
    "4 squares": (4, {(i, i): 1 for i in range(4)}),
    "x^2+xy+y^2+z^2+zw+w^2": (4, {(0, 0): 1, (0, 1): 1, (1, 1): 1, (2, 2): 1, (2, 3): 1, (3, 3): 1}),
    "x^2+y^2+z^2+2w^2": (4, {(0, 0): 1, (1, 1): 1, (2, 2): 1, (3, 3): 2}),
    "x^2+y^2+z^2+3w^2": (4, {(0, 0): 1, (1, 1): 1, (2, 2): 1, (3, 3): 3}),
    "x^2+xy+y^2+z^2+zw+2w^2+yz": (4, {(0, 0): 1, (0, 1): 1, (1, 1): 1, (2, 2): 1, (2, 3): 1, (3, 3): 2, (1, 2): 1}),
    "A4": (4, {(0, 0): 1, (1, 1): 1, (2, 2): 1, (3, 3): 1, (0, 1): -1, (1, 2): -1, (2, 3): -1}),
    "6 squares": (6, {(i, i): 1 for i in range(6)}),
    "(x^2+xy+y^2)^{+3}": (6, {**{(i, i): 1 for i in range(6)}, (0, 1): 1, (2, 3): 1, (4, 5): 1}),
    "E6": (6, {**{(i, i): 1 for i in range(6)}, (0, 1): -1, (1, 2): -1, (2, 3): -1, (3, 4): -1, (2, 5): -1}),
}
primes = {3: [3, 5, 7, 11, 13], 4: [3, 5, 7, 11], 6: [3, 5]}
allok = True
for name, (n, q) in forms.items():
    H = hess(q, n)
    D = int(Matrix(H.tolist()).det())
    assert all(Matrix(H[:k, :k].tolist()).det() > 0 for k in range(1, n + 1)), "not positive definite"
    adj = np.array(Matrix(H.tolist()).adjugate().tolist(), dtype=np.int64)
    print(f"\n{name}: n={n}, D={D}")
    for s in primes[n]:
        if (2 * D) % s == 0:
            print(f"   s={s}: divides 2D, skipped")
            continue
        X, N, S = sums_prime(q, n, s)
        iso = ((X @ (adj % s) % s) * X).sum(1) % s == 0  # l^T adj(H) l = 0
        nz = X.any(1)
        if n % 2 == 0:
            chi = int(legendre_symbol(((-1) ** (n // 2) * D) % s, s))
            Ns = s ** (n - 1) + chi * (s - 1) * s ** (n // 2 - 1)
            pred = chi * s ** (n // 2 - 1) * (s * iso.astype(np.int64) - 1) + s ** (n - 1) * (~nz)
            good = N == Ns and (pred == S).all() and int((iso & nz).sum()) == N - 1
            if n == 4:
                L2 = F(int(sum(int(v) ** 4 for v in S)), N**2 * s**6)
                claim = (chi != 1) or L2 >= (1 + F(1, s) - F(1, s * s)) ** 2
                txt = f"Lambda = {float(L2)**0.5:.5f}"
            else:
                L3 = F(int(sum(abs(int(v)) ** 3 for v in S)) ** 2, N**3 * s**15)
                claim = L3 >= ((1 + F(1, 12 * s)) * (1 - F(1, s * s))) ** 3
                txt = f"Lambda = {float(L3)**(1/3):.5f}"
            allok &= bool(good and claim)
            verdict = "not claimed (n = 4, chi = -1)" if n == 4 and chi != 1 else ("ok" if claim else "FAIL")
            print(f"   s={s}: chi={chi:+d}  N_s={N}  formula {'ok' if good else 'FAIL'}; {txt}; Lemma 5 inequality {verdict}")
        else:
            good = N == s * s
            line = f"   s={s}: N_s={N} {'ok' if good else 'FAIL'}"
            if s <= 7:
                M = s * s
                Y = grid(M, 3)
                N2 = int((qval(q, Y, M) == 0).sum())
                g2 = N2 == s**4 + s**3 - s**2
                good &= g2
                line += f"; N_(s^2)={N2} {'ok' if g2 else 'FAIL'}"
            allok &= bool(good)
            print(line)

print("\nPointwise S_15(l) = S_3(l) S_5(l), with S_15(l) = c_0 - c_3 - c_5 + c_1, c_t = #{b in C_15 : l.b = t mod 15};"
      "\nall l in (Z/15)^3 for n = 3, 5000 random l for n = 4:")
for name in ("x^2+y^2+z^2", "x^2+2y^2+5z^2+xz", "4 squares", "x^2+y^2+z^2+3w^2"):
    n, q = forms[name]
    X = grid(15, n)
    Z = X[qval(q, X, 15) == 0]
    rng = np.random.default_rng(1)
    sel = np.arange(len(X)) if len(X) < 5000 else rng.choice(len(X), 5000, replace=False)
    P = (X[sel] @ Z.T) % 15
    S15 = (P == 0).sum(1) - (P == 3).sum(1) - (P == 5).sum(1) + (P == 1).sum(1)
    look = {}
    for s in (3, 5):
        XX, _, SS = sums_prime(q, n, s)
        look[s] = {tuple(x): int(v) for x, v in zip(XX, SS)}
    good = all(int(a) == look[3][tuple(x % 3)] * look[5][tuple(x % 5)] for a, x in zip(S15, X[sel]))
    allok &= good
    print(f"   {name}: {len(sel)} vectors l, {'ok' if good else 'FAIL'}")
print("\nALL CHECKS PASSED" if allok else "\nSOME CHECK FAILED")
