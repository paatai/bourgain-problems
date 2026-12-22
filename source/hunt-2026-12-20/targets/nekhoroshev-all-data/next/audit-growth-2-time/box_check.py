#!/usr/bin/env python3
"""Audit of GROWTH-2, Proposition 12: exact integer checks at random points of the real box, and the rate of failures in
small boxes.  (C1), (C2), (C3) are tested directly from their meaning: ALL relations with at most two entries outside are
enumerated (own code, nothing of the author is used)."""
import random, itertools, math, sys, time
from collections import defaultdict
import gmpy2
from gmpy2 import mpz, isqrt, is_square
random.seed(1222)

def chain(M0, us, ts):
    f = {('M', 0): M0}; M = M0
    for r, (u, t) in enumerate(zip(us, ts), 1):
        f[('a', r)] = M + u*u - t*t; f[('b', r)] = M - t*t - 2*u*t; f[('g', r)] = M - t*t - u*t; M = M + u*u; f[('M', r)] = M
    return f

def box_point(J, R, L, corner=None):
    us_ = 10*J*L; Ms = (R*us_)**2; rnd = (lambda: mpz(random.randrange(int(L)))) if corner is None else (lambda: mpz(random.choice((0, int(L) - 1))))
    M0 = Ms + rnd(); us = [us_ + rnd() for _ in range(J)]; ts = []
    for r in range(1, J + 1):
        m = Ms + (r - 1)*us_**2; s = isqrt(m); s = s if s*s == m else s + 1; ts.append(s + rnd())
    return Ms, us_, M0, us, ts

def check_110(J, R, Ms, f):
    R2 = R*R; ok = Ms <= f[('M', 0)] and 100*f[('M', 0)] <= 101*Ms; worst = 0.0
    for (k, r), v in f.items():
        if k == 'M': ok &= v*R2 >= Ms*(R2 + r)
        else: ok &= v*v*R2*R2 <= 9*(R2 + J)*Ms*Ms; worst = max(worst, float(gmpy2.mpfr(abs(v))*R2/(gmpy2.sqrt(gmpy2.mpfr(R2 + J))*Ms)))  # |v| R/(sqrt(Theta) M_*)
        ok &= 10*abs(v)*R2 <= 12*(R2 + J)*Ms
    return bool(ok), worst

print('Part 1. The real box: L = 10^66 J^38 (R^2+J).  (1.10), H <= L^3, F <= H^2, the counting inequalities.')
for J, R in ((1, 3), (2, 3), (4, 3), (10, 3), (50, 4), (400, 3), (2000, 5), (5940, 3)):
    L = mpz(10)**66*mpz(J)**38*(R*R + J); H = 300*mpz(J)**2*(R*R + J)*L*L; ok = True; w = 0.0; f2 = 0.0
    for k in range(40 if J <= 50 else 4):
        Ms, us_, M0, us, ts = box_point(J, R, L, corner=None if k % 2 else True); f = chain(M0, us, ts); a, b = check_110(J, R, Ms, f); ok &= a; w = max(w, b)
        vals = list(f.values())
        for _ in range(3000):
            x, y1, y2, y3 = (random.choice(vals)*random.choice((1, -1)) for _ in range(4)); F = 2*(y1*y1 + y2*y2 + y3*y3 - x*x) - (y1 + y2 + y3 - x)**2; f2 = max(f2, float(gmpy2.mpfr(F)/gmpy2.mpfr(H)**2))
        top = f[('M', J)]; x = f[('b', J)]; F = 2*(3*top*top - x*x) - (3*top - x)**2; f2 = max(f2, float(gmpy2.mpfr(F)/gmpy2.mpfr(H)**2))
        F = 2*(2*top*top + top*top - x*x) - (2*top - top - x)**2; f2 = max(f2, float(gmpy2.mpfr(F)/gmpy2.mpfr(H)**2))
    c1 = 32*mpz(10)**6*mpz(J)**6*4 <= L; c2 = (mpz(102)*10**5*mpz(J)**4)**9*H <= L**3; c3 = H <= L**3
    Mstar = 100*mpz(J)**2*R*R*L*L; c4 = Mstar == mpz(10)**134*mpz(J)**78*R*R*(R*R + J)**2
    print('J=%5d R=%d: (1.10) %s; largest |alpha|,|beta|,|g| in units sqrt(Theta)M*/R: %.3f (3 allowed); max F/H^2 = %.3f; |B1| <= box/4: %s; |B2| <= box/2: %s; H <= L^3: %s; M* formula: %s' % (J, R, ok, w, f2, bool(c1), bool(c2), bool(c3), bool(c4)))

