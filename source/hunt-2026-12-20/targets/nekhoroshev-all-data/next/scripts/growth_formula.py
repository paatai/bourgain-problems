"""Sanity check for GROWTH.md, formula (2.3) (floating point; not used in the proof).

R(a)_n is computed by brute force from the definition (2.1) for a chain with random parameters and random complex
amplitudes, for Lambda_* = Lambda (nu=1) and for Lambda_* = Lambda u (-Lambda), a_{-n} = eps a_n (nu=2), and compared
with (2.3).  Printed: largest relative difference, and the largest |R(a)_n| outside Lambda_*.
"""
import random
from fractions import Fraction as Fr
from math import gcd


def chain(J, rnd):
    M, low = [Fr(1)], []
    for _ in range(J):
        g = Fr(rnd.choice([-1, 1]) * rnd.randint(300, 1500), 17389)
        al = Fr(rnd.randint(5, 20), 40) + Fr(1, rnd.randint(50, 90))
        xi = 1 + (M[-1] - g) / al
        P = M[-1] - g
        a, b = P / (xi - 1), -P / xi
        low.append((g + a, g + b, g))
        M.append(M[-1] + a + b)
    d = 1
    for v in [y for t in low for y in t] + M:
        d = d * v.denominator // gcd(d, v.denominator)
    return [int(d * v) for v in M], [tuple(int(d * v) for v in t) for t in low]


def brute(a):
    L = list(a)
    bysq = {}
    for i in L:
        for j in L:
            bysq.setdefault((i + j), []).append((i, j))
    out = {}
    trip = [(x, y, w, x + y + w, x * x + y * y + w * w, a[x] * a[y] * a[w]) for x in L for y in L for w in L]
    for s, prs in bysq.items():
        for (x, y, w, S, Q, v) in trip:
            n = S - s
            q = Q - n * n
            for (i, j) in prs:
                if i * i + j * j == q:
                    out[n] = out.get(n, 0) + v * (a[i] * a[j]).conjugate()
    return out


rnd = random.Random(11)
for J in (1, 2):
    for nu, eps in ((1, 1), (2, 1), (2, -1)):
        M, low = chain(J, rnd)
        c = lambda: complex(rnd.uniform(-1, 1), rnd.uniform(-1, 1))
        a = {n: c() for n in M + [y for t in low for y in t]}
        if nu == 2:
            a.update({-n: eps * v for n, v in list(a.items())})
        R = brute(a)
        p1 = sum(abs(v) ** 2 for v in a.values())
        p2 = sum(abs(v) ** 4 for v in a.values())
        om = lambda y: 6 * p1 ** 2 - 3 * p2 - 6 * p1 * abs(y) ** 2 + 4 * abs(y) ** 4
        z = [a[m] for m in M]
        G = [0] + [a[t[0]] * a[t[1]] * a[t[2]].conjugate() ** 2 for t in low] + [0]
        F = {}
        for j in range(J + 1):
            F[M[j]] = om(z[j]) * z[j] + 6 * G[j] * (z[j - 1] if j else 0) + 6 * complex(G[j + 1]).conjugate() * (z[j + 1] if j < J else 0)
        for r in range(1, J + 1):
            B, C, D = (a[y] for y in low[r - 1])
            t = z[r] * z[r - 1].conjugate()
            F[low[r - 1][0]] = om(B) * B + 6 * t * D ** 2 * C.conjugate()
            F[low[r - 1][1]] = om(C) * C + 6 * t * D ** 2 * B.conjugate()
            F[low[r - 1][2]] = om(D) * D + 12 * t.conjugate() * B * C * D.conjugate()
        err = max(abs(F[n] - R[n]) / abs(R[n]) for n in F)
        out = max([abs(v) for n, v in R.items() if n not in a] + [0])
        print(f"J={J} nu={nu} eps={eps:+d}: relative difference {err:.1e}, outside Lambda_* {out:.1e}", flush=True)
