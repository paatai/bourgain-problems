#!/usr/bin/env python3
"""AUDIT2, check 3: M = 2 colours, depth D = 4, n = 31 vectors (2^31 points, 2^31 sign patterns), exactly.

  (a) the oracle is validated against plain enumeration on the 7-vertex tree;
  (b) exact Rademacher averages of many non-symmetric integer coefficient vectors, compared with
      sum_w |l_w| P(G_w = 1) (exact fractions);
  (c) an adversarial search: the minimum of F(l)/|l|_1 over ALL real l by Kelley's cutting planes (F is convex and
      depends only on |l_w|), then re-evaluated exactly at a rational point.
"""
import ctypes
import itertools
import os
import random
import subprocess
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
SO = "/tmp/audit2_oracle.so"
subprocess.check_call(["g++", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", "-std=c++17",
                       os.path.join(HERE, "oracle.cpp"), "-o", SO])
lib = ctypes.CDLL(SO)
lib.exact_sum.restype = ctypes.c_longlong
lib.exact_sum.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_longlong)]
lib.real_avg.restype = ctypes.c_double
lib.real_avg.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double)]


def F_exact(D, B, l):
    n = 2 ** (D + 1) - 1
    arr = (ctypes.c_longlong * n)(*[int(v) for v in l])
    return Fr(lib.exact_sum(D, B, arr), 2 ** n)


def F_real(D, B, l):
    n = 2 ** (D + 1) - 1
    arr = (ctypes.c_double * n)(*map(float, l))
    g = (ctypes.c_double * n)()
    v = lib.real_avg(D, B, arr, g)
    return v, np.array(g)


def gate_probs(D, B):
    """P(G_v = 1) in heap order, by exact propagation of the law of S along the path to v."""
    n = 2 ** (D + 1) - 1
    law = {0: {(0, 0): Fr(1)}}
    P = [None] * n
    for v in range(n):
        d = law[v]
        P[v] = sum((p for (a, b), p in d.items() if a * a + b * b < B * B), Fr(0))
        for j in (0, 1):
            c = 2 * v + 1 + j
            if c < n:
                e = {}
                for (a, b), p in d.items():
                    if a * a + b * b < B * B:
                        for s in (1, -1):
                            t = (a + s, b) if j == 0 else (a, b + s)
                            e[t] = e.get(t, Fr(0)) + p / 2
                    else:
                        e[(a, b)] = e.get((a, b), Fr(0)) + p
                law[c] = e
    return P


def brute(D, B, l):
    """Plain enumeration for the 7-vertex tree, independent of the dynamic program."""
    n = 2 ** (D + 1) - 1
    pts = set()
    for eps in itertools.product((1, -1), repeat=n):
        S = {0: (0, 0)}
        x = [0] * n
        for v in range(n):
            a, b = S[v]
            x[v] = eps[v] if a * a + b * b < B * B else 0
            if 2 * v + 2 < n:
                S[2 * v + 1] = (a + x[v], b)
                S[2 * v + 2] = (a, b + x[v])
        pts.add(tuple(x))
    tot = 0
    for r in itertools.product((1, -1), repeat=n):
        tot += max(abs(sum(a * b * c for a, b, c in zip(l, r, p))) for p in pts)
    return Fr(tot, 2 ** n)


def main():
    out = []

    def log(s):
        print(s, flush=True)
        out.append(s)

    rng = random.Random(7)
    for B in (2, 3):
        for _ in range(6):
            l = [rng.randint(-9, 9) for _ in range(7)]
            assert F_exact(2, B, l) == brute(2, B, l), (B, l)
    log("(a) oracle = plain enumeration on 12 random instances of the 7-vertex tree")

    D = 4
    n = 31
    for B in (2, 3):
        P = gate_probs(D, B)
        log(f"== M=2 D=4 B={B}, n=31: min P(G_w=1) = {min(P)} = {float(min(P)):.4f}, sum P = {sum(P)};"
            f" 1-D/B^2 = {1 - Fr(D, B*B)}; h+1 = 3, flat bound B/(h+1) = {Fr(B, 3)}")
        fam = [[1] * n]
        for _ in range(12):
            fam.append([rng.randint(-20, 20) for _ in range(n)])
            fam.append([rng.choice((-1, 1)) * int(1.5 ** rng.randint(0, 16)) for _ in range(n)])
            fam.append([rng.choice((0, 0, 0, 0, 3, -1, 7)) for _ in range(n)])
        # coefficients that live on one root-to-leaf path, on one level, on one half
        for _ in range(8):
            v = rng.randrange(15, 31)
            l = [0] * n
            while True:
                l[v] = rng.randint(1, 12) * rng.choice((1, -1))
                if v == 0:
                    break
                v = (v - 1) // 2
            fam.append(l)
        fam.append([0] * 15 + [rng.randint(1, 9) for _ in range(16)])
        worst = (Fr(2), None)
        for l in fam:
            l1 = sum(map(abs, l))
            if not l1:
                continue
            f = F_exact(D, B, l)
            mid = sum((abs(a) * p for a, p in zip(l, P)), Fr(0))
            assert f >= mid >= (1 - Fr(D, B * B)) * l1
            worst = min(worst, (f / l1, l), key=lambda t: t[0])
        log(f"   (b) {len(fam)} vectors: F(l) >= sum |l_w| P(G_w=1) >= (1-D/B^2)|l|_1 always;"
            f" smallest ratio {float(worst[0]):.4f} at {worst[1]}")
        # (c) cutting planes: minimise t subject to t >= <g_k, l> for the subgradients g_k found so far
        cuts = []
        x = np.full(n, 1.0 / n)
        ub, xbest, lb = 9.0, None, -9.0
        for it in range(400):
            v, g = F_real(D, B, x)
            cuts.append(g)
            if v < ub:
                ub, xbest = v, x.copy()
            A = np.hstack([np.array(cuts), -np.ones((len(cuts), 1))])
            res = linprog(np.r_[np.zeros(n), 1.0], A_ub=A, b_ub=np.zeros(len(cuts)),
                          A_eq=np.r_[np.ones(n), 0.0].reshape(1, -1), b_eq=[1.0],
                          bounds=[(0, None)] * n + [(None, None)], method="highs")
            lb = res.fun
            if ub - lb < 1e-7:
                break
            x = np.clip(res.x[:n], 0, None)
            if it % 2:  # damping: move from the incumbent
                x = 0.5 * x + 0.5 * xbest
            x /= x.sum()
        q = [int(round(v * 10 ** 6)) for v in xbest]
        exact = F_exact(D, B, q) / sum(q)
        # exact certificate for the lower bound: a convex combination of cuts with all coordinates >= lb - tiny.
        log(f"   (c) minimum over all real l (cutting planes, {it+1} steps): {lb:.7f} <= gamma* <= {ub:.7f};"
            f" exact value at the rounded optimum {float(exact):.7f}")
        log("       optimiser (times 1000, heap order): " + str([round(1000 * v) for v in xbest]))
        assert lb >= float(min(P)) - 1e-9 and lb >= 1 - D / B ** 2 - 1e-9
        log(f"       claim (a) would need a value below {float(1 - Fr(D, B*B)):.4f} to fail: not violated")
    open(os.path.join(HERE, "a3_tree31.out"), "w").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
