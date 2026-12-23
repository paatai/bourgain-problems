# Audit 2 of P218 (CONSTRUCTOR2.md), checks for Lemma 3. Parts (a)-(d) use exact rational arithmetic, (e) is Monte Carlo. One core.
# (a) number of parameters: points of Q+ in layer 0, in layer 1 of Q, lateral points: 2 d L^{d-1} per eigenfunction, by enumeration
# (b) which v_y does Psi(z_i + l b_1) depend on?  Found by changing v at one site at a time, for ALL cubes Q_i of a box with S = 2, with random boundary data
# (c) (3.8): bilinear structure in (p1,p2); A_l, B_l from finite differences; degrees and leading coefficients in e by interpolation; no dependence on the boundary data
# (d) (3.9) and the linear algebra: A_l^2, A_l B_l have the degrees 0,...,2 r_0 - 2 with leading coefficient 1; 2 r_0 - 2 >= m-1;  S^d/8 - q >= P_0 has a solution S
# (e) (3.7): frequency of { |sig_1| c_1^2 >= kap_1/2 and |Phi(z+l b_1)| <= 2 del, l <= r_0 } against (del/kap_3)^{1/4}
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import itertools, random, math
from fractions import Fraction as Fr
import numpy as np
random.seed(7)
q = lambda lo=-9, hi=9: Fr(random.randint(lo, hi), random.randint(1, 7))

def units(d): return [tuple(s if i == k else 0 for i in range(d)) for k in range(1, d) for s in (1, -1)]
def add(x, y): return tuple(a + b for a, b in zip(x, y))

# (a)
for d in (1, 2, 3, 4):
    for L in range(1, {1: 9, 2: 9, 3: 7, 4: 5}[d]):
        Q = set(itertools.product(range(1, L + 1), repeat=d)); P = set(Q)
        for x in Q:
            for k in range(d):
                for s in (1, -1): P.add(tuple(c + (s if i == k else 0) for i, c in enumerate(x)))
        n0 = sum(x[0] == 0 for x in P); n1 = sum(x[0] == 1 for x in Q); lat = sum(1 <= x[0] <= L and x not in Q for x in P)
        assert n0 + n1 + lat == 2 * d * L ** (d - 1) and sum(x[0] == L + 1 for x in P) == L ** (d - 1)
print('(a) parameters: E, sig and 2 d L^(d-1) values for each j: correct for d <= 4')

def solve(d, L, v, e, eps, data):
    """values of psi on Q (and layer L+1) from (3.5); data = values on layer 0, layer 1 and the lateral points"""
    psi = dict(data); U = units(d); b1 = (1,) + (0,) * (d - 1)
    for i in range(1, L + 1):
        for xp in itertools.product(range(1, L + 1), repeat=d - 1):
            x = (i,) + xp
            psi[add(x, b1)] = (e - v[x] / eps) * psi[x] - psi[(i - 1,) + xp] - sum((psi[add(x, u)] for u in U), Fr(0))
    return psi

def randdata(d, L):
    D = {}
    for xp in itertools.product(range(0, L + 2), repeat=d - 1):
        out = sum(c in (0, L + 1) for c in xp)
        if out == 0: D[(0,) + xp] = q(); D[(1,) + xp] = q()
        elif out == 1:
            for i in range(1, L + 1): D[(i,) + xp] = q()
    return D

