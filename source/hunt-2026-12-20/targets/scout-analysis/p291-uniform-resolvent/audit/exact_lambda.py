#!/usr/bin/env python3
"""Auditor's own check of Section 4 of CONSTRUCTOR.md in exact arithmetic.

exact_sums.c gives, by counting, the exact integers S_M(l) for all l and N_M.  Here the following is tested with Fractions:

 A. formula (4.2) for even n (value of N_s, values of S_s(l) and their multiplicities), and N_s, |S_s| for odd n;
 B. N_{s^2} = s^4 + s^3 - s^2 for n = 3;
 C. the inequalities of Lemma 5, in the exact form obtained by clearing the exponent 2/p:
        n = 3 (p = 6):  Lambda^3 = sum S^6 / (N^3 M^6)
        n = 4 (p = 4):  Lambda^2 = sum S^4 / (N^2 M^6)
        n = 6 (p = 3):  Lambda^3 = (sum |S|^3)^2 / (N^3 M^15)
    for n = 8 (p = 8/3), n = 5 (p = 10/3), n = 7 (p = 14/5) the value of Lambda is computed with 40 digits;
 D. Lambda(15) = Lambda(3) Lambda(5) (exact for n = 3, 4, 6).
"""
import subprocess, sys, os, time
from fractions import Fraction as F
from mpmath import mp, mpf

mp.dps = 40
HERE = os.path.dirname(os.path.abspath(__file__))
EXE = "/tmp/p291_exact_sums"
subprocess.check_call(["gcc", "-O3", "-march=native", "-o", EXE, os.path.join(HERE, "exact_sums.c")])


def table(n, M, coef=None, full=None):
    coef = coef or [1] * n
    if full is None:
        full = 1 if M <= 15 else 0
    out = subprocess.check_output([EXE, str(n), str(M), str(full)] + [str(c) for c in coef], text=True).split("\n")
    N = int(out[0].split("N=")[1].split()[0])
    tot = int(out[0].split("total_l=")[1])
    assert tot == M**n
    d = {}
    for line in out[1:]:
        if line.strip():
            s, m = line.split()
            d[int(s)] = d.get(int(s), 0) + int(m)
    assert sum(d.values()) == M**n
    # two exact identities that every correct table satisfies (inversion at b = 0, and Parseval)
    assert sum(s * m for s, m in d.items()) == M**n          # sum_l S(l) = M^n 1_{0 in C_M}
    assert sum(s * s * m for s, m in d.items()) == M**n * N  # Parseval
    return N, d


def lam_float(n, M, N, d):
    p = mpf(2 * n) / (n - 2)
    tot = sum(m * (mpf(abs(s)) / N) ** p for s, m in d.items() if s != 0)
    return tot ** (mpf(2) / p) * mpf(N) / mpf(M) ** (n - 1)


def lam_exact_power(n, M, N, d):
    """(e, value) with Lambda^e = value exactly."""
    if n == 3:
        return 3, F(sum(m * s**6 for s, m in d.items()), N**3 * M**6)
    if n == 4:
        return 2, F(sum(m * s**4 for s, m in d.items()), N**2 * M**6)
    if n == 6:
        return 3, F(sum(m * abs(s) ** 3 for s, m in d.items()) ** 2, N**3 * M**15)
    return None


def is_prime(m):
    return m > 1 and all(m % q for q in range(2, int(m**0.5) + 1))


ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    return "ok" if cond else "FAIL"


jobs = {
    3: [3, 5, 7, 11, 13, 9, 25, 49, 121, 15],
    4: [3, 5, 7, 11, 13, 9, 25, 49, 15],
    5: [3, 5, 7, 11, 13, 9, 25, 49, 27, 15],
    6: [3, 5, 7, 11, 13, 17, 19, 9, 25, 49, 15],
    7: [3, 5, 7, 11, 9, 25, 27],
    8: [3, 5, 7, 11, 13, 9, 25],
}
if len(sys.argv) > 1:
    keep = [int(x) for x in sys.argv[1].split(",")]
    jobs = {n: jobs[n] for n in keep}

for n, Ms in jobs.items():
    print(f"\nn = {n}, p = 2n/(n-2) = {F(2*n, n-2)}")
    store = {}
    for M in Ms:
        t0 = time.time()
        N, d = table(n, M)
        L = lam_float(n, M, N, d)
        store[M] = (N, d)
        msg = []
        if is_prime(M):
            s = M
            leg = 1 if s % 4 == 1 else -1  # (-1/s)
            if n % 2 == 0:
                chi = leg ** (n // 2)
                Ns = s ** (n - 1) + chi * (s - 1) * s ** (n // 2 - 1)
                pred = {}
                for val, mult in ((Ns, 1), (chi * (s - 1) * s ** (n // 2 - 1), Ns - 1), (-chi * s ** (n // 2 - 1), s**n - Ns)):
                    pred[val] = pred.get(val, 0) + mult
                msg.append("(4.2) " + check("4.2", N == Ns and d == pred))
            else:
                Ns = s ** (n - 1)
                h = s ** ((n - 1) // 2)
                absd = {}
                for v, m in d.items():
                    absd[abs(v)] = absd.get(abs(v), 0) + m
                pred = {Ns: 1, 0: Ns - 1, h: s**n - Ns}
                msg.append("N_s, |S_s| " + check("odd", N == Ns and absd == pred))
        r = round(M**0.5)
        if n == 3 and r * r == M:
            s = r
            msg.append("N_{s^2} " + check("N9", N == s**4 + s**3 - s**2))
            e, v = lam_exact_power(n, M, N, d)
            msg.append("5(a) " + check("5a", v >= (1 + F(1, s) - F(1, s * s)) ** e))
        if n == 4 and is_prime(M):
            e, v = lam_exact_power(n, M, N, d)
            msg.append("5(b) " + check("5b", v >= (1 + F(1, M) - F(1, M * M)) ** e))
        if n >= 6 and n % 2 == 0 and is_prime(M):
            bound = (1 + F(1, 12 * M)) * (1 - F(1, M * M))
            if n == 6:
                e, v = lam_exact_power(n, M, N, d)
                c = v >= bound**e
            else:
                c = L > mpf(bound.numerator) / bound.denominator
            msg.append("5(c) " + check("5c", c))
        if M == 15 and lam_exact_power(n, M, N, d):
            e, v = lam_exact_power(n, 15, *store[15])
            _, v3 = lam_exact_power(n, 3, *store[3])
            _, v5 = lam_exact_power(n, 5, *store[5])
            msg.append("Lambda(15)=Lambda(3)Lambda(5) exactly " + check("mult", v == v3 * v5 and store[15][0] == store[3][0] * store[5][0]))
        ex = lam_exact_power(n, M, N, d)
        exs = ""
        if ex and M <= 9:
            exs = f"  Lambda^{ex[0]} = {ex[1]}"
        first = L / (mpf(N) / mpf(M) ** (n - 1))
        print(f"  M={M:4d}  N={N:<12d} Lambda={mp.nstr(L, 8):<12s} (first factor {mp.nstr(first, 8)}, density {mp.nstr(mpf(N)/mpf(M)**(n-1), 8)})"
              f"  values of S: {len(d)}  [{'; '.join(msg)}]{exs}  ({time.time()-t0:.1f}s)", flush=True)
print("\nALL CHECKS PASSED" if ok else "\nSOME CHECK FAILED")
