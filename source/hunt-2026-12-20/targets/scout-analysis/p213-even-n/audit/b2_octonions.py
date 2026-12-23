#!/usr/bin/env python3
"""Exact checks for the audit of P213, second part: all coordinate restrictions of octonion multiplication.

For index sets I, J (|I| = |J| = n) the map (xi, eta) -> xi eta, xi in span e_I, eta in span e_J, has
|xi eta| = |xi||eta|, so the 8-dimensional space V_{I,J} of n x n matrices satisfies (N).
  1. n = 6, all 784 pairs: det = +-|c|^4 q(c), q a quadratic form.  (S) is decided by an exact rank that does
     not use the audited text (coefficient vectors of the maximal minors would be the paper's test; here rational
     singular elements give the lower bound and ker q the upper bound).  Compare with claim (a), (b), (c).
  2. n = 5, all 3136 pairs: same for odd n and the Addition.
  3. Under (N) a sign change of det forces an element of rank n-1 (remark of the auditor, Section 3.10 of AUDIT.md).
  4. NOTE.md (12:30 UTC, not the audited version), Theorem B for odd n.
"""
import itertools
import random

import b1_exact_lib as L
from b1_exact_lib import app, comb, det, null, rank, rref, T

random.seed(1222)
O = L.cd_table(3)


def quad_signature(q, d):
    """inertia of a quadratic form given by a dict of exponents, by exact congruence"""
    M = [[L.Fr(0)] * d for _ in range(d)]
    for e, c in q.items():
        idx = [i for i in range(d) for _ in range(e[i])]
        i, j = idx
        if i == j:
            M[i][i] += c
        else:
            M[i][j] += L.Fr(c, 2)
            M[j][i] += L.Fr(c, 2)
    pos = neg = 0
    act = list(range(d))
    while True:
        p = next((i for i in act if M[i][i] != 0), None)
        if p is None:
            pr = next(((i, j) for i in act for j in act if i < j and M[i][j] != 0), None)
            if pr is None:
                break
            i, j = pr
            for k in range(d):
                M[i][k] += M[j][k]
            for k in range(d):
                M[k][i] += M[k][j]
            p = i
        a = M[p][p]
        pos, neg = pos + (a > 0), neg + (a < 0)
        for i in act:
            if i != p and M[i][p] != 0:
                f = M[i][p] / a
                for k in range(d):
                    M[i][k] -= f * M[p][k]
                for k in range(d):
                    M[k][i] -= f * M[k][p]
        act.remove(p)
    return pos, neg


def divide_norm(p, d, times):
    """p / (|c|^2)^times, exact; None if not divisible"""
    for _ in range(times):
        p, q = dict(p), {}
        while p:
            e = max(p)                      # lexicographic leading term; leading term of |c|^2 is c_0^2
            if e[0] < 2:
                return None
            c = p[e]
            f = (e[0] - 2,) + e[1:]
            q[f] = c
            for k in range(d):
                g = tuple(x + 2 * (i == k) for i, x in enumerate(f))
                p[g] = p.get(g, 0) - c
                if p[g] == 0:
                    del p[g]
        p = q
    return p


def singular_sample(V, trials, target):
    """rational singular elements X (X xi = 0): dimension of their span, set of their ranks"""
    d, n = len(V), len(V[0])
    S, rk = [], set()
    for _ in range(trials):
        xi = [random.randint(-3, 3) for _ in range(n)]
        if not any(xi):
            continue
        ker = null(T([app(M, xi) for M in V]), d)
        for c in ker:
            S.append(c)
            rk.add(rank(comb(c, V)))
        S = rref(S)[0]
        if len(S) >= target:
            break
    return len(S), rk


print("== 1. n = 6, all 28^2 = 784 coordinate pairs")
stat = {}
bad = []
for I in itertools.combinations(range(8), 6):
    for J in itertools.combinations(range(8), 6):
        V = L.restriction(O, list(I), list(J))
        q = divide_norm(L.monomials(V), 8, 2)
        if q is None:
            bad.append((I, J, "det not divisible by |c|^4"))
            continue
        pos, neg = quad_signature(q, 8)
        indef = pos > 0 and neg > 0
        s, rk = singular_sample(V, 40, 8)
        upper = 8 if indef else 8 - pos - neg          # zero set of a semidefinite q is its kernel
        if not (s == upper):
            bad.append((I, J, pos, neg, s))
        if (5 in rk) != indef:
            bad.append((I, J, "rank 5", indef, rk))
        if not indef and any(r % 2 for r in rk):
            bad.append((I, J, "odd corank", rk))
        key = ("indefinite" if indef else "semidefinite", (max(pos, neg), min(pos, neg)), "span %d" % s, tuple(sorted(rk)))
        stat[key] = stat.get(key, 0) + 1
