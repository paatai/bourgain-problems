#!/usr/bin/env python3
"""Resonant normal form of the cubic equation in degrees 6, 8, 10, modulo the prime 2^61-1 (lam = 1).

H = H2 + N4 + Z4, chi4 = N4/Omega, ad = [.,chi4], [H2,chi4] = -N4.  First step:
  K6 = ad(Z4 + N4/2), K8 = ad^2(Z4/2 + N4/3), K10 = ad^3(Z4/6 + N4/8).
Second step with chi6 = N6/Omega, N6 = non-resonant part of K6.  Then
  Z6 = Res K6,  Z8 = Res K8,  Z10 = Res(K10 + 1/2 [N6,chi6]).
All external modes in S.  An inner line separates the external ones, so its mode is a sum of 3 or 5 of them (with signs);
three inner lines at one vertex are all of the first kind.  So the computation is finite and complete.

This is the usual normal form (generators without resonant terms).  Integrability does not say that its resonant part
depends only on the actions; it says that Z6 does, and, if Z8 does too, that the other terms of Z10 are -[Z4,G8] with a
resonant G8.  So for every resonance r = (left | right) without common factors the polynomial C_r(I) in front of r must be
divisible by L_r(I) = sum_left I_n - sum_right I_n.  This is tested here."""
import sys, itertools, time
from collections import defaultdict, Counter
P = 2 ** 61 - 1
inv = lambda a: pow(a % P, P - 2, P)
def omega(m): return sum(a * a for a in m[0]) - sum(b * b for b in m[1])
class NF:
    def __init__(self, S):
        self.S = S = set(S)
        s3 = {a - b + c for a in S for b in S for c in S}
        s5 = {x - b + c for x in s3 for b in S for c in S}
        self.s3, self.s5 = s3, s5
        H = {}
        def add(a, c, b, d):
            m = (tuple(sorted((a, c))), tuple(sorted((b, d))))
            if m not in H: H[m] = (1 if a == c else 2) * (1 if b == d else 2) * inv(2) % P
        E = sorted(S)
        for x in E:
            for y in E:
                for z in s5:
                    if x + y - z in s5: add(x, y, z, x + y - z); add(z, x + y - z, x, y)
                    if x + z - y in s5: add(x, z, y, x + z - y)
        for x in E:                                             # one external mode, three inner ones in s3
            for y in s3:
                for z in s3:
                    if x + y - z in s3: add(x, y, z, x + y - z); add(z, x + y - z, x, y)
        self.N4 = {m: v for m, v in H.items() if omega(m)}; self.Z4 = {m: v for m, v in H.items() if not omega(m)}
        assert all(m[0] == m[1] for m in self.Z4)
        self.chi = self.solve(self.N4)
    def solve(self, N): return {m: v * inv(omega(m)) % P for m, v in N.items()}
    def inner(self, m): return sum(1 for t in m[0] + m[1] if t not in self.S)
    def bracket(self, F, G, maxin):
        """[F,G] = sum_n (F_xi_n G_eta_n - F_eta_n G_xi_n), only monomials with at most maxin inner modes"""
        S = self.S; idx = (defaultdict(list), defaultdict(list))
        for m, v in G.items():
            k = self.inner(m)
            for side in (0, 1):
                for n in set(m[side]):
                    l = list(m[side]); c = l.count(n); l.remove(n)
                    r = (l, m[1]) if side == 0 else (m[0], l)
                    idx[side][(n, k - (n not in S))].append((r[0], r[1], v * c))
        R = defaultdict(int)
        for m, v in F.items():
            k = self.inner(m)
            for side in (0, 1):
                for n in set(m[side]):
                    l = list(m[side]); c = v * l.count(n) * (1 if side == 0 else -1); l.remove(n)
                    a, b = (l, list(m[1])) if side == 0 else (list(m[0]), l)
                    kk = k - (n not in S)
                    for j in range(maxin - kk + 1):
                        for x, y, w in idx[1 - side].get((n, j), ()):
                            R[(tuple(sorted(a + list(x))), tuple(sorted(b + list(y))))] += c * w % P
        return {m: v % P for m, v in R.items() if v % P}
