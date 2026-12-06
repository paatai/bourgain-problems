#!/usr/bin/env python3
"""AUDITOR1, bdfkk-c0: stress test of the incidence inequality (main-prime) of Lewko arXiv:2609.27023v3, Theorem 1:
    I(P, L) <= 3 (mn)^(2/3) + m + n + mn/p   for P in F_p^2 with |P| = m and L a set of n distinct lines.

For a fixed P, the largest I(P, L) over all families of n distinct lines is the sum of the n largest values of
i(l) = |l cap P| over the p^2 + p lines, so checking every n against these top-n sums covers every L.
All comparisons are exact integer tests:  (pI - pm - pn - mn) <= 0  or  (pI - pm - pn - mn)^3 <= 27 p^3 (mn)^2.

Part A: every point set P in F_p^2, p in {2, 3, 5} (2^4, 2^9, 2^25 sets), every n.  Exhaustive.
Part B: p in {7, 11, 13, 17, 23, 31}: structured sets (lattices [r]x[s], subgroup x subgroup, unions of lines,
        conics, random sets of several densities) and a randomized hill climb that maximizes
        max_n I_top(n) / RHS(m, n).  Display: the largest ratio found (a ratio > 1 would be a counterexample).
Part C: Lemma 2 of CONSTRUCTOR.md (#{l : i(l) >= t} <= 1728 m^2/t^3 + 4m/t for t >= 2(1 + m/p)) on every set
        examined in Part B, and the largest empirical value of #{i(l) >= t} t^3 / m^2 there.
Run: python3 aud1_it_stress.py   (deterministic; needs numpy; Part A at p = 5 takes about a minute).
"""
import random
import sys

import numpy as np

SEED = 20261205


def lines_masks(p):
    """incidence matrix lines x points (points indexed x + p*y)."""
    L = []
    for b in range(p):  # x + b y = c
        for c in range(p):
            row = np.zeros(p * p, dtype=np.uint8)
            for y in range(p):
                row[((c - b * y) % p) + p * y] = 1
            L.append(row)
    for c in range(p):  # y = c
        row = np.zeros(p * p, dtype=np.uint8)
        for x in range(p):
            row[x + p * c] = 1
        L.append(row)
    M = np.array(L)
    assert M.shape == (p * p + p, p * p) and np.all(M.sum(axis=1) == p) and np.all(M.sum(axis=0) == p + 1)
    return M


def rhs_ok_vec(I, m, n, p):
    """vectorised exact test; I, m, n int64 arrays of equal shape."""
    lhs = p * I - p * m - p * n - m * n
    ok = lhs <= 0
    big = ~ok
    if np.any(big):
        l = lhs[big]
        mn = m[big] * n[big]
        if int(l.max()) ** 3 < 2 ** 62 and 27 * p ** 3 * int(mn.max()) ** 2 < 2 ** 62:
            ok[big] = l ** 3 <= (27 * p ** 3) * mn ** 2
        else:
            ok[big] = np.array([int(a) ** 3 <= 27 * p ** 3 * int(b) ** 2 for a, b in zip(l, mn)], dtype=bool)
    return ok


def ratio(I, m, n, p):
    return I / (3 * (m * n) ** (2 / 3) + m + n + m * n / p)


def exhaustive(p, chunk_bits=18):
    M = lines_masks(p)
    npts = p * p
    nl = M.shape[0]
    total = 2 ** npts
    worst = (0.0, None)
    ok_all = True
    ns = np.arange(1, nl + 1, dtype=np.int64)
    step = 2 ** min(chunk_bits, npts)
    for start in range(1, total, step):
        idx = np.arange(start, min(start + step, total), dtype=np.int64)
        X = ((idx[:, None] >> np.arange(npts)[None, :]) & 1).astype(np.int16)
        cnt = X @ M.T.astype(np.int16)  # i(l) per set and line
        m = X.sum(axis=1).astype(np.int64)
        cnt = -np.sort(-cnt, axis=1)
        I = np.cumsum(cnt, axis=1).astype(np.int64)
        mm = np.repeat(m[:, None], nl, axis=1)
        nn = np.repeat(ns[None, :], X.shape[0], axis=0)
        ok = rhs_ok_vec(I, mm, nn, p)
        ok_all &= bool(np.all(ok))
        r = I / (3 * (mm * nn) ** (2 / 3) + mm + nn + mm * nn / p)
        k = np.unravel_index(np.argmax(r), r.shape)
        if r[k] > worst[0]:
            worst = (float(r[k]), (int(m[k[0]]), int(nn[k]), int(I[k])))
    return ok_all, worst


def profile(P, M, p):
    x = np.zeros(p * p, dtype=np.int64)
    for (a, b) in P:
        x[a % p + p * (b % p)] = 1
    cnt = M.astype(np.int64) @ x
    return int(x.sum()), np.sort(cnt)[::-1]


def best_ratio_and_ok(m, cnt, p):
    I = np.cumsum(cnt).astype(np.int64)
    n = np.arange(1, len(cnt) + 1, dtype=np.int64)
    mm = np.full_like(n, m)
    ok = bool(np.all(rhs_ok_vec(I, mm, n, p)))
    r = ratio(I.astype(float), m, n.astype(float), p)
    j = int(np.argmax(r))
    return ok, float(r[j]), int(n[j])


