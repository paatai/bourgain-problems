#!/usr/bin/env python3
"""
Audit of Lemma 2 and Lemma 4 (arithmetic), exact and for ALL real parameters.

Lemma 2: every index is a polynomial in xi with integer coefficients.  For each choice of labels the
conditions are polynomials of degree <= 4 in xi.  Either a polynomial vanishes identically (then the
conclusion must hold identically) or it has finitely many real roots, which are found exactly
(sympy real_roots) and tested one by one.  So the output is a computer proof of Lemma 2 for all real xi >= 3
and gives the exact exceptional values below 3.

Lemma 4: the same with polynomials in (zeta, xi): the choices for which all conditions vanish identically must
be exactly the ones named in the lemma.
"""
import itertools, sys
from collections import Counter
import sympy as sp

xi, ze = sp.symbols('xi zeta', real=True)

# ---------- small exact polynomial class in one variable: tuple of integer coefficients (c0, c1, ...)
def P(*c):
    c = list(c)
    while c and c[-1] == 0: c.pop()
    return tuple(c)
def add(a, b, s=1):
    n = max(len(a), len(b)); a = list(a) + [0]*(n-len(a)); b = list(b) + [0]*(n-len(b))
    return P(*[x + s*y for x, y in zip(a, b)])
def mul(a, b):
    if not a or not b: return ()
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return P(*r)
def ev(a, x): return sum(c*x**i for i, c in enumerate(a))
cache = {}
def roots(p):
    if p not in cache:
        cache[p] = sorted(set(sp.real_roots(sp.Poly(list(reversed(p)), xi)))) if len(p) > 1 else []
    return cache[p]

X = {'0': P(0), '+': P(0, 1), '-': P(1, -1)}
m = P(0, -1, 1); N = P(1, -1, 1)

def lemma2a():
    ident = 0; bad = Counter(); gen_ok = True
    for t in itertools.product('0+-', repeat=5):
        n = [X[s] for s in t]
        n6 = add(add(add(add(n[0], n[1], -1), n[2]), n[3], -1), n[4])
        q = mul(n6, n6)
        for i, s in enumerate((-1, 1, -1, 1, -1)): q = add(q, mul(n[i], n[i]), s)
        if q == ():
            ident += 1
            if Counter([n[0], n[2], n[4]]) != Counter([n[1], n[3], n6]): gen_ok = False; print('IDENTICAL violation', t)
        else:
            for r in roots(q):
                L = sorted([sp.nsimplify(ev(n[i], r)) for i in (0, 2, 4)], key=lambda z: float(z))
                R = sorted([sp.nsimplify(ev(z, r)) for z in (n[1], n[3], n6)], key=lambda z: float(z))
                if any(sp.simplify(a-b) != 0 for a, b in zip(L, R)): bad[r] += 1
    print('Lemma 2(a): 243 label choices; conditions identically satisfied:', ident, '; conclusion holds identically there:', gen_ok)
    print('            isolated xi with a violation:', {str(k): v for k, v in sorted(bad.items(), key=lambda kv: float(kv[0]))})
    return all(float(k) < 3 for k in bad) and gen_ok

def lemma2b():
    six = 0; bad = Counter(); wrong = 0
    for pos in range(5):
        for q4 in itertools.product('0+-', repeat=4):
            lab = list(q4); lab.insert(pos, 'm')
            n = [m if s == 'm' else X[s] for s in lab]
            p = N
            for i, s in enumerate((-1, 1, -1, 1, -1)): p = add(p, n[i], s)
            good = lab[1] == '0' and lab[3] == '0' and Counter([lab[0], lab[2], lab[4]]) == Counter(['m', '+', '-'])
            if p == ():
                if good:
                    six += 1
                    q = mul(N, N)
                    for i, s in enumerate((-1, 1, -1, 1, -1)): q = add(q, mul(n[i], n[i]), s)
                    assert q == ()              # the six tuples are resonant for every xi
                else: wrong += 1; print('momentum relation holds identically for', lab)
            else:
                assert not good
                for r in roots(p): bad[r] += 1
    print('Lemma 2(b): only momentum used; identically satisfied: the', six, 'permutations, others:', wrong)
    print('            isolated xi with further solutions:', {str(k): v for k, v in sorted(bad.items(), key=lambda kv: float(kv[0]))})
    return six == 6 and wrong == 0 and all(float(k) < 3 for k in bad)