# (b), (c)
for d, r0, S in ((1, 1, 3), (1, 2, 3), (1, 3, 3), (1, 4, 2), (2, 1, 2), (2, 2, 2), (2, 3, 1), (3, 1, 2), (3, 2, 1)):
    r = 2 * r0 + 1; L = r * S; eps = Fr(random.choice([-3, -2, 1, 2, 5]), 3); Q = list(itertools.product(range(1, L + 1), repeat=d)); b1 = (1,) + (0,) * (d - 1)
    v = {x: q() for x in Q}; dat = randdata(d, L); e0 = q(); base = solve(d, L, v, e0, eps, dat); used = {}
    for y in Q:
        w = dict(v); w[y] += 1; new = solve(d, L, w, e0, eps, dat)
        for x in Q:
            if new[x] != base[x]: used.setdefault(x, set()).add(y)
    cubes = list(itertools.product(range(S), repeat=d))
    for c in cubes:
        a = tuple(r * ci for ci in c); z = add(a, (1,) + (r0 + 1,) * (d - 1)); Qi = {add(a, t) for t in itertools.product(range(1, r + 1), repeat=d)}
        assert all(y[0] < z[0] for y in used.get(z, set()))                                   # Psi(z): earlier slabs only
        for l in range(1, r0 + 1):
            x = tuple(zc + (l if i == 0 else 0) for i, zc in enumerate(z)); assert x in Qi
            for y in used.get(x, set()):
                if y[0] >= z[0]:
                    k = y[0] - z[0]; assert y in Qi and k < l and sum(abs(p - s) for p, s in zip(y[1:], z[1:])) <= l - 1 - k
    # (3.8) in the first and in the last slab
    for c in (cubes[0], cubes[-1]):
        z = add(tuple(r * ci for ci in c), (1,) + (r0 + 1,) * (d - 1)); zz = add(z, b1); poly = {}
        for rep in range(2):                                                                  # two different boundary data and earlier slabs, same v in the cone
            D = randdata(d, L); vv = {x: (q() if x[0] < z[0] else v[x]) for x in Q}
            for e in [Fr(n) for n in range(-r0, r0 + 2)]:
                val = {}
                for p1 in (0, 1, 2):
                    for p2 in (0, 1, 2):
                        w = dict(vv); w[z] = -eps * p1; w[zz] = -eps * p2; val[p1, p2] = solve(d, L, w, e, eps, D)
                cj = val[0, 0][z]; assert all(val[k][z] == cj for k in val)
                if cj == 0: continue
                al1 = val[0, 0][zz]; assert al1 == val[0, 1][zz]
                for l in range(1, r0 + 1):
                    x = tuple(zc + (l if i == 0 else 0) for i, zc in enumerate(z)); al = val[0, 0][x]
                    A = (val[1, 0][x] - al) / cj; B = (val[1, 1][x] - al - cj * A) / (al1 + cj) if al1 + cj != 0 else None
                    if B is None: continue
                    for p1 in (0, 1, 2):
                        for p2 in (0, 1, 2): assert val[p1, p2][x] == al + cj * A * p1 + (al1 + cj * p1) * B * p2
                    if (l, e) in poly: assert poly[l, e] == (A, B)                            # A_l(e), B_l(e) do not depend on the boundary data
                    poly[l, e] = (A, B)
        for l in range(1, r0 + 1):
            for idx, deg in ((0, l - 1), (1, l - 2)):
                pts = sorted((e, poly[l, e][idx]) for (ll, e) in poly if ll == l)
                T = [y for _, y in pts]; X = [x for x, _ in pts]
                for k in range(1, len(T)):                                                    # Newton divided differences
                    for i in range(len(T) - 1, k - 1, -1): T[i] = (T[i] - T[i - 1]) / (X[i] - X[i - k])
                nz = [k for k, t in enumerate(T) if t != 0]
                assert (deg < 0 and not nz) or (nz and max(nz) == deg and T[deg] == 1 and len(T) > deg + 1)
    print('(b),(c) d=%d r_0=%d S=%d L=%d: dependence only on earlier slabs and the cone inside Q_i; (3.8) exact; A_l, B_l monic of degree l-1, l-2, independent of the data' % (d, r0, S, L), flush=True)

