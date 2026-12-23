"""Attacks on (b), (c), Prop. 11 by algebra (no Lyapunov exponents). Auditor's own program.

T1  Theorem 2 potentials for many (A, w), both signs of the trace: all conditions of (b) hold, (c) finds E = 0.
T2  crit.py (exact) against critf.py (floating point) on random potentials that satisfy (b).
T3  the necessity of (b): random potentials with extreme coefficients +-1 that VIOLATE (b), solved in an enlarged
    box (factor 2) and with all cosets of (1/2)Z^2, (1/3)Z^2 and (A -+ I)^{-1} Z^2: any solution would contradict (b).
T4  enlarged box and cosets for potentials with a zero: the energies must be the same as with Gamma_0.
T5  translates f(x + al), (A - I) al integral, trace < 0: complex extreme coefficients of modulus 1, zero at the same E.
"""
import random, sys, time
from fractions import Fraction as Fr
from itertools import product
from crit import *
from critf import *


def sl2(tmax, R):
    out = []
    for a, b, c, d in product(range(-R, R + 1), repeat=4):
        if a * d - b * c == 1 and 3 <= abs(a + d) <= tmax:
            out.append((a, b, c, d))
    return out


def cosets_all(A, ku):
    res = set()
    for m in (2, 3):
        for i in range(m):
            for j in range(m):
                res.add((Fr(i, m), Fr(j, m)))
    for sg in (1, -1):
        for i in range(-6, 7):
            for j in range(-6, 7):
                r = A.solve_minus((i, j), sg)
                res.add((r[0] % 1, r[1] % 1))
    # closed under A? keep only orbits (the set is A-invariant as a union of subgroups)
    return res


rng = random.Random(7)
t0 = time.time()
M = sl2(8, 4)
print("matrices in SL2(Z), entries <= 4, 3 <= |tr| <= 8:", len(M))
bad = n = nneg = 0
for m in rng.sample(M, min(len(M), 160)):
    A = Aut(*m)
    for w in ((1, 0), (0, 1), (1, 1), (2, -1), (1, 2)):
        f = theorem2(A, w)
        c = cond_b(A, f)
        n += 1
        nneg += A.t < 0
        if not c["all"]:
            bad += 1
            print("  (b) VIOLATED", m, w, c)
print("T1: Theorem 2 potentials:", n, "pairs (A,w),", nneg, "with negative trace; (b) violated:", bad, " %.0fs" % (time.time() - t0), flush=True)
n = bad = 0
for m in rng.sample([m for m in M if abs(m[0] + m[3]) <= 5], 60):
    A = Aut(*m)
    w = rng.choice(((1, 0), (0, 1), (1, 1)))
    f = theorem2(A, w)
    z = zeros(A, f)
    n += 1
    if not any(abs(e) < 1e-12 and eps == 1 * (1 if True else 0) or abs(e) < 1e-12 for eps, e, _ in z):
        bad += 1
        print("  no zero at 0:", m, w, z)
print("T1b: (c) finds E = 0 for", n - bad, "of", n, " %.0fs" % (time.time() - t0), flush=True)

from randtest import pairs, inner, MAPS
COEF = [Fr(1), Fr(-1), Fr(1), Fr(-1), Fr(1, 2), Fr(2), Fr(-2), Fr(1, 3)]
n = mism = nz = 0
P = {m: pairs(Aut(*m)) for m in MAPS}
for _ in range(3000):
    m = rng.choice([m for m in MAPS if P[m]])
    A = Aut(*m)
    ku, ks = rng.choice(P[m])
    s1 = rng.choice((1, -1))
    s2 = s1 if A.t > 0 else rng.choice((1, -1))
    if ku == ks or ku == (-ks[0], -ks[1]):
        continue
    terms = {ku: Fr(s1), ks: Fr(s2)}
    I = inner(A, ku, ks)
    for k in rng.sample(I, min(len(I), rng.choice((0, 1, 2, 2, 3)))):
        if k not in terms and (-k[0], -k[1]) not in terms:
            terms[k] = rng.choice(COEF)
    f = cosines(terms)
    if not cond_b(A, f)["all"]:
        continue
    a = sorted((e, round(x, 7) + 0.0) for e, x, _ in zeros(A, f))
    b = sorted((e, round(x, 7) + 0.0) for e, x in zeros_f(A, f))
    n += 1
    nz += bool(a)
    if [(e, x) for e, x in a] != [(e, x) for e, x in b]:
        # compare as sets with tolerance (multiplicities may differ)
        sa, sb = set(a), set(b)
        if any(min([abs(x - y) for e2, y in sb if e2 == e] or [9]) > 1e-5 for e, x in sa) or \
           any(min([abs(x - y) for e2, y in sa if e2 == e] or [9]) > 1e-5 for e, x in sb):
            mism += 1
            print("  MISMATCH", m, terms, a, b)
