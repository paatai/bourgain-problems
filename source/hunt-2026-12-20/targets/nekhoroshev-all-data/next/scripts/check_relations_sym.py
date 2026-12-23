"""Brute force check of Lemma 9' of SYMMETRIC.md at random rational points (sanity check, not used in the proof).

Chain with shift: M_0 = 1, alpha_j = M_{j-1}/(xi_j-1), beta_j = -M_{j-1}/xi_j, M_j = M_{j-1}+alpha_j+beta_j,
x_l = D (f_l + s), m_j = D (M_j + s), X = {+-x_l} (4J+2 numbers).  Exact integer arithmetic.
Also prints the coupling matrix A = (a_ji).
"""
import random
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations_with_replacement as cwr
from math import factorial, gcd


def orders(A):
    r = factorial(len(A))
    for k in Counter(A).values():
        r //= factorial(k)
    return r


def chain(xis, s):
    M = [Fr(1)]
    f = {(0, 0): Fr(0)}
    for j, x in enumerate(xis, 1):
        a, b = M[-1] / (x - 1), -M[-1] / x
        f[(j, 1)], f[(j, 2)] = a, b
        M.append(M[-1] + a + b)
    D = 1
    for v in list(f.values()) + M + [s]:
        D = D * v.denominator // gcd(D, v.denominator)
    return D, {l: int((v + s) * D) for l, v in f.items()}, [int((v + s) * D) for v in M]


def by_sums(X, l):
    out = {}
    for A in cwr(X, l):
        out.setdefault((sum(A), sum(a * a for a in A)), []).append(A)
    return out


def check(xis, s, q):
    D, x, m = chain(xis, s)
    J = len(xis)
    X = sorted(set(x.values()) | set(-v for v in x.values()))
    XS = set(X)
    size = (q + 1) * max(X) ** 2 < m[0] ** 2
    distinct = len(X) == 4 * J + 2 and not set(m) & XS
    sums = {l: by_sums(X, l) for l in range(0, 2 * q + 2)}
    bad0 = sum(any(t[0] == m[J] for t in sums[l]) for l in range(1, 2 * q + 2))
    bad1 = nrel = 0
    for l in range(1, 2 * q + 1):
        for (s1, t1), As in sums[l].items():
            for (s2, t2), Bs in sums[l - 1].items():
                n = s1 - s2
                if n * n == t1 - t2:
                    for A in As:
                        for B in Bs:
                            nrel += 1
                            bad1 += Counter(A) != Counter(B + (n,))
    bad2 = n2 = 0
    a = [[0] * (J + 1) for _ in range(J + 1)]
    for j in range(J + 1):
        for (s1, t1), As in sums[q].items():
            for (s2, t2), Bs in sums[q].items():
                n = m[j] + s2 - s1
                if n in XS or n * n != m[j] ** 2 + t2 - t1:
                    continue
                for A in As:
                    for B in Bs:
                        n2 += 1
                        if n not in m:
                            bad2 += 1
                            continue
                        i = m.index(n)
                        low = [x[(r, c)] for r in range(min(i, j) + 1, max(i, j) + 1) for c in (1, 2)]
                        zero = [x[(0, 0)]] * (2 * abs(i - j))
                        eA, eB = (Counter(low), Counter(zero)) if i <= j else (Counter(zero), Counter(low))
                        CA, CB = Counter(A), Counter(B)
                        ok = all(CA[z] >= eA[z] for z in eA) and all(CB[z] >= eB[z] for z in eB)
                        CA.subtract(eA)
                        CB.subtract(eB)
                        ok = ok and +CA == +CB and sum(CA.values()) == q - 2 * abs(i - j)
                        bad2 += not ok
                        a[j][i] += (q + 1) * orders(A) * orders(B)
    return dict(distinct=distinct, size=size, R0=bad0, R1=bad1, R2=bad2, relations=(nrel, n2)), a


rnd = random.Random(3)
for q, J, reps in ((2, 1, 30), (2, 2, 20), (2, 3, 3), (3, 1, 20), (3, 2, 2), (4, 1, 6)):
    good, A, fails = 0, None, []
    while good + len(fails) < reps:
        xis, M = [], Fr(1)
        s = Fr(rnd.randint(300, 900), 17389)
        for _ in range(J):
            al = Fr(rnd.randint(7, max(8, int(40 * 0.85 / (q + 1) ** 0.5))), 40) + Fr(1, rnd.randint(50, 90))
            xi = 1 + M / al
            xis.append(xi)
            M += M / (xi - 1) - M / xi
        r, a = check(xis, s, q)
        if not r["size"]:
            continue
        if r["distinct"] and not (r["R0"] or r["R1"] or r["R2"]):
            good += 1
            assert A is None or A == a, "matrix depends on the point"
            A = a
        else:
            fails.append((str(s), [str(z) for z in xis], r))
    print(f"q={q} J={J}: good points {good}, exceptional points {len(fails)}; relations {r['relations']}; A={A}", flush=True)
    for f in fails[:3]:
        print("   exceptional:", f)
