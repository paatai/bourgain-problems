#!/usr/bin/env python3
"""Audit of paper p151 version B, Lemma 10 and Proposition 13, with the formulas (2.3), (6.7) of the paper.
Part A: Lemma 10 and the types I/II/III for all configurations with J<=3 (with signs) and J=4 (without signs).
Part B: random points of the true box: (6.6), D<=H^2, no element of F vanishes, (C1), (C2), (C3) by complete enumeration."""
import random, itertools, sys, time
from math import isqrt
from fractions import Fraction as Fr
random.seed(151)

def chain(M0, ab):
    """values of f_l from (2.3)"""
    f = {('M', 0): M0}; M = M0
    for r, (a, b) in enumerate(ab, 1):
        M = M+(a-b)**2; f[('M', r)] = M; f[('al', r)] = M-b*b; f[('be', r)] = M-a*a; f[('g', r)] = M-(a*a-a*b+b*b)
    return f

# ---------- Part A ----------
def padd(p, q): return [x+y for x, y in itertools.zip_longest(p, q, fillvalue=0)]
def pmul(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): r[i+j] += x*y
    return r
def psc(c, p): return [c*x for x in p]
def line(J):
    v = lambda: [random.randrange(-10**6, 10**6), random.randrange(1, 10**6)]
    M = v()+[0]; f = {('M', 0): M}
    for r in range(1, J+1):
        a, b = v(), v(); aa, bb, ab = pmul(a, a), pmul(b, b), pmul(a, b)
        M = padd(M, padd(padd(aa, bb), psc(-2, ab))); f[('M', r)] = M; f[('al', r)] = padd(M, psc(-1, bb)); f[('be', r)] = padd(M, psc(-1, aa)); f[('g', r)] = padd(M, psc(-1, padd(padd(aa, bb), psc(-1, ab))))
    return f
def sqtype(c):
    """polynomial c0..c4 in s: +1 if xi*P^2 with xi>0, -1 if xi<0, 0 if zero, None if not of the form xi*P^2"""
    c0, c1, c2, c3, c4 = c
    if c4: return ((1 if c4 > 0 else -1) if 8*c1*c4*c4-4*c2*c3*c4+c3**3 == 0 and 64*c0*c4**3 == (4*c2*c4-c3*c3)**2 else None)
    if c3: return None
    if c2: return ((1 if c2 > 0 else -1) if c1*c1 == 4*c0*c2 else None)
    if c1: return None
    return (c0 > 0)-(c0 < 0)
def partA(J, signed):
    f = line(J); g = line(J); el = [(l, s) for l in f for s in ((1, -1) if signed else (1,))]
    v1 = {e: psc(e[1], f[e[0]]) for e in el}; v2 = {e: psc(e[1], g[e[0]]) for e in el}; s1 = {e: pmul(v1[e], v1[e]) for e in el}; s2 = {e: pmul(v2[e], v2[e]) for e in el}
    tot = I = II = 0; bad = []
    inv1 = {tuple(v1[e]): e for e in el}
    for h0 in el:
        for tr in itertools.combinations_with_replacement(el, 3):
            if h0 in tr: continue
            tot += 1; t = []
            for v, s in ((v1, s1), (v2, s2)):
                S = [v[tr[0]][i]+v[tr[1]][i]+v[tr[2]][i]-v[h0][i] for i in range(3)]; Q = [s[tr[0]][i]+s[tr[1]][i]+s[tr[2]][i]-s[h0][i] for i in range(5)]
                S2 = pmul(S, S); D = [2*Q[i]-S2[i] for i in range(5)]; t.append(sqtype(D))
                if t[-1] is None: break
            if None in t: continue            # type III
            if -1 in t: II += 1; continue     # xi<0
            I += 1                            # D=E^2: check that the roots are in the chain with the common sign
            sg = {h0[1]}|{e[1] for e in tr}
            v, s = v1, s1; S = [v[tr[0]][i]+v[tr[1]][i]+v[tr[2]][i]-v[h0][i] for i in range(3)]; Q = [s[tr[0]][i]+s[tr[1]][i]+s[tr[2]][i]-s[h0][i] for i in range(5)]
            found = [e for e in el if tuple(Fr(x) for x in psc(1, v[e])) and (lambda w: tuple(w) in inv1 and [x+y for x, y in zip(pmul(v[e], v[e]), pmul(w, w))] == Q)([S[i]-v[e][i] for i in range(3)])]
            if len(sg) != 1 or not found or any(e[1] != h0[1] for e in found): bad.append((h0, tr))
    print('  J=%d %s: %d configurations, type I %d, type II %d, type I with mixed signs or roots outside the chain: %d' % (J, 'with signs   ' if signed else 'without signs', tot, I, II, len(bad)), flush=True)
print('Part A (Lemma 10)')
for J, sg in ((1, True), (2, True), (3, True), (4, False)): partA(J, sg)