print("T2: exact against floating point:", n, "potentials,", nz, "with zeros, mismatches:", mism, " %.0fs" % (time.time() - t0), flush=True)

n = found = 0
viol = {"ineq": 0, "latt": 0, "pos": 0, "mod": 0}
for _ in range(1500):
    m = rng.choice(MAPS)
    A = Aut(*m)
    R = 3
    ks_ = [k for k in product(range(-R, R + 1), repeat=2) if k > (0, 0)]
    terms = {k: Fr(rng.choice((1, -1))) for k in rng.sample(ks_, rng.choice((1, 2, 2, 3, 3, 4)))}
    f = cosines(terms)
    if rng.random() < 0.2:
        ku, ks = extremes(A, f)
        if ku != ks and ku != (-ks[0], -ks[1]):
            for k in (ks, (-ks[0], -ks[1])):
                f[k] = f[k] * 2
    c = cond_b(A, f)
    if c["all"]:
        continue
    n += 1
    if not c["mod"]:
        viol["mod"] += 1
    elif not (c["ineq1"] and c["ineq2"]):
        viol["ineq"] += 1
    elif not c["latt"]:
        viol["latt"] += 1
    else:
        viol["pos"] += 1
    ku, ks = extremes(A, f)
    G = box(A, ku, ks, Fr(2), cosets_all(A, ku))
    if len(G) > 400:
        G = box(A, ku, ks, Fr(1), cosets_all(A, ku))
    if len(G) > 700:
        n -= 1
        continue
    for eps in (1, -1):
        e = energies_f(A, f, 1.0, eps, G)
        if e:
            found += 1
            print("  SOLUTION ALTHOUGH (b) IS VIOLATED", m, terms, c, eps, e)
print("T3: potentials violating (b):", n, viol, " solutions found:", found, " %.0fs" % (time.time() - t0), flush=True)

n = bad = 0
for m in MAPS + [(2, 1, 5, 3), (1, 1, 3, 4), (-2, -1, -5, -3)]:
    A = Aut(*m)
    for w in ((1, 0), (0, 1), (1, 1)):
        f = theorem2(A, w)
        ku, ks = extremes(A, f)
        a = sorted(set((e, round(x, 6) + 0.0) for e, x in zeros_f(A, f)))
        G = box(A, ku, ks, Fr(3, 2), cosets_all(A, ku))
        if len(G) > 900:
            continue
        b = sorted(set((eps, round(x, 6) + 0.0) for eps in (1, -1) for x in energies_f(A, f, 1.0, eps, G)))
        n += 1
        if a != b:
            bad += 1
            print("  T4 different:", m, w, a, b)
print("T4: enlarged box, all cosets, Theorem 2 potentials:", n, "different:", bad, " %.0fs" % (time.time() - t0), flush=True)

n = bad = 0
for m in [m for m in M if m[0] + m[3] < 0 and m[0] + m[3] >= -5][:40]:
    A = Aut(*m)
    f = theorem2(A, (1, 0))
    for e1 in ((1, 0), (0, 1), (1, 1)):
        a, b, c, d = m
        det = (a - 1) * (d - 1) - b * c
        al = (Fr((d - 1) * e1[0] - b * e1[1], det), Fr(-c * e1[0] + (a - 1) * e1[1], det))
        g = translate(f, al)
        ku, ks = extremes(A, g)
        z = zeros_f(A, g)
        n += 1
        if not any(abs(x) < 1e-6 for _, x in z):
            bad += 1
            print("  T5: no zero at 0:", m, e1, g[ku], g[ks], z)
        elif n <= 6:
            print("   T5 sample", m, "alpha", al, "c_ku = %.4f%+.4fi, c_ks = %.4f%+.4fi" % (g[ku].real, g[ku].imag, g[ks].real, g[ks].imag), z)