def lemma2(m, cnt, p):
    ok = True
    worst = 0.0
    vals = cnt[cnt > 0]
    if len(vals) == 0:
        return True, 0.0
    for t in range(1, int(vals.max()) + 1):
        if t * p < 2 * (p + m):
            continue
        n = int((vals >= t).sum())
        if n == 0:
            continue
        ok &= n * t ** 3 <= 1728 * m * m + 4 * m * t * t
        worst = max(worst, n * t ** 3 / m ** 2)
    return ok, worst


def primitive_root(p):
    if p == 2:
        return 1
    qs = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % d for d in range(2, q))]
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in qs))


def structured_sets(p, rng):
    out = []
    for r in range(1, p + 1):
        for s in (r, min(p, 2 * r), max(1, r // 2)):
            out.append((f"[{r}]x[{s}]", [(a, b) for a in range(r) for b in range(s)]))
    g = primitive_root(p)
    for d in [d for d in range(1, p) if (p - 1) % d == 0]:
        h = pow(g, (p - 1) // d, p)
        H = sorted({pow(h, i, p) for i in range(d)})
        out.append((f"H{d}xH{d}", [(a, b) for a in H for b in H]))
        out.append((f"H{d}xH{d}+0", [(a, b) for a in H + [0] for b in H + [0]]))
    out.append(("parabola", [(x, x * x) for x in range(p)]))
    out.append(("hyperbola", [(x, pow(x, -1, p)) for x in range(1, p)]))
    for k in (2, 3, max(2, p // 3)):
        lines = [(rng.randrange(p), rng.randrange(p)) for _ in range(k)]
        out.append((f"union {k} lines", list({(x, (a * x + c) % p) for (a, c) in lines for x in range(p)})))
    for dens in (0.05, 0.1, 0.2, 0.35, 0.5, 0.75):
        out.append((f"random {dens}", [(a, b) for a in range(p) for b in range(p) if rng.random() < dens]))
    return [(nm, P) for nm, P in out if P]


def hill_climb(p, M, rng, iters):
    npts = p * p
    x = np.array([1 if rng.random() < 0.3 else 0 for _ in range(npts)], dtype=np.int64)
    if x.sum() == 0:
        x[0] = 1
    Mi = M.astype(np.int64)

    def score(x):
        m = int(x.sum())
        if m == 0:
            return -1.0
        cnt = np.sort(Mi @ x)[::-1]
        I = np.cumsum(cnt).astype(float)
        n = np.arange(1, len(cnt) + 1, dtype=float)
        return float(np.max(I / (3 * (m * n) ** (2 / 3) + m + n + m * n / p)))

    cur = score(x)
    best = (cur, x.copy())
    for _ in range(iters):
        y = x.copy()
        for _ in range(rng.choice([1, 1, 2, 3])):
            y[rng.randrange(npts)] ^= 1
        s = score(y)
        if s >= cur or rng.random() < 0.01:
            x, cur = y, s
            if s > best[0]:
                best = (s, y.copy())
    return best


def main():
    rng = random.Random(SEED)
    all_ok = True
    print("Part A: exhaustive over all point sets P in F_p^2 and all line families")
    for p in (2, 3, 5):
        ok, worst = exhaustive(p)
        all_ok &= ok
        print(f"  p={p}: sets=2^{p * p}, IT holds for all (P, L): {ok}; max ratio I/RHS = {worst[0]:.4f} at (m, n, I) = {worst[1]}")
        sys.stdout.flush()
    print("Part B/C: structured + random sets, and hill climbing (ratio > 1 would violate IT)")
    for p in (7, 11, 13, 17, 23, 31):
        M = lines_masks(p)
        worst = (0.0, None)
        ok_it = ok_l2 = True
        worst_l2 = 0.0
        for name, P in structured_sets(p, rng):
            m, cnt = profile(P, M, p)
            ok, r, n = best_ratio_and_ok(m, cnt, p)
            ok_it &= ok
            if r > worst[0]:
                worst = (r, (name, m, n))
            ok2, w2 = lemma2(m, cnt, p)
            ok_l2 &= ok2
            worst_l2 = max(worst_l2, w2)
        iters = 3000 if p <= 13 else 1200
        hc, xbest = hill_climb(p, M, rng, iters)
        m = int(xbest.sum())
        cnt = np.sort(M.astype(np.int64) @ xbest)[::-1]
        ok, r, n = best_ratio_and_ok(m, cnt, p)
        ok_it &= ok
        ok2, w2 = lemma2(m, cnt, p)
        ok_l2 &= ok2
        worst_l2 = max(worst_l2, w2)
        all_ok &= ok_it and ok_l2
        print(f"  p={p}: IT ok={ok_it}; max ratio structured = {worst[0]:.4f} at {worst[1]}; "
              f"hill-climb max ratio = {r:.4f} (m={m}, n={n}); Lemma 2 ok={ok_l2}, max n_t t^3/m^2 = {worst_l2:.3f}")
        sys.stdout.flush()
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
