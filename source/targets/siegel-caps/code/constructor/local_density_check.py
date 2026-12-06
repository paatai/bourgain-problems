"""Evidence for Lemma 2 of CONSTRUCTOR.md (local densities, all p including p = 2).

Part 1 (p = 2, exact brute force, (m,n) = (3,2), r <= 4): checks the lifting identities of
  Lemma 2(a):  P_{r+1}(T) = 2^{D+n} M_r(T)   (r >= 1),   M_{r+1}(T) = 2^D M_r(T)   (r >= 2),
  for every T, where P_r = #{Y mod 2^r primitive : Y^T Y = T mod 2^r} and
  M_r = #{Y mod 2^r primitive : off-diagonal = T mod 2^r, diagonal = T mod 2^{r+1}}.
Part 2 (exact N_r by convolution over Sym_n(Z/p^r)): checks the inequality of Lemma 2(c),
  p^{-rD} N_r(T) <= C_p * s(Z_p^n / T Z_p^n)   for every T mod p^r with e = o_p(det T) < r,
  (s = number of subgroups), for (m,n,p,r) in a small list, and prints the largest ratio.
Run: python3 local_density_check.py
"""
import itertools
import math
import numpy as np

from subgroups_check import count_hnf


def part1():
    m, n = 3, 2
    D = m * n - n * (n + 1) // 2
    R = 5
    q = 2 ** R
    rng = np.arange(q)
    # all Y mod 2^R is 2^30: too many; use the fact that P_r, M_r only depend on Y mod 2^r
    res = {}
    for r in range(1, 5):
        qr = 2 ** r
        vals = np.array(list(itertools.product(range(qr), repeat=m * n)), dtype=np.int64)
        Y = vals.reshape(-1, m, n)
        G = np.einsum("kia,kib->kab", Y, Y)
        Y2 = Y % 2
        # rank 2 over F_2 of a 3x2 matrix: some 2x2 minor odd
        minors = [(Y2[:, i, 0] * Y2[:, j, 1] - Y2[:, i, 1] * Y2[:, j, 0]) % 2
                  for i, j in ((0, 1), (0, 2), (1, 2))]
        prim = (minors[0] | minors[1] | minors[2]).astype(bool)
        G = G[prim]
        P = {}
        Mr = {}
        for g in map(tuple, np.stack([G[:, 0, 0] % qr, G[:, 0, 1] % qr, G[:, 1, 1] % qr], 1)):
            P[g] = P.get(g, 0) + 1
        for g in map(tuple, np.stack([G[:, 0, 0] % (2 * qr), G[:, 0, 1] % qr,
                                      G[:, 1, 1] % (2 * qr)], 1)):
            Mr[g] = Mr.get(g, 0) + 1
        res[r] = (P, Mr)
    ok1 = ok2 = True
    for r in range(1, 4):
        P_next, _ = res[r + 1]
        _, M_r = res[r]
        q1 = 2 ** (r + 1)
        for t in itertools.product(range(q1), repeat=3):
            key_M = (t[0] % (2 ** (r + 1)), t[1] % 2 ** r, t[2] % (2 ** (r + 1)))
            if P_next.get(t, 0) != 2 ** (D + n) * M_r.get(key_M, 0):
                ok1 = False
    for r in range(2, 4):
        _, M_next = res[r + 1]
        _, M_r = res[r]
        for t in itertools.product(range(2 ** (r + 2)), range(2 ** (r + 1)), range(2 ** (r + 2))):
            key = (t[0] % 2 ** (r + 1), t[1] % 2 ** r, t[2] % 2 ** (r + 1))
            if M_next.get(t, 0) != 2 ** D * M_r.get(key, 0):
                ok2 = False
    maxP = max(max(res[r][0].values()) / 2 ** (r * D) for r in (3, 4))
    print(f"Part 1 (m,n)=(3,2), p=2: P_(r+1)=2^(D+n) M_r for r=1..3: {ok1};"
          f" M_(r+1)=2^D M_r for r=2,3: {ok2}; max_T P_r/2^(rD) (r=3,4) = {maxP:.1f}"
          f" (bound 2^(n+2mn-2D) = {2 ** (n + 2 * m * n - 2 * D)})")


def sym_index(n):
    return [(i, j) for i in range(n) for j in range(i, n)]


def N_table(m, n, q):
    """N[T] = #{X in M_{m x n}(Z/q) : X^T X = T}, T indexed by its upper triangle."""
    idx = sym_index(n)
    k = len(idx)
    f = np.zeros((q,) * k, dtype=np.int64)
    for v in itertools.product(range(q), repeat=n):
        f[tuple((v[i] * v[j]) % q for i, j in idx)] += 1
    nz = np.argwhere(f > 0)
    wts = f[tuple(nz.T)]
    cur = f.copy()
    for _ in range(m - 1):
        new = np.zeros_like(cur)
        for s, w in zip(nz, wts):
            new += w * np.roll(cur, shift=tuple(int(x) for x in s), axis=tuple(range(k)))
        cur = new
    return cur, idx


def elem_divs(T, p, cap):
    n = len(T)
    o = [0]
    for k in range(1, n + 1):
        best = cap
        for Rr in itertools.combinations(range(n), k):
            for Cc in itertools.combinations(range(n), k):
                d = int(round(np.linalg.det(np.array([[T[a][b] for b in Cc] for a in Rr], dtype=float))))
                if d != 0:
                    v = 0
                    while d % p == 0:
                        d //= p
                        v += 1
                    best = min(best, v)
        o.append(best)
    return [o[k] - o[k - 1] for k in range(1, n + 1)]


def part2():
    cases = [(3, 2, 2, 4), (3, 2, 3, 3), (3, 2, 5, 2), (4, 3, 2, 3), (4, 3, 3, 2), (5, 2, 2, 4), (5, 2, 3, 3)]
    for m, n, p, r in cases:
        q = p ** r
        D = m * n - n * (n + 1) // 2
        Cp = 2 ** (n + 2 * m * n - 2 * D) if p == 2 else (2 ** (n + 1) if m == n + 1 else 4)
        N, idx = N_table(m, n, q)
        worst, worst_T, tested = 0.0, None, 0
        cache = {}
        for t in itertools.product(range(q), repeat=len(idx)):
            T = [[0] * n for _ in range(n)]
            for (i, j), x in zip(idx, t):
                T[i][j] = T[j][i] = x
            dT = int(round(np.linalg.det(np.array(T, dtype=float))))
            if dT == 0:
                e = r
            else:
                e = 0
                while dT % p == 0:
                    dT //= p
                    e += 1
            if e >= r:
                continue
            es = elem_divs(T, p, r)
            key = tuple(sorted(es))
            if key not in cache:
                cache[key] = count_hnf(p, list(key))
            ratio = N[t] / p ** (r * D) / cache[key]
            tested += 1
            if ratio > worst:
                worst, worst_T = ratio, (t, key)
        print(f"Part 2 (m,n,p,r)=({m},{n},{p},{r}): {tested} T with e<r; max p^(-rD)N_r/s(T) ="
              f" {worst:.3f} at (T,type)={worst_T}; C_p = {Cp}; OK = {worst <= Cp}")


if __name__ == "__main__":
    part1()
    part2()