# ---------- Part B ----------
def boxpoint(J, R, mode='random'):
    L = 10**66*J**38*(R*R+J); xs = 10*J*L; Ms = (R*xs)**2; pick = {'random': lambda: random.randrange(L), 'low': lambda: 0, 'high': lambda: L-1}[mode]
    M0 = Ms+pick(); ab = []
    for r in range(1, J+1):
        lam = Ms+(r-1)*xs*xs; c = isqrt(lam); c += c*c < lam; b = c+pick(); x = xs+pick(); ab.append((x+b, b))
    return L, xs, Ms, M0, ab
def sizes(J, R, mode):
    L, xs, Ms, M0, ab = boxpoint(J, R, mode); f = chain(M0, ab); Th = Fr(R*R+J, R*R); ok = Ms <= M0 and 100*M0 <= 101*Ms
    for (k, r), v in f.items():
        if k == 'M': ok &= R*R*v >= Ms*(R*R+r)
        else: ok &= R*R*R*R*v*v <= 9*(R*R+J)*Ms*Ms          # |v|<=3 sqrt(Theta)/R M_*
        ok &= abs(v) <= Fr(12, 10)*Th*Ms
    H = 300*J*J*(R*R+J)*L*L; vals = list(f.values())
    for _ in range(2000):
        h = [random.choice((1, -1))*random.choice(vals) for _ in range(4)]; Q = h[1]**2+h[2]**2+h[3]**2-h[0]**2; S = h[1]+h[2]+h[3]-h[0]; ok &= 2*Q-S*S <= H*H
    return ok
print('Part B: (6.6) and D<=H^2 at random, lowest and highest points of the box')
for J, R in ((1, 3), (2, 3), (5, 3), (40, 3), (40, 50), (300, 7), (1980, 3), (5940, 3)):
    print('  J=%d R=%d:' % (J, R), all(sizes(J, R, m) for m in ('random', 'low', 'high')), flush=True)
def conditions(J, R, nu):
    L, xs, Ms, M0, ab = boxpoint(J, R); f = chain(M0, ab); lam = list(f.values()); lam = lam+[-v for v in lam] if nu == 2 else lam; st = set(lam); assert len(set(list(f.values())+[-v for v in f.values()])) == 8*J+2
    P = (1 << 61)-1
    # (C1): five entries in Lambda_*, the sixth is determined by the sum
    c1 = 0; tr = list(itertools.combinations_with_replacement(lam, 3)); pr = list(itertools.combinations_with_replacement(lam, 2)); trs = [((a+b+c), (a*a+b*b+c*c)) for a, b, c in tr]; prs = [((a+b), (a*a+b*b)) for a, b in pr]
    trm = [(s % P, q % P) for s, q in trs]; prm = [(s % P, q % P) for s, q in prs]
    for i, (s, q) in enumerate(trm):
        for k, (s_, q_) in enumerate(prm):
            d = s-s_
            if (d*d-q+q_) % P == 0:
                n = trs[i][0]-prs[k][0]
                if n*n == trs[i][1]-prs[k][1]: c1 += n not in st
    # (C2): relations inside Lambda_*: trivial or a link (up to sign, order, exchange)
    links = set()
    for r in range(1, J+1):
        A = tuple(sorted((f[('M', r)], f[('g', r)], f[('g', r)]))); B = tuple(sorted((f[('M', r-1)], f[('al', r)], f[('be', r)])))
        for s in ((1, -1) if nu == 2 else (1,)): links |= {frozenset((tuple(sorted(s*v for v in A)), tuple(sorted(s*v for v in B))))}
    dic = {}
    for t, k in zip(tr, trs): dic.setdefault(k, set()).add(tuple(sorted(t)))
    c2 = sum(1 for g in dic.values() for p in itertools.combinations(g, 2) if frozenset(p) not in links); nl = sum(1 for g in dic.values() if len(g) > 1)
    # (C3)
    c3 = 0; conf = 0
    for h0 in lam:
        for (a, b, c), (s, q) in zip(tr, trs):
            if h0 in (a, b, c): continue
            conf += 1; S = s-h0; D = 2*(q-h0*h0)-S*S
            if D < 0 or pow(D % 1000003, 500001, 1000003) == 1000002: continue
            w = isqrt(D)
            if w*w == D and (S+w) % 2 == 0: c3 += not ((S+w)//2 in st and (S-w)//2 in st)
    return c1, c2, nl, c3, conf
print('Part B: violations of (C1), (C2), (C3) at random points of the box')
t0 = time.time()
for J, R, reps in ((1, 3, 6), (2, 3, 4), (3, 4, 2), (4, 3, 1)):
    for nu in (1, 2):
        res = [conditions(J, R, nu) for _ in range(reps)]
        print('  J=%d R=%d nu=%d, %d points: (C1) %d, (C2) %d (relations found: %s), (C3) %d of %d configurations each  [%.0f s]' % (J, R, nu, reps, sum(r[0] for r in res), sum(r[1] for r in res), sorted({r[2] for r in res}), sum(r[3] for r in res), res[0][4], time.time()-t0), flush=True)
