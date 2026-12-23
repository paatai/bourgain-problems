"""Brute force check of Lemma 9 (R0), (R1), (R2) at random rational points (sanity check, not used in the proof).

Chain: M_0 = 1, alpha_j = M_{j-1}/(xi_j-1), beta_j = -M_{j-1}/xi_j, M_j = M_{j-1}+alpha_j+beta_j.
Everything is multiplied by a common denominator, so the test is exact integer arithmetic.
Also prints the coupling matrix A = (a_ji) of Section 6.1.
"""
import random
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
from math import factorial, gcd


def orders(A):
    r = factorial(len(A))
    for k in Counter(A).values():
        r //= factorial(k)
    return r


def chain(xis):
    M = [Fr(1)]
    f = {(0, 0): Fr(0)}
    for j, x in enumerate(xis, 1):
        a, b = M[-1] / (x - 1), -M[-1] / x
        f[(j, 1)], f[(j, 2)] = a, b
        M.append(M[-1] + a + b)
    D = 1
    for v in list(f.values()) + M:
        D = D * v.denominator // gcd(D, v.denominator)
    return D, {l: int(v * D) for l, v in f.items()}, [int(v * D) for v in M]


def by_sums(X, l):
    out = {}
    for A in cwr(X, l):
        out.setdefault((sum(A), sum(a * a for a in A)), []).append(A)
    return out


def check(xis, q, verbose=False):
    D, x, m = chain(xis)
    J = len(xis)
    X = sorted(set(x.values()))
    L0 = max(abs(v) for v in X)
    res = {"distinct": len(X) == 2 * J + 1 and not set(m) & set(X), "size": (q + 1) * L0 * L0 < D * D}
    sums = {l: by_sums(X, l) for l in range(0, 2 * q + 1)}
    # R0: m_J = (sum of l elements) - (sum of l-1 elements) of X, 2l-1 <= 2q+1
    bad0 = 0
    for l in range(1, q + 2):
        S1 = {s for s, _ in sums[l]}
        S2 = {s for s, _ in sums[l - 1]}
        bad0 += sum((m[J] + s2) in S1 for s2 in S2)
    # R1: left l elements of X, right l-1 elements of X and n
    bad1 = 0
    nrel = 0
    for l in range(1, 2 * q + 1):
        for (s1, t1), As in sums[l].items():
            for (s2, t2), Bs in sums[l - 1].items():
                n = s1 - s2
                if n * n == t1 - t2:
                    for A in As:
                        for B in Bs:
                            nrel += 1
                            if Counter(A) != Counter(B + (n,)):
                                bad1 += 1
    # R2: right entries m_j and q elements B of X; left entries n' and q elements A of X (n' not in X)
    bad2 = 0
    n2 = 0
    a = [[0] * (J + 1) for _ in range(J + 1)]
    for j in range(J + 1):
        for (s1, t1), As in sums[q].items():
            for (s2, t2), Bs in sums[q].items():
                n = m[j] + s2 - s1
                if n in X or n * n != m[j] ** 2 + t2 - t1:
                    continue
                for A in As:
                    for B in Bs:
                        n2 += 1
                        if n not in m:
                            bad2 += 1
                            continue
                        i = m.index(n)
                        if i <= j:
                            eA = Counter(x[(r, c)] for r in range(i + 1, j + 1) for c in (1, 2))
                            eB = Counter({x[(0, 0)]: 2 * (j - i)}) if j > i else Counter()
                        else:
                            eB = Counter(x[(r, c)] for r in range(j + 1, i + 1) for c in (1, 2))
                            eA = Counter({x[(0, 0)]: 2 * (i - j)})
                        CA, CB = Counter(A), Counter(B)
                        ok = all(CA[z] >= eA[z] for z in eA) and all(CB[z] >= eB[z] for z in eB)
                        CA.subtract(eA)
                        CB.subtract(eB)
                        ok = ok and +CA == +CB and sum(CA.values()) == q - 2 * abs(i - j)
                        if not ok:
                            bad2 += 1
                        a[j][i] += (q + 1) * orders(A) * orders(B)
    # same side: right entries m_j, n', and q-1 elements; left q+1 elements of X
    bad3 = 0
    for j in range(J + 1):
        for (s1, t1) in sums[q + 1]:
            for (s2, t2) in sums[q - 1]:
                n = s1 - s2 - m[j]
                if n * n + m[j] ** 2 == t1 - t2:
                    bad3 += 1
    res.update(R0=bad0, R1=bad1, R2=bad2, same_side=bad3, relations=(nrel, n2))
    return res, a, D, X, m


if __name__ == "__main__":
    rnd = random.Random(7)
    print("fixed points used in the simulations")
    for xis, q in (((Fr(4),), 3), ((Fr(4), Fr(4)), 3)):
        r, a, D, X, m = check(xis, q)
        print(f"q={q} xi={[str(z) for z in xis]} D={D} X={X} m={m} {r} A={a}", flush=True)
    for q, J, reps in ((2, 1, 30), (2, 2, 30), (2, 3, 6), (3, 1, 30), (3, 2, 12), (4, 1, 20), (4, 2, 3)):
        good = bad = 0
        A = None
        fails = []
        while good + bad < reps:
            xis = []
            M = Fr(1)
            for _ in range(J):
                # alpha = M/(xi-1) close to a number in (1/6, 0.95/sqrt(q+1)), denominators up to 40
                al = Fr(rnd.randint(7, int(40 * 0.95 / (q + 1) ** 0.5)), 40) + Fr(1, rnd.randint(50, 90))
                xi = 1 + M / al
                xis.append(xi)
                M += M / (xi - 1) - M / xi
            r, a, D, X, m = check(tuple(xis), q)
            if not r["size"]:
                continue
            if r["distinct"] and not (r["R0"] or r["R1"] or r["R2"]):
                good += 1
                assert A is None or A == a, "matrix depends on the point"
                A = a
            else:
                bad += 1
                fails.append(([str(z) for z in xis], r))
            assert r["same_side"] == 0
        print(f"q={q} J={J}: good points {good}, exceptional points {bad}; A={A}", flush=True)
        for f in fails[:3]:
            print("   exceptional:", f)
