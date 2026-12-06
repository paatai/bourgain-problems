#!/usr/bin/env python3
"""
Numerical sanity checks (NUMERICAL, not proof) of the geometric lemmas used in ALT.md.

For A in SL_2(Z) with N/2 <= ||A||_F < N:
  mu(A) = min over primitive x of max(|x|, |Ax|), attained at x_A; w_A = A x_A.
  (G1) row direction of A within C1 * |w|/(N|x|) of the line R*Jx;
       column direction of A within C1 * |x|/(N|w|) of the line R*w.
  (G2) number of points of S_N in one BK slab (KAK angle windows c/N, radial window c)
       is <= C2 * N / mu^2 + 1, and the slab's points are collinear.
  (G3) in the layer P_{X,W} (|x_A| in [X,2X), |w_A| in [W,2W)), a (u,v)-box of side 1/K with
       K = max(X,W)^2 meets at most O(1) distinct lines l(x_A, w_A).
Usage: python3 geomcheck.py N
"""
import sys, math
from math import gcd
import numpy as np
from collections import defaultdict

def egcd(a, b):
    if b == 0:
        return (1 if a >= 0 else -1, 0, abs(a))
    x, y, g = egcd(b, a % b)
    return (y, x - (a // b) * y, g)

def enum_shell(N):
    out = []
    L = N - 1
    for a in range(-L, L + 1):
        for b in range(-L, L + 1):
            if a * a + b * b >= N * N or gcd(a, b) != 1:
                continue
            x, y, _ = egcd(a, b)
            d0, c0 = x, -y  # a d0 - b c0 = 1
            n2 = a * a + b * b
            ts = -(c0 * a + d0 * b) / n2
            rad = math.sqrt(N * N / n2) + 2
            for t in range(int(math.floor(ts - rad)), int(math.ceil(ts + rad)) + 1):
                c, d = c0 + t * a, d0 + t * b
                f2 = a * a + b * b + c * c + d * d
                if N * N / 4 <= f2 < N * N:
                    out.append((a, b, c, d))
    return out

def mu_and_x(A):
    a, b, c, d = A
    # Q(x) = |x|^2 + |Ax|^2 ; Gram matrix
    q11 = 1 + a * a + c * c
    q12 = a * b + c * d
    q22 = 1 + b * b + d * d
    # Gauss reduction of basis (e1, e2) w.r.t. Q
    def Q(v):
        return q11 * v[0] * v[0] + 2 * q12 * v[0] * v[1] + q22 * v[1] * v[1]
    def B(u, v):
        return q11 * u[0] * v[0] + q12 * (u[0] * v[1] + u[1] * v[0]) + q22 * u[1] * v[1]
    u, v = (1, 0), (0, 1)
    if Q(u) > Q(v):
        u, v = v, u
    while True:
        m = round(B(u, v) / Q(u))
        v = (v[0] - m * u[0], v[1] - m * u[1])
        if Q(v) >= Q(u):
            break
        u, v = v, u
    lam = Q(u)
    best = None
    R = 3
    for i in range(-R, R + 1):
        for j in range(-R, R + 1):
            x = (i * u[0] + j * v[0], i * u[1] + j * v[1])
            if x == (0, 0) or gcd(x[0], x[1]) != 1:
                continue
            if Q(x) > 2 * lam + 1:
                continue
            Ax = (a * x[0] + b * x[1], c * x[0] + d * x[1])
            m2 = max(x[0] ** 2 + x[1] ** 2, Ax[0] ** 2 + Ax[1] ** 2)
            if best is None or m2 < best[0]:
                best = (m2, x, Ax)
    return best

def angle_between_lines(p, q):
    # angle in [0, pi/2] between lines R p and R q
    cr = abs(p[0] * q[1] - p[1] * q[0])
    dt = abs(p[0] * q[0] + p[1] * q[1])
    return math.atan2(cr, dt)

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    S = enum_shell(N)
    print(f"N={N} shell_size={len(S)}")
    mats = np.array(S, dtype=float).reshape(-1, 2, 2)
    U, sig, Vt = np.linalg.svd(mats)
    col = U[:, :, 0]   # dominant left singular vector (column direction)
    row = Vt[:, 0, :]  # dominant right singular vector (row direction)
    sig1 = sig[:, 0]
    g1max = 0.0; g1cmax = 0.0
    info = []
    for i, A in enumerate(S):
        m2, x, w = mu_and_x(A)
        nx, nw = math.hypot(*x), math.hypot(*w)
        Jx = (-x[1], x[0])
        ar = angle_between_lines(row[i], Jx)
        ac = angle_between_lines(col[i], w)
        r1 = ar / (nw / (N * nx)); r2 = ac / (nx / (N * nw))
        g1max = max(g1max, r1); g1cmax = max(g1cmax, r2)
        info.append((x, w, nx, nw, math.sqrt(m2)))
    print(f"(G1) max angle(row,Jx)/(|w|/(N|x|)) = {g1max:.3f} ; max angle(col,w)/(|x|/(N|w|)) = {g1cmax:.3f}")
    mus = np.array([t[4] for t in info])
    print(f"(G3') max mu/sqrt(N) = {mus.max()/math.sqrt(N):.3f}")
    # KAK angles: u from column direction (cos u, -sin u), v from row direction (cos v, sin v);
    # fix the sign ambiguity so that A ~ sigma1 * col * row^T
    u_ang = np.arctan2(-col[:, 1], col[:, 0])
    v_ang = np.arctan2(row[:, 1], row[:, 0])
    tt = np.log(sig1)
    # (G2) slabs: windows c/N in u and v, c in t
    for c in (0.05, 0.1, 0.2):
        slabs = defaultdict(list)
        for i in range(len(S)):
            key = (int(math.floor(u_ang[i] * N / c)), int(math.floor(v_ang[i] * N / c)), int(math.floor(tt[i] / c)))
            slabs[key].append(i)
        worst = 0.0; noncol = 0; maxocc = 0
        for key, idx in slabs.items():
            k = len(idx)
            maxocc = max(maxocc, k)
            if k >= 2:
                A0 = np.array(S[idx[0]], dtype=np.int64)
                for j in idx[1:]:
                    D = np.array(S[j], dtype=np.int64) - A0
                    if D[0] * D[3] - D[1] * D[2] != 0:
                        noncol += 1
                mu_min = min(info[j][4] for j in idx)
                worst = max(worst, (k - 1) / (N / mu_min ** 2))
        print(f"(G2) c={c}: slabs={len(slabs)} max_occ={maxocc} noncollinear_pairs={noncol} max (occ-1)/(N/mu^2) = {worst:.3f}")
    # (G3) sector isolation per layer
    layers = defaultdict(list)
    for i, (x, w, nx, nw, mu) in enumerate(info):
        X = 2 ** int(math.floor(math.log2(nx))); W = 2 ** int(math.floor(math.log2(nw)))
        layers[(X, W)].append(i)
    worst_lines = 0
    rep = []
    for (X, W), idx in sorted(layers.items()):
        K = max(X, W) ** 2
        boxes = defaultdict(set)
        for i in idx:
            x, w = info[i][0], info[i][1]
            key = (int(math.floor(u_ang[i] * K)), int(math.floor(v_ang[i] * K)))
            # normalise line label up to (x,w) ~ (-x,-w)
            lab = (x, w) if (x[0] > 0 or (x[0] == 0 and x[1] > 0)) else ((-x[0], -x[1]), (-w[0], -w[1]))
            boxes[key].add(lab)
        ml = max(len(s) for s in boxes.values())
        small = 4 * X * 4 * W * 16 <= N  # XW << N regime where (G3) is claimed
        if small:
            worst_lines = max(worst_lines, ml)
        rep.append(f"({X},{W}){'*' if small else ''}:n={len(idx)},maxlines/box={ml}")
    print("(G3) layers (* = 256XW<=N):", " ".join(rep))
    print(f"(G3) max distinct lines in one 1/K-box over starred layers = {worst_lines}")

if __name__ == "__main__":
    main()
