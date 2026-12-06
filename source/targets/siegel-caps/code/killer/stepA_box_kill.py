#!/usr/bin/env python3
"""KILLER items (a)+(b)+(c) combined, on the actual cap box.

Part 1 (exact Step A on occurring Gram matrices): read 'T a2 a3 a4 G23 G24 G34 orb' lines produced by
  DUMP=1 ./gramdump 5 lam, aggregate A(I_5,L') = sum of orb, and compare with
  B_A(L') = g_1(M_A) g^(A)(L') for the three flags A in {123,124,134} (Step A claims A(I_5,L') <~ lam^eps B_A
  for EVERY A); and with the flag bound of BD Prop 'divisorcasefived'.
Part 2 (the candidate's majorant on the full box): W(lam) = sum over all integer L' in the cap box
  (y-Gram positive definite, |y_i|^2 <= smax, |y_i-y_j|^2 <= smax) of  min over OFF-plane flags A of
  g_1(M_A) g^(A)(L').  Steps A-E claim  sum A(I_5,L') <~ lam^eps W(lam)  and  W(lam) <~ lam^{3/2+eps}.
  Also W123(lam) = sum over L' off the plane of flag 123 of g_1 g^(123) (core lemma + Step D for one flag).
"""
import sys, math, itertools
from collections import defaultdict
import numpy as np
from sympy import factorint

def gram_from(lam, a2, a3, a4, g23, g24, g34):
    return [[lam, -a2, -a3, -a4], [-a2, 2*a2, g23, g24], [-a3, g23, 2*a3, g34], [-a4, g24, g34, 2*a4]]

def det3(m):
    return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])
            + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))

def det4(L):
    return sum((-1)**c * L[0][c] * det3([[L[r][k] for k in range(4) if k != c] for r in range(1, 4)]) for c in range(4))

def flag_data(L):
    out = {}
    for A in [(0, 1, 2), (0, 1, 3), (0, 2, 3)]:
        gA = 0
        for B in itertools.combinations(range(4), 3):
            gA = math.gcd(gA, det3([[L[r][c] for c in B] for r in A]))
        g1 = 0
        for r in A:
            for c in A:
                g1 = math.gcd(g1, L[r][c])
        mu = det3([[L[r][c] for c in (1, 2, 3)] for r in A])
        rowg = 0
        for r in A:
            for c in range(4):
                rowg = math.gcd(rowg, L[r][c])
        out[A] = dict(g1=g1, gA=gA, off=(mu != 0), rowg=rowg)
    return out

def ndiv(n):
    d = 1
    for e in factorint(abs(n)).values():
        d *= e + 1
    return d

def part1(lam, fname):
    agg = defaultdict(int)
    for line in open(fname):
        if not line.startswith('T '): continue
        a2, a3, a4, g23, g24, g34, orb = map(int, line.split()[1:])
        agg[(a2, a3, a4, g23, g24, g34)] += orb
    worst = []
    tot = 0; totB = 0
    for key, A in agg.items():
        L = gram_from(lam, *key)
        D = det4(L)
        fd = flag_data(L)
        Bmin = min(v['g1'] * v['gA'] for v in fd.values())
        Boff = min((v['g1'] * v['gA'] for v in fd.values() if v['off']), default=None)
        nd = ndiv(D)
        worst.append((A / Bmin, A / (Bmin * nd ** 3), A, key, D, Bmin, Boff, nd))
        tot += A; totB += Boff
    worst.sort(reverse=True)
    print(f"[part1] lam={lam}: distinct Gram L' = {len(agg)}, sum A = {tot}, sum_occurring Boff = {totB}")
    print("   max A/min_A B_A = %.1f ; max A/(min_A B_A d(det)^3) = %.4f" % (worst[0][0], max(w[1] for w in worst)))
    for w in worst[:6]:
        print("   ratio=%.1f  A=%d  (a2,a3,a4,G23,G24,G34)=%s det=%d  minB=%d  minB_off=%s  d(det)=%d" % (w[0], w[2], w[3], w[4], w[5], w[6], w[7]))
    return agg

