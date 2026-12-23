#!/usr/bin/env python3
"""Exact check of what Proposition 2(d) says in degrees 6 and 8, without Maspero's theorem:
the resonant normal form of the cubic equation contains only products |z_n|^2.

[F,G] = sum_n (dF/dxi_n dG/deta_n - dF/deta_n dG/dxi_n).  H4 = N4 + Z4 (non-resonant + resonant), chi = N4/Omega,
Omega = sum xi-modes^2 - sum eta-modes^2.  Lie series:  Z6 = 1/2 Res[N4,chi],
Z8 = Res( 1/2 [[Z4,chi],chi] + 1/3 [[N4,chi],chi] )      (lam = 1; [Z4, chi6] has no resonant part).
All external modes in S; the inner modes are sums a-b+c of external ones, so the computation is finite and exact."""
import sys, itertools
from fractions import Fraction as Fr
from collections import defaultdict
def omega(m): return sum(a * a for a in m[0]) - sum(b * b for b in m[1])
def quartic(S, SS, maxin):
    """monomials xi_a xi_c eta_b eta_d of H4 with modes in SS and at most maxin modes outside S"""
    S = set(S); SSs = set(SS); H = {}
    # choose the external ones first
    def add(a, c, b, d):
        if a + c != b + d: return
        m = (tuple(sorted((a, c))), tuple(sorted((b, d))))
        if m in H: return
        H[m] = Fr((1 if a == c else 2) * (1 if b == d else 2), 2)
    L = list(S)
    for x in L:
        for y in L:
            for z in SS:
                add(x, y, z, x + y - z) if (x + y - z) in SSs else None      # xi: x,y
                add(z, x + y - z, x, y) if (x + y - z) in SSs else None      # eta: x,y
                w = x + z - y                                                # xi: x,z  eta: y,w
                add(x, z, y, w) if w in SSs else None
    if maxin == 1:
        H = {m: v for m, v in H.items() if sum(1 for t in m[0] + m[1] if t not in S) <= 1}
    return H
def bracket(F, G, S, maxin):
    S = set(S)
    byxi, byeta = defaultdict(list), defaultdict(list)
    for m, v in G.items():
        for n in set(m[0]): byxi[n].append((m, v * m[0].count(n)))
        for n in set(m[1]): byeta[n].append((m, v * m[1].count(n)))
    R = defaultdict(Fr)
    def rem(t, n):
        l = list(t); l.remove(n); return l
    for m, v in F.items():
        for n in set(m[0]):
            r0 = rem(m[0], n); c = v * m[0].count(n)
            if sum(1 for t in r0 + list(m[1]) if t not in S) > maxin: continue
            for g, w in byeta[n]:
                x = r0 + list(g[0]); y = list(m[1]) + rem(g[1], n)
                if sum(1 for t in x + y if t not in S) <= maxin: R[(tuple(sorted(x)), tuple(sorted(y)))] += c * w
        for n in set(m[1]):
            r1 = rem(m[1], n); c = v * m[1].count(n)
            if sum(1 for t in list(m[0]) + r1 if t not in S) > maxin: continue
            for g, w in byxi[n]:
                x = list(m[0]) + rem(g[0], n); y = r1 + list(g[1])
                if sum(1 for t in x + y if t not in S) <= maxin: R[(tuple(sorted(x)), tuple(sorted(y)))] -= c * w
    return {m: v for m, v in R.items() if v != 0}
def split(H):
    N = {m: v for m, v in H.items() if omega(m) != 0}
    Z = {m: v for m, v in H.items() if omega(m) == 0}
    assert all(m[0] == m[1] for m in Z)
    return N, Z, {m: v / omega(m) for m, v in N.items()}
def resonant_relations(S, l):
    """number of resonant monomials of degree 2l with modes in S that are not products of |z_n|^2"""
    d = defaultdict(list)
    for t in itertools.combinations_with_replacement(sorted(S), l): d[(sum(t), sum(x * x for x in t))].append(t)
    return sum(len(v) * (len(v) - 1) for v in d.values())
def deg6(S):
    SS = sorted(set(S) | {a - b + c for a in S for b in S for c in S})
    N, Z, chi = split(quartic(S, SS, 1))
    T = bracket(N, chi, S, 0)
    Z6 = {m: v / 2 for m, v in T.items() if omega(m) == 0}
    off = {m: v for m, v in Z6.items() if m[0] != m[1]}
    # closed formula h6 = -1/2 sum_{a != b} I_a^2 I_b/(a-b)^2
    pred = defaultdict(Fr)
    for a in S:
        for b in S:
            if a != b: pred[(tuple(sorted((a, a, b))),) * 2] -= Fr(1, 2 * (a - b) ** 2)
    diag = {m: v for m, v in Z6.items() if m[0] == m[1]}
    ok = all(diag.get(m, 0) == v for m, v in pred.items()) and all(m in pred for m in diag)
    print(f'degree 6: S has {len(S)} modes [{min(S)},{max(S)}]: {resonant_relations(S, 3)} resonant monomials that are not products of actions, {len(off)} of them with a non-zero coefficient; action part = closed formula: {ok}')
def deg8(S):
    SS = sorted(set(S) | {a - b + c for a in S for b in S for c in S})
    N, Z, chi = split(quartic(S, SS, 2))
    T1 = bracket(N, chi, S, 1); T2 = bracket(Z, chi, S, 1)
    A = bracket(T1, chi, S, 0); B = bracket(T2, chi, S, 0)
    Z8 = defaultdict(Fr)
    for m, v in A.items():
        if omega(m) == 0: Z8[m] += v / 3
    for m, v in B.items():
        if omega(m) == 0: Z8[m] += v / 2
    off = {m: v for m, v in Z8.items() if m[0] != m[1] and v != 0}
    nd = sum(1 for m, v in Z8.items() if m[0] == m[1] and v != 0)
    # how large are the single contributions? (to see that the zero is a cancellation)
    ex = [(m, A.get(m, Fr(0)) / 3, B.get(m, Fr(0)) / 2) for m in set(A) | set(B) if omega(m) == 0 and m[0] != m[1] and A.get(m, 0) != 0][:1]
    print(f'degree 8: S={sorted(S)}: {resonant_relations(S, 4)} resonant monomials that are not products of actions, {len(off)} of them with a non-zero coefficient; {nd} non-zero action terms')
    if ex: print('   example of a cancellation:', ex[0][0], 'contributions', ex[0][1], 'and', ex[0][2])
if __name__ == '__main__':
    deg6(range(-6, 7)); deg6(range(-10, 11)); deg6([0, 5, -4, 20, 21]); deg6([0, 20, -16, 28, -21, 80, 84, 91])
    for S in ([0, 4, -3, 12, 13], [0, 5, -4, 20, 21], [0, 6, -5, 30, 31], [0, 20, -16, 28, -21, 80, 84, 91], list(range(-3, 4)), list(range(-4, 5))):
        deg8(S); sys.stdout.flush()