print("T5: translates, trace < 0:", n, "without the zero:", bad, " %.0fs" % (time.time() - t0), flush=True)
from randtest import MAPS
n = found = 0
viol = {"ineq": 0, "latt": 0, "pos": 0, "mod": 0}
for _ in range(400):
    m = rng.choice(MAPS)
    A = Aut(*m)
    R = 3
    ks_ = [k for k in product(range(-R, R + 1), repeat=2) if k > (0, 0)]
    terms = {k: Fr(rng.choice((1, -1))) for k in rng.sample(ks_, rng.choice((1, 2, 2, 3, 3, 4)))}
    f = cosines(terms)
    if rng.random() < 0.2:
        ku, ks = extremes(A, f)
        if ku != ks and ku != (-ks[0], -ks[1]):
            for k in (ks, (-ks[0], -ks[1])):
                f[k] = f[k] * 2
    c = cond_b(A, f)
    if c["all"]:
        continue
    n += 1
    if not c["mod"]:
        viol["mod"] += 1
    elif not (c["ineq1"] and c["ineq2"]):
        viol["ineq"] += 1
    elif not c["latt"]:
        viol["latt"] += 1
    else:
        viol["pos"] += 1
    ku, ks = extremes(A, f)
    G = box(A, ku, ks, Fr(2), cosets_all(A, ku))
    if len(G) > 160:
        G = box(A, ku, ks, Fr(1), cosets_all(A, ku))
    if len(G) > 260:
        n -= 1
        continue
    for eps in (1, -1):
        e = energies_f(A, f, 1.0, eps, G)
        if e:
            found += 1
            print("  SOLUTION ALTHOUGH (b) IS VIOLATED", m, terms, c, eps, e)
print("T3: potentials violating (b):", n, viol, " solutions found:", found, " %.0fs" % (time.time() - t0), flush=True)

n = bad = 0
for m in MAPS + [(2, 1, 5, 3), (1, 1, 3, 4), (-2, -1, -5, -3)]:
    A = Aut(*m)
    for w in ((1, 0), (0, 1), (1, 1)):
        f = theorem2(A, w)
        ku, ks = extremes(A, f)
        a = sorted(set((e, round(x, 6) + 0.0) for e, x in zeros_f(A, f)))
        G = box(A, ku, ks, Fr(3, 2), cosets_all(A, ku))
        if len(G) > 350:
            continue
        b = sorted(set((eps, round(x, 6) + 0.0) for eps in (1, -1) for x in energies_f(A, f, 1.0, eps, G)))
        n += 1
        if a != b:
            bad += 1
            print("  T4 different:", m, w, a, b)
print("T4: enlarged box, all cosets, Theorem 2 potentials:", n, "different:", bad, " %.0fs" % (time.time() - t0), flush=True)

n = bad = 0
for m in [m for m in M if m[0] + m[3] < 0 and m[0] + m[3] >= -5][:40]:
    A = Aut(*m)
    f = theorem2(A, (1, 0))
    for e1 in ((1, 0), (0, 1), (1, 1)):
        a, b, c, d = m
        det = (a - 1) * (d - 1) - b * c
        al = (Fr((d - 1) * e1[0] - b * e1[1], det), Fr(-c * e1[0] + (a - 1) * e1[1], det))
        g = translate(f, al)
        ku, ks = extremes(A, g)
        z = zeros_f(A, g)
        n += 1
        if not any(abs(x) < 1e-6 for _, x in z):
            bad += 1
            print("  T5: no zero at 0:", m, e1, g[ku], g[ks], z)
        elif n <= 6:
            print("   T5 sample", m, "alpha", al, "c_ku = %.4f%+.4fi, c_ks = %.4f%+.4fi" % (g[ku].real, g[ku].imag, g[ks].real, g[ks].imag), z)
print("T5: translates, trace < 0:", n, "without the zero:", bad, " %.0fs" % (time.time() - t0), flush=True)
