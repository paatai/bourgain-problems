"""Validation of the numerical core (NUMERICAL). Run: python3 test_core.py"""
import itertools
import math
import sys
import time

import numpy as np
import scipy.sparse as sp
from scipy.sparse.csgraph import maximum_flow

import mpnt

rng = np.random.default_rng(1)


def lam_full_bruteforce(n):
    N = 1 << n
    lam = np.zeros(N)
    isp = np.ones(N, dtype=bool)
    isp[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if isp[i]:
            isp[i * i::i] = False
    for p in np.nonzero(isp)[0]:
        q = int(p)
        while q < N:
            lam[q] = math.log(p)
            q *= int(p)
    return lam


def check_sieve():
    print("sieve: pi(2^k) vs OEIS A007053")
    for k in range(2, 29):
        t = time.time()
        LD = mpnt.LambdaData(k)
        ok = LD.pi == mpnt.PI_2K[k]
        if k >= 16:
            print(f"  k={k:2d} pi={LD.pi:10d} ok={ok}  psi/2^k={LD.psi / 2 ** k:.6f}  ({time.time() - t:.2f}s)")
        assert ok, (k, LD.pi)


def full_cube_shadows(n, lam):
    N = 1 << n
    idx = np.arange(N)
    D = np.zeros(N)
    U = np.zeros(N)
    for j in range(n):
        b = 1 << j
        z = ((idx >> j) & 1) == 0
        D[z] += lam[idx[z] + b]
        U[~z] += lam[idx[~z] - b]
    return D, U


def random_monotone(n, kind):
    d = n - 1
    M = 1 << d
    if kind == "dnf":
        g = np.zeros(M, dtype=np.uint8)
        for _ in range(rng.integers(1, 12)):
            g[rng.integers(0, M)] = 1
        return mpnt.upclose(n, g)
    if kind == "thr":
        w = rng.random(d)
        return mpnt.wthresh(n, w, rng.random() * w.sum())
    if kind == "mixed":
        g = (rng.random(M) < 0.02).astype(np.uint8)
        return mpnt.upclose(n, g)


def check_stats():
    print("stats: C prime pass vs brute force on the full cube")
    for n in [8, 10, 12, 14]:
        lam = lam_full_bruteforce(n)
        N = 1 << n
        idx = np.arange(N)
        wt = np.array([bin(i).count("1") for i in range(N)])
        D, U = full_cube_shadows(n, lam)
        LD = mpnt.LambdaData(n)
        # dense odd Lambda agrees
        assert np.allclose(LD.dense_odd(), lam[1::2])
        for kind in ["dnf", "thr", "mixed"] * 3:
            g = random_monotone(n, kind)
            F = np.zeros(N)
            F[1::2] = g
            st = mpnt.stats(LD, g)
            mu = F.mean()
            fhat1 = sum(np.mean(F * (1 - 2 * ((idx >> j) & 1))) for j in range(1, n))
            # total influence on the full cube
            I = 0.0
            for j in range(n):
                I += np.mean(F != F[idx ^ (1 << j)])
            ref = dict(mu=mu, sumLf=(lam * F).sum(), DL=np.mean(D * F), UL=np.mean(U * F),
                       S1_rhs=np.mean(lam * wt * F), S2_rhs=np.mean(lam * (n - wt) * F), s1hat=fhat1, I=I)
            for key, val in ref.items():
                assert abs(st[key] - val) < 1e-9 * max(1, abs(val)), (n, kind, key, st[key], val)
            assert st["S1_ok"] and st["S2_ok"]
        print(f"  n={n}: ok")


def brute_max_upset(d, w):
    M = 1 << d
    best = 0
    # enumerate up-sets via antichains: brute over all subsets for d <= 4
    for mask in range(1 << M):
        S = [v for v in range(M) if mask >> v & 1]
        ok = all((mask >> (v | (1 << b))) & 1 for v in S for b in range(d))
        if ok:
            best = max(best, sum(int(w[v]) for v in S))
    return best


def scipy_max_closure(d, w):
    M = 1 << d
    s, t = M, M + 1
    big = int(np.abs(w).sum()) + 1
    rows, cols, caps = [], [], []
    for v in range(M):
        if w[v] > 0:
            rows.append(s); cols.append(v); caps.append(int(w[v]))
        elif w[v] < 0:
            rows.append(v); cols.append(t); caps.append(int(-w[v]))
        for b in range(d):
            if not (v >> b) & 1:
                rows.append(v); cols.append(v | (1 << b)); caps.append(big)
    G = sp.csr_matrix((np.array(caps, dtype=np.int64), (rows, cols)), shape=(M + 2, M + 2))
    G.sum_duplicates()
    res = maximum_flow(G.astype(np.int32) if big < 2 ** 31 else G, s, t)
    return int(w[w > 0].sum()) - int(res.flow_value)


def check_closure():
    print("closure: exhaustive (d<=4) and scipy max-flow (d<=12)")
    for d in range(1, 5):
        for _ in range(30):
            w = rng.integers(-20, 21, size=1 << d).astype(np.int64)
            val, U, info = mpnt.closure(d, w)
            assert val == brute_max_upset(d, w), (d, w)
    print("  exhaustive ok")
    for d in [6, 8, 10, 12]:
        for trial in range(4):
            if trial % 2 == 0:
                w = rng.integers(-1000, 1000, size=1 << d).astype(np.int64)
            else:  # prime-like: rare large positives, many small negatives
                w = np.where(rng.random(1 << d) < 0.15, 13000, -2000).astype(np.int64)
            val, U, info = mpnt.closure(d, w)
            ref = scipy_max_closure(d, w)
            assert val == ref, (d, val, ref)
    print("  scipy ok")


if __name__ == "__main__":
    check_sieve()
    check_stats()
    check_closure()
    print("ALL OK")
