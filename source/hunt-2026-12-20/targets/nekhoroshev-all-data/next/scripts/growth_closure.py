"""Sanity check for GROWTH.md, Lemma 4 (exact arithmetic; not used in the proof).

Chain: M_0 = 1, P_r = M_{r-1}-g_r, alpha_r = g_r + P_r/(xi_r-1), beta_r = g_r - P_r/xi_r,
M_r = M_{r-1} + alpha_r + beta_r - 2 g_r.   Lambda = {alpha_r, beta_r, g_r} u {M_0,...,M_J}  (4J+1 numbers).
Test for Lambda_* = Lambda and for Lambda_* = Lambda u (-Lambda):
(C1) if five of the six entries of a relation of length 3 are in Lambda_*, then so is the sixth.
(C2) relations inside Lambda_*: trivial, or +-{M_r,g_r,g_r} <-> +-{M_{r-1},alpha_r,beta_r}.
"""
import random
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
from math import gcd


def chain(par):
    M, low = [Fr(1)], []
    for xi, g in par:
        P = M[-1] - g
        a, b = g + P / (xi - 1), g - P / xi
        low.append((a, b, g))
        Mn = M[-1] + a + b - 2 * g
        assert Mn ** 2 + 2 * g * g == M[-1] ** 2 + a * a + b * b
        M.append(Mn)
    D = 1
    for v in [y for t in low for y in t] + M:
        D = D * v.denominator // gcd(D, v.denominator)
    return D, [tuple(int(y * D) for y in t) for t in low], [int(v * D) for v in M]


def check(par, sym):
    D, low, m = chain(par)
    J = len(par)
    L = set(y for t in low for y in t) | set(m)
    if len(L) != 4 * J + 1 or 0 in L:
        return "not distinct"
    if sym:
        L |= set(-y for y in L)
        if len(L) != 8 * J + 2:
            return "not distinct"
    S, L = L, sorted(L)
    rel = {}
    for th in ((1, -1) if sym else (1,)):
        for r in range(1, J + 1):
            a, b, g = (th * y for y in low[r - 1])
            A, B = tuple(sorted((th * m[r], g, g))), tuple(sorted((th * m[r - 1], a, b)))
            rel[(A, B)] = rel[(B, A)] = (th, r)
    right = [(B, sum(B), sum(b * b for b in B)) for B in cwr(L, 2)]
    bad1 = bad2 = 0
    found = set()
    for A in cwr(L, 3):
        s, t = sum(A), sum(a * a for a in A)
        for B, s2, t2 in right:
            n = s - s2
            if n * n == t - t2:
                if n not in S:
                    bad1 += 1
                    continue
                R = tuple(sorted(B + (n,)))
                if R != A:
                    if (A, R) in rel:
                        found.add(rel[(A, R)])
                    else:
                        bad2 += 1
    return bad1, bad2, found == set(rel.values())


for sym in (False, True):
    rnd = random.Random(5)
    print("Lambda_* = Lambda u (-Lambda)" if sym else "Lambda_* = Lambda")
    for J, reps in ((1, 60), (2, 30), (3, 12), (4, 3 if sym else 5)):
        good, exc = 0, []
        for _ in range(reps):
            par, M = [], Fr(1)
            for _ in range(J):
                g = Fr(rnd.choice([-1, 1]) * rnd.randint(300, 1500), 17389)
                al = Fr(rnd.randint(5, 20), 40) + Fr(1, rnd.randint(50, 90))
                xi = 1 + (M - g) / al
                par.append((xi, g))
                M += (M - g) / (xi * (xi - 1))
            r = check(par, sym)
            if r == (0, 0, True):
                good += 1
            else:
                exc.append(([(str(x), str(g)) for x, g in par], r))
        print(f"  J={J}: {good} points with (C1) and (C2), {len(exc)} exceptional", exc[:3], flush=True)
