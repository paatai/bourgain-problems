#!/usr/bin/env python3
"""Audit of GROWTH-2, Lemma 9 and the types I, II, III of Proposition 12: complete classification for small J.

A configuration (x; y1,y2,y3) is restricted to random lines (every variable = a + b s, integers a, b).  There F is a
polynomial in s of degree <= 4, and "F = gamma * square" is decided exactly (criterion of Lemma 11).  If F = gamma P^2 as a
polynomial in all variables, then this holds on every line.  So a configuration that fails on one line is of type III.
The others are treated with exact multivariate factorization.

Reduction: a configuration has four labels, hence at most four different indices r.  If all u_r with other indices are set
to 0, one gets a configuration of a chain with J = 4.  A form gamma P^2 with gamma >= 0 is kept.  So for the statement
"mixed signs are never of type I" (Lemma 9 (b)) the case J = 4 covers all J.
"""
import random, itertools, sys, time
import sympy as sp
random.seed(20261222)

def labels(J):
    L = [('M', 0)]
    for r in range(1, J + 1): L += [('M', r), ('a', r), ('b', r), ('g', r)]
    return L

def on_line(J):
    rnd = lambda: random.randrange(1, 1 << 24)
    lin = lambda: [rnd(), rnd()]
    mul = lambda p, q: [p[0]*q[0], p[0]*q[1] + p[1]*q[0], p[1]*q[1]]
    M = lin() + [0]; f = {('M', 0): M}
    for r in range(1, J + 1):
        u, t = lin(), lin(); uu, tt, ut = mul(u, u), mul(t, t), mul(u, t)
        f[('a', r)] = [M[i] + uu[i] - tt[i] for i in range(3)]; f[('b', r)] = [M[i] - tt[i] - 2*ut[i] for i in range(3)]
        f[('g', r)] = [M[i] - tt[i] - ut[i] for i in range(3)]; M = [M[i] + uu[i] for i in range(3)]; f[('M', r)] = M
    return f

def sq(p): return (p[0]*p[0], 2*p[0]*p[1], 2*p[0]*p[2] + p[1]*p[1], 2*p[1]*p[2], p[2]*p[2])

def is_gamma_square(c):  # c0..c4 integers: is sum c_i s^i = gamma * (polynomial)^2 with gamma in Q ?
    c0, c1, c2, c3, c4 = c
    if c4: return 8*c1*c4*c4 - 4*c2*c3*c4 + c3**3 == 0 and 64*c0*c4**3 == (4*c2*c4 - c3*c3)**2
    if c3: return False
    if c2: return c1*c1 == 4*c0*c2
    return c1 == 0

def classify(J, signed, nlines=3):
    L = labels(J); el = [(l, s) for l in L for s in ((1, -1) if signed else (1,))]
    lines = [on_line(J) for _ in range(nlines)]
    val = [{e: [e[1]*v for v in f[e[0]]] for e in el} for f in lines]
    sqs = [{e: sq(v[e]) for e in el} for v in val]
    idx = range(len(el)); flagged = []; total = 0; passed = [0]*nlines
    for ix in idx:
        x = el[ix]
        for tri in itertools.combinations_with_replacement(idx, 3):
            if ix in tri: continue
            total += 1; y = [el[i] for i in tri]
            for k in range(nlines):
                v, s_ = val[k], sqs[k]
                S = [v[y[0]][i] + v[y[1]][i] + v[y[2]][i] - v[x][i] for i in range(3)]; S2 = sq(S)
                c = [2*(s_[y[0]][i] + s_[y[1]][i] + s_[y[2]][i] - s_[x][i]) - S2[i] for i in range(5)]
                if not is_gamma_square(c): break
                passed[k] += 1
            else: flagged.append((x, y))
    return total, passed, flagged

def poly(J):
    M0 = sp.Symbol('M0'); f = {('M', 0): M0}; M = M0
    for r in range(1, J + 1):
        u, t = sp.symbols('u%d t%d' % (r, r)); f[('a', r)] = M + u**2 - t**2; f[('b', r)] = M - t**2 - 2*u*t; f[('g', r)] = M - t**2 - u*t; M = M + u**2; f[('M', r)] = M
    return f

for J, signed in ((1, False), (1, True), (2, False), (2, True), (3, False), (3, True), (4, False), (4, True), (5, False), (6, False), (7, False)):
    t0 = time.time(); total, passed, flagged = classify(J, signed); f = poly(J); inv = {sp.expand(v): k for k, v in f.items()}
    typ = {'I': 0, 'II': 0, 'III': 0}; bad = 0; mixed = 0; fam = {}
    for x, y in flagged:
        S = sp.expand(sum(e[1]*f[e[0]] for e in y) - x[1]*f[x[0]]); Q = sp.expand(sum(f[e[0]]**2 for e in y) - f[x[0]]**2); F = sp.expand(2*Q - S**2)
        const, fac = sp.factor_list(F) if F != 0 else (sp.Integer(0), [])
        if any(k % 2 for _, k in fac): typ['III'] += 1; continue
        if const < 0: typ['II'] += 1; continue
        typ['I'] += 1; h = sp.sqrt(const)
        for p, k in fac: h *= p**(k // 2)
        signs = {e[1] for e in y} | {x[1]}; mixed += len(signs) > 1
        th = x[1]; n, ns = sp.expand((S + h)/2), sp.expand((S - h)/2)
        ln, lns = inv.get(sp.expand(th*n)), inv.get(sp.expand(th*ns)); bad += ln is None or lns is None
        if th == 1 and ln and lns:
            r = max(e[0][1] for e in y + [x]); nm = lambda e: e[0][0] + ('r' if e[0][1] == r else 'r-1' if e[0][1] == r - 1 else '?')
            key = nm(x) + '; ' + ','.join(sorted(nm(e) for e in y)) + '  ->  ' + ','.join(sorted(nm((l, 1)) for l in (ln, lns))); fam[key] = fam.get(key, 0) + 1
    print('J=%d %s: %d configurations; gamma*square on 1, 2, 3 lines: %s; types of the remaining ones: %s; mixed signs among type I: %d; roots outside the chain: %d; %.0f s' % (
        J, 'signed  ' if signed else 'unsigned', total, passed, typ, mixed, bad, time.time() - t0), flush=True)
    if J == 7 or (J == 4 and signed):
        for k, v in sorted(fam.items()): print('      ', k, '  (%d times)' % v)
