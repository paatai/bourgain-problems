#!/usr/bin/env python3
"""bdfkk-c0 numerics, part 3: worst-case B for the explicit (conditional) upper bound.

For a prime p and A in F_p (|A| = N), compute i(l) = |l cap (A x A)| for all p^2 + p lines of F_p^2
(lines x + b y = c, b, c in F_p, and y = c), and E_b := E(A, bA) = sum_c i(l_{b,c})^2 for all b in F_p^*.
For each k, S_k := (sum of the k largest E_b) = max over |B| = k, B in F_p^*, of sum_{b in B} E(A, bA).
Exact integer checks (counts come from numpy bincount on int64; all comparisons are done on Python ints):
  (BKT) sum_{b != 0} E_b = N^4 - 2N^3 + pN^2;
  (T1)  S_k <= 167 N^3 k^(1/2) + 8 N^3 + 2 N^2 k + 2 N^4 k / p        for every 1 <= k <= p - 1;
  (TC)  S_k <= 179 min(p/N, k)^(-1/2) N^3 k                            for every 1 <= k <= min(N, p - 1);
  (LW)  Lewko's inequality I(P, L) <= 3 (mn)^(2/3) + m + n + mn/p for P = A x A and every family
        L_t = {lines with i(l) >= t}, t = 1, 2, ...;
  (RL)  #{l : i(l) >= t} <= 1728 m^2 / t^3 + 4 m / t  for every integer t >= 2 (1 + m/p), m = N^2.
Printed (floating point, display only): max_k S_k / RHS(T1); max over k <= min(N, p/N) of S_k / (N^3 k^(1/2));
max over t >= 2(1 + m/p) of #{i(l) >= t} t^3 / m^2.
"""
import random
from math import isqrt

import numpy as np

PRIMES = [101, 211, 503, 1009]
SEED = 7


def primitive_root(p):
    phi = p - 1
    fac, n, q = [], phi, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, phi // q, p) != 1 for q in fac):
            return g


def line_incidences(A, p):
    """counts[b][c] = |{(x, y) in A x A : x + b y = c}| for b, c in F_p; plus horizontal lines."""
    a = np.array(A, dtype=np.int64)
    counts = np.zeros((p, p), dtype=np.int64)
    for b in range(p):
        vals = (a[:, None] + b * a[None, :]) % p
        counts[b] = np.bincount(vals.ravel(), minlength=p)
    horiz = np.zeros(p, dtype=np.int64)
    horiz[a] = len(A)
    return counts, horiz


def check_set(A, p):
    N = len(A)
    m = N * N
    counts, horiz = line_incidences(A, p)
    E = [int((counts[b].astype(object) ** 2).sum()) for b in range(1, p)]
    ok = sum(E) == N ** 4 - 2 * N ** 3 + p * N ** 2
    Es = sorted(E, reverse=True)
    S = 0
    worst_T1 = 0.0
    worst_main = 0.0
    for k in range(1, p):
        S += Es[k - 1]
        L = p * S - 8 * p * N ** 3 - 2 * p * N ** 2 * k - 2 * N ** 4 * k
        ok &= L <= 0 or L * L <= 167 ** 2 * p * p * N ** 6 * k
        rhs = 167 * N ** 3 * k ** 0.5 + 8 * N ** 3 + 2 * N ** 2 * k + 2 * N ** 4 * k / p
        worst_T1 = max(worst_T1, S / rhs)
        if k <= N:
            ok &= S * S * min(p, k * N) <= 179 ** 2 * N ** 7 * k * k
        if k <= N and k * N <= p:
            worst_main = max(worst_main, S / (N ** 3 * k ** 0.5))
    inc = np.concatenate([counts.ravel(), horiz])
    inc = inc[inc > 0]
    vals, freq = np.unique(inc, return_counts=True)
    vals = [int(v) for v in vals]
    freq = [int(f) for f in freq]
    worst_RL = None
    for t in range(1, max(vals) + 1):
        n = sum(f for v, f in zip(vals, freq) if v >= t)
        I = sum(v * f for v, f in zip(vals, freq) if v >= t)
        if n == 0:
            continue
        lhs = p * I - p * m - p * n - m * n
        ok &= lhs <= 0 or lhs ** 3 <= 27 * p ** 3 * (m * n) ** 2
        if t * p >= 2 * (p + m):
            ok &= n * t ** 3 <= 1728 * m * m + 4 * m * t ** 2
            worst_RL = max(worst_RL or 0.0, n * t ** 3 / m ** 2)
    return ok, worst_T1, worst_main, worst_RL


def test_sets(p, rng):
    g = primitive_root(p)
    r = isqrt(p)
    q23 = round(p ** (2 / 3))
    out = []
    for N in sorted({r, q23, p // 4, p // 2}):
        out.append((f"interval[1..{N}]", list(range(1, N + 1))))
    for N in sorted({r, q23, p // 4}):
        out.append((f"random({N})", rng.sample(range(p), N)))
    out.append((f"GP({r})", [pow(g, i, p) for i in range(r)]))
    divs = [d for d in range(2, p - 1) if (p - 1) % d == 0]
    for target in (r, q23, (p - 1) // 2):
        d = min(divs, key=lambda d: abs(d - target))
        h = pow(g, (p - 1) // d, p)
        out.append((f"subgroup(order {d})", sorted({pow(h, i, p) for i in range(d)})))
    out.append(("AP+GP", sorted(set(range(1, r + 1)) | {pow(2, i, p) for i in range(r)})))
    out.append(("2-dim GAP", sorted({(i + 7 * r * j) % p for i in range(r // 2 + 1) for j in range(3)})))
    return out


def main():
    rng = random.Random(SEED)
    all_ok = True
    print("p | set | N | checks ok | max_k S_k/RHS(T1) | max_{k<=min(N,p/N)} S_k/(N^3 k^1/2) | max_t n_t t^3/m^2")
    for p in PRIMES:
        seen = set()
        for name, A in test_sets(p, rng):
            A = sorted(set(a % p for a in A))
            key = tuple(A)
            if key in seen:
                continue
            seen.add(key)
            ok, w1, w2, w3 = check_set(A, p)
            all_ok &= ok
            w3s = "n/a (no t >= 2(1+m/p) with n_t > 0)" if w3 is None else f"{w3:.4f}"
            print(f"{p} | {name} | {len(A)} | {ok} | {w1:.4f} | {w2:.4f} | {w3s}")
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