def analyse(f, signed):
    """returns the numbers of violations of (C1), (C2), (C3), from a complete enumeration"""
    vals = list(f.values()); A = sorted(set(vals + ([-v for v in vals] if signed else [])))
    if len(A) != len(vals)*(2 if signed else 1) or 0 in A: return None
    S = set(A); J = max(k[1] for k in f)
    trip = defaultdict(list)
    for t in itertools.combinations_with_replacement(A, 3): trip[(sum(t), sum(x*x for x in t))].append(t)
    # (C2): non-trivial relations inside; expected: g,g,M_r <-> M_{r-1},alpha,beta for each r (and with signs)
    inside = set()
    for l in trip.values():
        for a, b in itertools.combinations(l, 2): inside.add(frozenset((a, b)))
    want = set()
    for s in ((1, -1) if signed else (1,)):
        for r in range(1, J + 1):
            g = s*f[('g', r)]; want.add(frozenset((tuple(sorted((g, g, s*f[('M', r)]))), tuple(sorted((s*f[('M', r - 1)], s*f[('a', r)], s*f[('b', r)]))))))
    v2 = len(inside ^ want)
    # (C1): n = y1+y2+y3-x1-x2 with the same relation for the squares and n not in Lambda_*
    v1 = 0; pairs = [(a + b, a*a + b*b, a, b) for a, b in itertools.combinations_with_replacement(A, 2)]
    for (s, q), l in trip.items():
        for (s2, q2, a, b) in pairs:
            n = s - s2
            if n*n == q - q2 and n not in S: v1 += len(l)
    # (C3): n+n' = S, n^2+n'^2 = Q, both not in Lambda_*, x not in {y}
    v3 = 0
    for (s, q), l in trip.items():
        for x in A:
            S_, Q_ = s - x, q - x*x; F = 2*Q_ - S_*S_
            if F < 0 or not is_square(mpz(F)): continue
            h = isqrt(mpz(F)); n, m = (S_ + h)//2, (S_ - h)//2
            assert n + m == S_ and n*n + m*m == Q_
            if n not in S and m not in S: v3 += sum(1 for t in l if x not in t)
            elif (n in S) != (m in S): v1 += 1
    return v1, v2, v3

print('Part 2. (C1), (C2), (C3) at random points of the real box (complete enumeration).')
for J, R, signed, npt in ((1, 3, True, 20), (2, 3, True, 10), (3, 3, True, 3), (4, 3, False, 4), (5, 4, False, 2)):
    t0 = time.time(); L = mpz(10)**66*mpz(J)**38*(R*R + J); res = []
    for _ in range(npt): Ms, us_, M0, us, ts = box_point(J, R, L); res.append(analyse(chain(M0, us, ts), signed))
    print('J=%d R=%d %s: %d points, digits of M*: %d, violations (C1),(C2),(C3): %s; %.0f s' % (J, R, 'signed' if signed else 'unsigned', npt, len(str(Ms)), sorted(set(res)), time.time() - t0), flush=True)

print('Part 3. Rate of failures in small boxes of the same shape (R=3).  "bad" = point with a violation.')
for J, signed, npt in ((1, True, 400), (2, False, 300), (2, True, 60)):
    for L in (2, 5, 10, 30, 100, 300, 1000, 10000):
        c = [0, 0, 0, 0]
        for _ in range(npt):
            Ms, us_, M0, us, ts = box_point(J, 3, mpz(L)); r = analyse(chain(M0, us, ts), signed)
            if r is None: c[3] += 1; continue
            for i in range(3): c[i] += r[i] > 0
        print('J=%d %s L=%6d: of %d points: (C1) fails %d, (C2) fails %d, (C3) fails %d, values not different %d' % (J, 'signed  ' if signed else 'unsigned', L, npt, *c), flush=True)