for k, v in sorted(stat.items()):
    print("    ", v, "pairs:", k[0], "q, signature", k[1], ",", k[2], ", ranks of the singular elements found", k[3])
L.check("(S) if and only if q is indefinite; if q is semidefinite all ranks found are even; an element of rank 5 is "
        "found if and only if q is indefinite", not bad, bad[:3] if bad else "")
L.check("112 pairs are not spanned, as in KILLER.md 1.7", sum(v for k, v in stat.items() if k[0] == "semidefinite") == 112)

print("== 2. n = 5, all 56^2 = 3136 coordinate pairs")
stat, bad = {}, []
for I in itertools.combinations(range(8), 5):
    for J in itertools.combinations(range(8), 5):
        V = L.restriction(O, list(I), list(J))
        s, rk = singular_sample(V, 25, 8)
        cub = None
        if s < 8:
            cub = divide_norm(L.monomials(V), 8, 1)
            lin = [k for k in range(8) if all(e[k] >= 1 for e in cub)]
            ok = len(lin) == 1
            if ok:
                k0 = lin[0]
                g = {tuple(x - (i == k0) for i, x in enumerate(e)): c for e, c in cub.items()}
                pos, neg = quad_signature(g, 8)
                g0 = {e: c for e, c in g.items() if e[k0] == 0}
                ok = (pos == 0 or neg == 0) and bool(g0) and 4 in rk and s == 7
                # Theorem B of NOTE.md: no singular element of odd rank
                ok = ok and not any(r % 2 for r in rk)
                for _ in range(15):
                    c = [random.choice((0, 0, 1, -1)) for _ in range(8)]
                    c[k0] = 0
                    ok = ok and rank(comb(c, V)) % 2 == 0
            if not ok:
                bad.append((I, J, s, rk))
        if 4 not in rk:
            bad.append((I, J, "no rank 4", rk))
        stat[(s, tuple(sorted(rk)))] = stat.get((s, tuple(sorted(rk))), 0) + 1
for k, v in sorted(stat.items()):
    print("    ", v, "pairs: span", k[0], ", ranks found", k[1])
L.check("not spanned: det = +-|c|^2 c_k g, g semidefinite, g != 0 on c_k = 0, rank 4 in Sigma_V, all ranks on Sigma_V even;"
        " every pair has an element of rank 4", not bad, bad[:3] if bad else "")
L.check("448 pairs are not spanned, as in KILLER.md 1.7", sum(v for k, v in stat.items() if k[0] < 8) == 448)

print("== 3. (N) and one element of corank 3 or 5: an element of rank n-1 is found as well")
H = L.cd_table(2)
V4 = L.restriction(H, range(4), range(4))
V6 = L.restriction(O, range(6), range(6))
for V0, n in ((V4, 4), (V6, 6)):
    for r in range(3, n, 2):
        good = True
        for _ in range(12):
            P, Q = L.rnd_inv(n, 2), L.rnd_inv(n, 2)
            D = [[int(i == j and i < n - r) for j in range(n)] for i in range(n)]
            V = V0 + [L.mul(L.mul(P, D), Q)]
            s, rk = singular_sample(V, 60, len(V))
            good &= s == len(V) and (n - 1) in rk
        L.check(f"n={n}, corank {r}: rank {n-1} occurs, V is spanned", good)

print("== 4. NOTE.md, Theorem B, odd n: V_0 + R M, M of odd rank < n, V_0 not spanned")
for name, V0, n in (("Im H", L.restriction(H, range(1, 4), range(1, 4)), 3),
                    ("octonions, I = J = {0,..,4}", L.restriction(O, range(5), range(5)), 5),
                    ("Im O", L.restriction(O, range(1, 8), range(1, 8)), 7)):
    s0, _ = singular_sample(V0, 25, len(V0))
    for m in range(1, n, 2):
        good = True
        for _ in range(8):
            P, Q = L.rnd_inv(n, 2), L.rnd_inv(n, 2)
            D = [[int(i == j and i < m) for j in range(n)] for i in range(n)]
            V = V0 + [L.mul(L.mul(P, D), Q)]
            s, rk = singular_sample(V, 60, len(V))
            good &= s == len(V)
        L.check(f"n={n} ({name}): before span {s0} of {len(V0)}; with M of rank {m}: spanned", good and s0 == len(V0) - 1)

print()
print("ALL CHECKS PASSED" if not L.FAIL else "FAILURES: " + "; ".join(L.FAIL))
