#!/usr/bin/env python3
"""The same computation as cubic_nf_deg10.py, but the external modes are random points of F_p, p = 2^61-1, which satisfy
only a + b + c = d + e + f and a^2 + b^2 + c^2 = d^2 + e^2 + f^2.  The coefficients are rational functions on this
(irreducible) quadric.  If one of them vanishes at a random point, it vanishes identically, up to a probability of
about degree/p (Schwartz-Zippel).  So this tests all resonances of degree 6 without additional relations at once.
Second part: the same normal form with one single generator without resonant terms (instead of two steps):
Z10' = Z10 - 1/2 [Z4, Res[chi4,chi6]]."""
import random, sys, time
import cubic_nf_deg10 as N
from cubic_nf_deg10 import P, inv, comb
from collections import defaultdict
N.omega = lambda m: (sum(a * a for a in m[0]) - sum(b * b for b in m[1])) % P
class NFp(N.NF):
    def __init__(self, S):
        self.S = S = set(S)
        s3 = {(a - b + c) % P for a in S for b in S for c in S}
        s5 = {(x - b + c) % P for x in s3 for b in S for c in S}
        H = {}
        def add(a, c, b, d):
            m = (tuple(sorted((a, c))), tuple(sorted((b, d))))
            if m not in H: H[m] = (1 if a == c else 2) * (1 if b == d else 2) * inv(2) % P
        for x in S:
            for y in S:
                for z in s5:
                    w = (x + y - z) % P
                    if w in s5: add(x, y, z, w); add(z, w, x, y)
                    w = (x + z - y) % P
                    if w in s5: add(x, z, y, w)
            for y in s3:
                for z in s3:
                    w = (x + y - z) % P
                    if w in s3: add(x, y, z, w); add(z, w, x, y)
        self.N4 = {m: v for m, v in H.items() if N.omega(m)}; self.Z4 = {m: v for m, v in H.items() if not N.omega(m)}
        assert all(m[0] == m[1] for m in self.Z4)
        self.chi = self.solve(self.N4)
    def solve(self, M): return {m: v * inv(N.omega(m)) % P for m, v in M.items()}
def point(rng):
    """random a..f: with u = a-d, v = b-e, w = c-f = -(u+v):  u(a+d) + v(b+e) + w(c+f) = 0; solve for c+f"""
    a, b, d, e = (rng.randrange(P) for _ in range(4)); u, v = (a - d) % P, (b - e) % P; w = -(u + v) % P
    s = -(u * (a + d) + v * (b + e)) * inv(w) % P
    c, f = (s + w) * inv(2) % P, (s - w) * inv(2) % P
    assert (a + b + c - d - e - f) % P == 0 and (a*a + b*b + c*c - d*d - e*e - f*f) % P == 0
    return [a, b, c, d, e, f]
def off(Z, nf): return {m: v for m, v in Z.items() if N.omega(m) == 0 and nf.inner(m) == 0 and m[0] != m[1]}
def groups(Z):
    D = defaultdict(dict)
    for m, v in Z.items(): r, c = N.split_common(m); D[r][c] = v
    return D
for seed in range(3):
    t0 = time.time(); S = point(random.Random(seed)); nf = NFp(S); ad = lambda F, k: nf.bracket(F, nf.chi, k)
    K6 = ad(comb((nf.Z4, 1), (nf.N4, inv(2))), 1); o6 = off(K6, nf)
    K8 = ad(ad(comb((nf.Z4, inv(2)), (nf.N4, inv(3))), 1), 0); o8 = off(K8, nf)
    K10 = ad(ad(ad(comb((nf.Z4, inv(6)), (nf.N4, inv(8))), 2), 1), 0)
    N6 = {m: v for m, v in K6.items() if N.omega(m)}; chi6 = nf.solve(N6)
    Z10 = comb((K10, 1), (nf.bracket(N6, chi6, 0), inv(2))); o10 = off(Z10, nf)
    R8 = {m: v * inv(2) % P for m, v in nf.bracket(nf.chi, chi6, 0).items() if N.omega(m) == 0 and nf.inner(m) == 0}
    Zs = comb((o10, 1), (nf.bracket({m: v for m, v in nf.Z4.items() if nf.inner(m) == 0}, R8, 0), P - 1)); os_ = off(Zs, nf)
    d = lambda o: sum(N.divisible(sorted(S), r, C) for r, C in groups(o).items())
    print(f'random point {seed}: non-zero resonant couplings: degree 6: {len(o6)}, degree 8: {len(o8)}, degree 10: {len(o10)} '
          f'({len(groups(o10))} resonances, {d(o10)} divisible by L_r); with one single generator, degree 10: {len(os_)} '
          f'({len(groups(os_))} resonances, {d(os_)} divisible) [{time.time()-t0:.0f} s]'); sys.stdout.flush()