def comb(*terms):
    R = defaultdict(int)
    for D, c in terms:
        for m, v in D.items(): R[m] = (R[m] + v * c) % P
    return {m: v for m, v in R.items() if v}
def split_common(m):
    a, b = Counter(m[0]), Counter(m[1]); c = a & b
    return (tuple(sorted((a - c).elements())), tuple(sorted((b - c).elements()))), tuple(sorted(c.elements()))
def divisible(S, r, C):
    """is C (dict: sorted tuple of modes -> coefficient) = L_r * (polynomial of one degree less)?  Division in one variable."""
    L = {x: r[0].count(x) - r[1].count(x) for x in S}; x = next(x for x in S if L[x]); il = inv(L[x])
    C = dict(C); deg = 5 - len(r[0])
    if deg == 0: return not C
    for k in range(deg, 0, -1):                                 # eliminate the monomials with x^k
        for m in [m for m in C if m.count(x) == k]:
            g = C[m] * il % P; rest = list(m); rest.remove(x)
            for y in S:
                t = tuple(sorted(rest + [y])); C[t] = (C.get(t, 0) - g * L[y]) % P
    return all(v == 0 for v in C.values())
def total(S, l):
    d = defaultdict(int)
    for t in itertools.combinations_with_replacement(sorted(S), l): d[(sum(t), sum(x * x for x in t))] += 1
    return sum(v * (v - 1) for v in d.values())
def run(S):
    t0 = time.time(); nf = NF(S); ad = lambda F, k: nf.bracket(F, nf.chi, k); out = []
    def report(d, Z):
        Z = {m: v for m, v in Z.items() if omega(m) == 0 and nf.inner(m) == 0}
        off = sum(1 for m in Z if m[0] != m[1])
        out.append(f'degree {d}: {total(S, d // 2)} candidates, {off} non-zero, {sum(1 for m in Z if m[0] == m[1])} action terms')
    K6 = ad(comb((nf.Z4, 1), (nf.N4, inv(2))), 1); report(6, K6)
    report(8, ad(ad(comb((nf.Z4, inv(2)), (nf.N4, inv(3))), 1), 0))
    K10 = ad(ad(ad(comb((nf.Z4, inv(6)), (nf.N4, inv(8))), 2), 1), 0)
    N6 = {m: v for m, v in K6.items() if omega(m)}
    second = nf.bracket(N6, nf.solve(N6), 0)
    Z10 = comb((K10, 1), (second, inv(2))); report(10, Z10)
    D = defaultdict(dict)
    for m, v in Z10.items():
        if omega(m) == 0 and nf.inner(m) == 0 and m[0] != m[1]:
            r, c = split_common(m); D[r][c] = v
    ok = sum(divisible(sorted(S), r, C) for r, C in D.items())
    print(f'S={sorted(S)}: ' + '; '.join(out) + f'; resonances r with C_r != 0 in degree 10: {len(D)} (of degree {sorted(set(2*len(r[0]) for r in D))}), C_r divisible by L_r: {ok} [{time.time()-t0:.0f} s]'); sys.stdout.flush()
    return D
if __name__ == '__main__':
    for S in ([-1, 0, 1, 2], [-2, -1, 0, 1, 2], [0, 4, -3, 12, 13], [0, 5, -4, 20, 21], [0, 6, -5, 30, 31],
              list(range(-3, 4)), [0, 20, -16, 28, -21, 80, 84, 91], list(range(-4, 5))):
        D = run(S)
        if S == [-2, -1, 0, 1, 2]:
            for r, C in D.items():
                f = lambda v: next(f'{(v*d%P if v*d%P < P//2 else v*d%P-P)}/{d}' for d in range(1, 10**6) if min(v*d%P, P-v*d%P) < 10**6)
                print('   C_r for r =', r, {c: f(v) for c, v in sorted(C.items())}); break
