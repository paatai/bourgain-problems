#!/usr/bin/env python3
"""Kenyon's variant (b) / Lucas (ANZIAM J. 45(E), 2004) conjecture, numerically.

R_A = rationals y in (0,1) whose standard continued fraction [0; a_1..a_n] (a_n >= 2) has all
a_i <= A.  For a target rational x = b/q in (0,1) count unordered representations
    x = y + z          ("plain")     or
    x + 1 = y + z  or  x = y  or  x - y in Z   ("mod 1", i.e. x in F'(A) + F'(A) with
                                    F'(A) = Z + (R_A u {0}) as in Lucas)
with y, z in R_A and min(den y, den z) <= V.  Enumeration of y is exhaustive up to V, so a
count of 0 means "no representation with a summand of denominator <= V".

Usage: python3 lucas_variant.py A V QT [mode]   (mode = mod1 | plain; targets: all reduced b/q, q <= QT)
"""
import sys
import math
import numpy as np


def enum_RA(A, V):
    """All (u, v) with u/v in R_A, v <= V (standard expansion, last partial quotient >= 2)."""
    out_u, out_v = [], []
    stack = [(0, 1, 1, 0)]  # (p_k, q_k, p_{k-1}, q_{k-1}) with p_0/q_0 = 0/1
    while stack:
        p, qq, pp, qp = stack.pop()
        for a in range(1, A + 1):
            pn, qn = a * p + pp, a * qq + qp
            if qn > V:
                break
            if a >= 2:
                out_u.append(pn)
                out_v.append(qn)
            stack.append((pn, qn, p, qq))
    return np.array(out_u, dtype=np.int64), np.array(out_v, dtype=np.int64)


def in_RA(num, den, A):
    """Vectorised test: 0 < num < den and num/den in R_A."""
    num = num.copy()
    den = den.copy()
    ok = (num > 0) & (num < den)
    alive = ok.copy()
    while alive.any():
        idx = np.nonzero(alive)[0]
        n, d = num[idx], den[idx]
        a = d // n
        r = d - a * n
        bad = a > A
        ok[idx[bad]] = False
        den[idx] = n
        num[idx] = r
        alive[idx] = (r > 0) & ~bad
    return ok


def count_reps(b, q, U, Vd, A, mode):
    total = 0
    shifts = [0, 1] if mode == "mod1" else [0]
    for s in shifts:
        zn = (b + s * q) * Vd - q * U
        zd = q * Vd
        ok = in_RA(zn, zd, A)
        if not ok.any():
            continue
        g = np.gcd(zn[ok], zd[ok])
        zden = zd[ok] // g
        yden = Vd[ok]
        yv = U[ok] / Vd[ok]
        zv = zn[ok] / zd[ok]
        keep = (yden < zden) | ((yden == zden) & (yv <= zv + 1e-15))
        total += int(keep.sum())
    if mode == "mod1":
        mx = 0
        n, d = b, q
        while n:
            a = d // n
            mx = max(mx, a)
            n, d = d - a * n, n
        if mx <= A:
            total += 1  # x itself in R_A (other summand an integer)
    return total


def main():
    A, V, QT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    mode = sys.argv[4] if len(sys.argv) > 4 else "mod1"
    U, Vd = enum_RA(A, V)
    print("A=%d V=%d |R_A(V)|=%d mode=%s" % (A, V, len(U), mode))
    targets = [(b, q) for q in range(2, QT + 1) for b in range(1, q) if math.gcd(b, q) == 1]
    if mode == "plain":
        targets = [(b + q, q) for (b, q) in targets] + targets
    extra = [(46, 51), (13, 12)] if A == 4 else []
    zero = []
    counts = {}
    for (b, q) in targets + extra:
        c = count_reps(b, q, U, Vd, A, mode)
        counts[(b, q)] = c
        if c == 0:
            zero.append((b, q))
    cs = np.array([counts[t] for t in targets])
    print("targets: %d  with >=1 rep: %d  min=%d  median=%.0f" % (
        len(targets), int((cs > 0).sum()), cs.min(), np.median(cs)))
    if extra:
        print("Lucas examples:", {"%d/%d" % t: counts[t] for t in extra})
    print("targets with no representation (first 40):", ["%d/%d" % t for t in zero[:40]])
    worst = sorted(targets, key=lambda t: counts[t])[:10]
    print("fewest representations:", ["%d/%d:%d" % (t[0], t[1], counts[t]) for t in worst])


if __name__ == "__main__":
    main()