# ---------- Lemma 4: polynomials in (zeta, xi) as dict (i,j)->coef for zeta^i xi^j
def Q(d): return {k: v for k, v in d.items() if v}
def qadd(a, b, s=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + s*v
    return Q(r)
def qmul(a, b):
    r = {}
    for (i, j), v in a.items():
        for (k, l), w in b.items(): r[(i+k, j+l)] = r.get((i+k, j+l), 0) + v*w
    return Q(r)
def qs(a, s): return {k: s*v for k, v in a.items()}
def canon(p):
    k0 = max(p); s = 1 if p[k0] > 0 else -1
    from math import gcd
    g = 0
    for v in p.values(): g = gcd(g, abs(v))
    return tuple(sorted((k, s*v//g) for k, v in p.items()))

x0 = {(1, 0): 1}; x1 = {(1, 0): 1, (0, 1): 1}; x2 = {(1, 0): 1, (0, 1): -1, (0, 0): 1}
M4 = {(0, 2): 1, (0, 1): -1, (1, 0): 1}; N4 = qadd(M4, {(0, 0): 1})
XX = [((l, s), qs(v, s)) for l, v in ((0, x0), (1, x1), (2, x2)) for s in (1, -1)]
SG = (1, -1, 1, -1, 1)

def lemma4a():
    ident = 0; ok = True; polys = set()
    sq = {lab: qmul(v, v) for lab, v in XX}
    for t in itertools.product(XX, repeat=5):
        n6 = {}; q = {}
        for (lab, v), s in zip(t, SG):
            n6 = qadd(n6, v, s); q = qadd(q, sq[lab], -s)
        p = qadd(qmul(n6, n6), q)
        if p == {}:
            ident += 1
            hit = [lab for lab, v in XX if v == n6]
            if len(hit) != 1: ok = False; print('sixth index not in X identically', [a for a, _ in t]); continue
            odd = Counter([t[0][0][0], t[2][0][0], t[4][0][0]]); even = Counter([t[1][0][0], t[3][0][0], hit[0][0]])
            if odd != even: ok = False; print('multisets of |n| differ', [a for a, _ in t])
        else: polys.add(canon(p))
    print('Lemma 4(a): 7776 choices; identically resonant:', ident, '; conclusion holds for all of them:', ok, '; polynomials on the list (up to factor):', len(polys))
    return ok, polys

def lemma4b():
    sols = []; polys = set()
    for pos in range(5):
        for sm in (1, -1):
            for t4 in itertools.product(XX, repeat=4):
                t = list(t4); t.insert(pos, (('m', sm), qs(M4, sm)))
                p1 = N4; p2 = qmul(N4, N4)
                for (lab, v), s in zip(t, SG):
                    p1 = qadd(p1, v, -s); p2 = qadd(p2, qmul(v, v), -s)
                if p1 == {} and p2 == {}: sols.append([lab for lab, _ in t])
                else: polys.add(canon(p1 if p1 else p2))
    good = all(s[1] == (0, 1) and s[3] == (0, 1) and Counter([s[0], s[2], s[4]]) == Counter([('m', 1), (1, 1), (2, 1)]) for s in sols)
    print('Lemma 4(b): 12960 choices; identically satisfied:', len(sols), '; exactly the six permutations:', good and len(sols) == 6, '; further polynomials:', len(polys))
    return good and len(sols) == 6, polys

def at_point(z, x):
    """direct check of (C1), (C2) for odd/even sequences at one rational point (no polynomials)"""
    X0 = [z, x+z, 1-x+z]; S = [s*v for v in X0 for s in (1, -1)]
    mm = x*x-x+z; NN = mm+1
    assert len(set(S)) == 6 and mm not in S and NN not in S and NN != -mm
    va = 0
    for t in itertools.product(S, repeat=5):
        n6 = t[0]-t[1]+t[2]-t[3]+t[4]
        if n6*n6 == t[0]**2-t[1]**2+t[2]**2-t[3]**2+t[4]**2:
            if Counter(map(abs, (t[0], t[2], t[4]))) != Counter(map(abs, (t[1], t[3], n6))): va += 1
    vb = []
    for pos in range(5):
        for y in (mm, -mm):
            for t4 in itertools.product(S, repeat=4):
                t = list(t4); t.insert(pos, y)
                if t[0]-t[1]+t[2]-t[3]+t[4] == NN and t[0]**2-t[1]**2+t[2]**2-t[3]**2+t[4]**2 == NN*NN: vb.append(tuple(t))
    good = len(vb) == 6 and all(t[1] == X0[0] and t[3] == X0[0] for t in vb)
    return va, good

if __name__ == '__main__':
    a = lemma2a(); b = lemma2b()
    print('=> Lemma 2 holds for every real xi >= 3:', a and b)
    c, pa = lemma4a(); d, pb = lemma4b()
    print('=> Lemma 4 (generic statement) holds:', c and d, '; total number of polynomials in the list:', len(pa | pb))
    from fractions import Fraction as Fr
    for z, x in [(Fr(1, 3), Fr(10, 3)), (Fr(1, 10), Fr(31, 10)), (Fr(1, 3), Fr(13, 3)), (Fr(1, 2), Fr(20)), (Fr(1, 1000), Fr(3001, 1000)), (Fr(1, 3), Fr(1000))]:
        print('   point zeta =', z, 'xi =', x, '-> violations of (C1):', at_point(z, x)[0], ', (C2) ok:', at_point(z, x)[1])