def part2(lam, smax):
    """vectorised over (G23,G24,G34) for each (a2,a3,a4)."""
    amax = smax // 2
    g = np.arange(-smax, smax + 1, dtype=np.int64)
    G23, G24, G34 = [t.ravel() for t in np.meshgrid(g, g, g, indexing='ij')]
    W = 0; W123 = 0; Wall = 0; nbox = 0; non = 0
    lam64 = np.int64(lam)
    for a2, a3, a4 in itertools.product(range(1, amax + 1), repeat=3):
        if 2*a2 > smax or 2*a3 > smax or 2*a4 > smax: continue
        ok = (2*a2 + 2*a3 - 2*G23 <= smax) & (2*a2 + 2*a4 - 2*G24 <= smax) & (2*a3 + 2*a4 - 2*G34 <= smax)
        ok &= (G23*G23 < 4*a2*a3) & (G24*G24 < 4*a2*a4) & (G34*G34 < 4*a3*a4)
        dety = (2*a2*(4*a3*a4 - G34*G34) - G23*(G23*2*a4 - G34*G24) + G24*(G23*G34 - 2*a3*G24))
        ok &= dety > 0
        if not ok.any(): continue
        g23, g24, g34 = G23[ok], G24[ok], G34[ok]
        nbox += len(g23)
        a = {2: a2, 3: a3, 4: a4}
        Gm = {(2, 3): g23, (2, 4): g24, (3, 4): g34}
        def G_(i, j):
            if i == j: return np.full(len(g23), 2*a[i], dtype=np.int64)
            return Gm[(min(i, j), max(i, j))]
        costs = []; offs = []
        for (i, j, k) in [(2, 3, 4), (2, 4, 3), (3, 4, 2)]:
            ai, aj, ak = a[i], a[j], a[k]
            Gij = G_(i, j); Gik = G_(i, k); Gjk = G_(j, k)
            # M = [[lam,-ai,-aj],[-ai,2ai,Gij],[-aj,Gij,2aj]], u = (-ak, Gik, Gjk)
            m11 = lam64; m12 = -ai; m13 = -aj; m22 = 2*ai; m23 = Gij; m33 = 2*aj
            c11 = m22*m33 - m23*m23; c12 = -(m12*m33 - m13*m23); c13 = m12*m23 - m13*m22
            c22 = m11*m33 - m13*m13; c23 = -(m11*m23 - m13*m12); c33 = m11*m22 - m12*m12
            detM = m11*c11 + m12*c12 + m13*c13
            u1 = np.full(len(g23), -ak, dtype=np.int64); u2 = Gik; u3 = Gjk
            v1 = c11*u1 + c12*u2 + c13*u3
            v2 = c12*u1 + c22*u2 + c23*u3
            v3 = c13*u1 + c23*u2 + c33*u3
            gA = np.gcd(np.gcd(np.gcd(v1, v2), v3), np.abs(detM))
            g1 = np.gcd(np.gcd(np.int64(math.gcd(lam, math.gcd(ai, aj))), np.abs(Gij)), np.int64(0))
            g1 = np.gcd(np.int64(math.gcd(lam, math.gcd(ai, aj))), np.abs(Gij))
            costs.append(g1 * gA); offs.append(v1 != 0)
        C = np.stack(costs); O = np.stack(offs)
        big = np.iinfo(np.int64).max // 4
        Coff = np.where(O, C, big).min(axis=0)
        bad = Coff == big
        non += int(bad.sum())
        W += int(Coff[~bad].sum())
        W123 += int(C[0][O[0]].sum())
        Wall += int(C.min(axis=0).sum())
    return dict(W=W, W123=W123, Wall=Wall, nbox=nbox, no_offplane_flag=non)

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'part1':
        part1(int(sys.argv[2]), sys.argv[3])
    else:
        for lam in map(int, sys.argv[2:]):
            smax = 0
            while (smax + 1) ** 4 < lam:
                smax += 1
            smax_even = smax - (smax % 2)
            r = part2(lam, smax_even)
            print(f"[part2] lam={lam} smax={smax_even} box={r['nbox']} W={r['W']} W/lam^1.5={r['W']/lam**1.5:.4f} "
                  f"W/box={r['W']/max(1,r['nbox']):.4f} W123/box={r['W123']/max(1,r['nbox']):.4f} Wall/box={r['Wall']/max(1,r['nbox']):.4f} "
                  f"no-offplane-flag={r['no_offplane_flag']}", flush=True)
