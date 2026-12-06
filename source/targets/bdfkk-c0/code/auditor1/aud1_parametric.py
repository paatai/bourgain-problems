#!/usr/bin/env python3
"""AUDITOR1, bdfkk-c0: exhaustive test of the per-degree estimate behind (main-prime) in Lewko arXiv:2609.27023v3
(Section "Proof of Theorem 1", display eq:parameter):

    I(P, L) <= m (e + 1) + d (d - 1) + n,   e = floor(2n/(d + 2)),   for every integer 1 <= d < p,

for P in F_p^2 with |P| = m and L a set of n distinct lines.  Since (main-prime) is obtained from this family by
one choice of d (plus Vinh's count when mn > p^3), the family is a stronger statement than (main-prime), so this is a
sharper probe of the argument than aud1_it_stress.py.  The top-n reduction of aud1_it_stress.py makes the check
cover every line family: for fixed P the largest I(P, L) with |L| = n is the sum of the n largest |l cap P|.

Part A: every point set in F_p^2 for p in {2, 3, 5}, every n, every d in [1, p - 1].  Exact integer comparisons.
Part B: p in {7, 11, 13}: the structured and random sets of aud1_it_stress.py plus hill climbing on the margin.
Display: the smallest margin RHS - I found, and where.
Run: python3 aud1_parametric.py   (deterministic; needs numpy; a few minutes)
"""
import random
import sys

import numpy as np

from aud1_it_stress import lines_masks, profile, structured_sets

SEED = 20261206


def rhs_table(p, m, nl):
    """R[k, d-1] = min over nothing; returns array shape (len(m), nl, p-1) of the right side for n = 1..nl."""
    n = np.arange(1, nl + 1, dtype=np.int64)[None, :, None]
    d = np.arange(1, p, dtype=np.int64)[None, None, :]
    e = (2 * n) // (d + 2)
    return m[:, None, None] * (e + 1) + d * (d - 1) + n


def exhaustive(p, chunk_bits=16):
    M = lines_masks(p).T.astype(np.int16)
    npts = p * p
    nl = M.shape[1]
    total = 2 ** npts
    ok_all = True
    worst = (10 ** 9, None)
    step = 2 ** min(chunk_bits, npts)
    for start in range(1, total, step):
        idx = np.arange(start, min(start + step, total), dtype=np.int64)
        X = ((idx[:, None] >> np.arange(npts)[None, :]) & 1).astype(np.int16)
        cnt = -np.sort(-(X @ M), axis=1)
        I = np.cumsum(cnt, axis=1).astype(np.int64)
        m = X.sum(axis=1).astype(np.int64)
        R = rhs_table(p, m, nl)
        margin = R - I[:, :, None]
        ok_all &= bool(np.all(margin >= 0))
        k = np.unravel_index(np.argmin(margin), margin.shape)
        if margin[k] < worst[0]:
            worst = (int(margin[k]), (int(m[k[0]]), int(k[1]) + 1, int(k[2]) + 1, int(I[k[0], k[1]])))
    return ok_all, worst


def margin_of(m, cnt, p):
    I = np.cumsum(cnt).astype(np.int64)
    R = rhs_table(p, np.array([m], dtype=np.int64), len(cnt))[0]
    mg = R - I[:, None]
    k = np.unravel_index(np.argmin(mg), mg.shape)
    return int(mg[k]), (m, int(k[0]) + 1, int(k[1]) + 1, int(I[k[0]]))


def hill_climb(p, M, rng, iters):
    npts = p * p
    Mi = M.astype(np.int64)
    x = np.array([1 if rng.random() < 0.3 else 0 for _ in range(npts)], dtype=np.int64)
    x[0] = 1

    def score(x):
        m = int(x.sum())
        if m == 0:
            return 10 ** 9, None
        return margin_of(m, np.sort(Mi @ x)[::-1], p)

    cur = score(x)
    best = cur
    for _ in range(iters):
        y = x.copy()
        for _ in range(rng.choice([1, 1, 2, 3])):
            y[rng.randrange(npts)] ^= 1
        s = score(y)
        if s[0] <= cur[0] or rng.random() < 0.01:
            x, cur = y, s
            if s[0] < best[0]:
                best = s
    return best


def main():
    rng = random.Random(SEED)
    all_ok = True
    print("Part A: all point sets, all n, all 1 <= d < p; margin = m(e+1) + d(d-1) + n - I_top(n)")
    for p in (2, 3, 5):
        ok, worst = exhaustive(p)
        all_ok &= ok
        print(f"  p={p}: holds for all (P, L, d): {ok}; min margin {worst[0]} at (m, n, d, I) = {worst[1]}")
        sys.stdout.flush()
    print("Part B: structured/random sets and hill climbing on the margin")
    for p in (7, 11, 13):
        M = lines_masks(p)
        worst = (10 ** 9, None)
        for name, P in structured_sets(p, rng):
            m, cnt = profile(P, M, p)
            mg, where = margin_of(m, cnt, p)
            if mg < worst[0]:
                worst = (mg, (name,) + where)
        hc = hill_climb(p, M, rng, 2000)
        ok = worst[0] >= 0 and hc[0] >= 0
        all_ok &= ok
        print(f"  p={p}: holds: {ok}; min margin structured {worst[0]} at {worst[1]}; hill-climb min margin {hc[0]} at {hc[1]}")
        sys.stdout.flush()
    print("ALL CHECKS PASSED" if all_ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