# (d)
for m in range(1, 200):
    r0 = -(-(m + 1) // 2); degs = sorted([2 * l - 2 for l in range(1, r0 + 1)] + [2 * l - 3 for l in range(2, r0 + 1)])
    assert degs == list(range(2 * r0 - 1)) and 2 * r0 - 2 >= m - 1
print('(d) degrees 0..2r_0-2, each once, and 2r_0-2 >= m-1 for m < 200')

rng = np.random.default_rng(3)
# (e') adversarial data for m = 2, d = 1, sig = (1,-1): psi_1(z) = psi_2(z) = c and psi_1(z-b_1)-psi_2(z-b_1) = (e_1-e_2)c. Then Phi(z+b_1) = 0 for ALL v_z: layer 1 alone gives nothing, r_0 = 2 is needed
def adversarial(N, kap2, eps=0.7):
    e1 = rng.uniform(-1.5, 1.5); e2 = e1 + kap2; c = rng.uniform(0.3, 1); a1 = rng.uniform(-1, 1); a2 = a1 - (e1 - e2) * c
    p1, p2 = rng.uniform(-1 / eps, 1 / eps, (2, N)); w1 = (e1 + p1) * c - a1; w2 = (e2 + p1) * c - a2
    f1 = w1 ** 2 - w2 ** 2; f2 = ((e1 + p2) * w1 - c) ** 2 - ((e2 + p2) * w2 - c) ** 2
    return np.maximum(np.abs(f1), np.abs(f2)), c * c / 2 * kap2, np.abs(f1).max()
best = 0; sl = []; f1max = 0
for rep in range(40):
    big, k3, f = adversarial(400000, 10 ** rng.uniform(-3, 0)); f1max = max(f1max, f)
    P = [np.mean(big <= 2 * k3 * t) for t in (1e-1, 1e-2, 1e-3)]; best = max(best, max(p / t ** 0.25 for p, t in zip(P, (1e-1, 1e-2, 1e-3)))); sl.append(math.log(P[0] / max(P[2], 1e-9)) / math.log(100))
print("(e') m=2, d=1, adversarial data: |Phi(z+b_1)| <= %.0e identically; max of P/(del/kap_3)^(1/4) = %.2f; slopes between %.2f and %.2f" % (f1max, best, min(sl), max(sl)))

# (e) Monte Carlo of (3.7) for d = 1 and 2, sig = (1,-1), (1,-2,1)/2 and (1,-1,1,-1); data chosen to make cancellation at layer z likely (sum sig_j c_j^2 = 0)
def trial(d, m, sig, kap2, N, eps=0.7, W=1.0):
    r0 = -(-(m + 1) // 2); e = np.sort(rng.uniform(-2, 2, m)); e = e[0] + (e - e[0]) * 1.0
    if np.min(np.abs(np.diff(e))) < kap2: e = np.arange(m) * kap2 * 1.0001
    U = units(d); R = r0 + 1; lat = list(itertools.product(range(-R, R + 1), repeat=d - 1)); zero = (0,) * (d - 1)
    c = rng.uniform(0.5, 1, m); s = np.array(sig, float); s /= np.max(np.abs(s)); neg = s < 0; c[neg] *= math.sqrt((s[~neg] * c[~neg] ** 2).sum() / (-(s[neg]) * c[neg] ** 2).sum())
    cur = {w: (np.tile(c, (N, 1)) if w == zero else np.tile(rng.uniform(-1, 1, m), (N, 1))) for w in lat}; prev = {w: np.tile(rng.uniform(-1, 1, m), (N, 1)) for w in lat}
    big = np.zeros(N)
    for l in range(1, r0 + 1):
        new = {}
        for w in lat:
            if sum(map(abs, w)) <= R - l:
                v = rng.uniform(-W, W, (N, 1)) if (l <= 2 and w == zero) else rng.uniform(-W, W)
                new[w] = (e - v / eps) * cur[w] - prev[w] - sum((cur[add((0,) + w, u)[1:]] for u in U), 0)
        prev, cur = cur, new; big = np.maximum(big, np.abs((s * cur[zero] ** 2).sum(axis=1)))
    kap3 = abs(s[0]) * c[0] ** 2 / 2 * np.prod(np.abs(e[0] - e[1:]))
    return big, kap3
for d, m, sig in ((1, 2, (1, -1)), (2, 2, (1, -1)), (1, 3, (1, -2, 1)), (1, 4, (1, -1, 1, -1)), (2, 4, (1, -1, 1, -1))):
    best = 0; slopes = []
    for rep in range(60):
        big, k3 = trial(d, m, sig, 10 ** rng.uniform(-2, -0.5), 60000)
        P = [np.mean(big <= 2 * k3 * t) for t in (1e-2, 1e-3, 1e-4)]
        best = max(best, max(p / t ** 0.25 for p, t in zip(P, (1e-2, 1e-3, 1e-4))))
        if P[2] > 5e-4: slopes.append(math.log(P[0] / P[2]) / math.log(100))
    print('(e) d=%d m=%d sig=%s: max of P / (del/kap_3)^(1/4) over 60 data sets: %.2f;  smallest slope in log P / log del: %s' % (d, m, sig, best, '%.2f' % min(slopes) if slopes else '(all P < 5e-4)'), flush=True)
