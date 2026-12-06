"""Evidence for the Core Lemma (Lemma 4) of CONSTRUCTOR.md, d = 3 and d = 2.

d = 3: M = [[lam,-a,-b],[-a,2a,c],[-b,c,2b]] positive definite (1 <= a,b < L, |c| < 2L),
       B = {u = (-a4, g, g') : 1 <= a4 < L, |g|,|g'| < 2L},  R = 3L.
       S_off = sum over u in B with (adj(M)u)_1 != 0 of gcd(det M, adj(M)u) = [Z^3 : MZ^3 + Zu].
       Lemma 4 bound: C_3 R^3 g_2(M) d(det M), C_3 = (4pi/3)(1+9/2)^3.
d = 2: M2 = [[lam,-a],[-a,2a]], u' = (-b, c), 1 <= b < L, |c| < 2L, R = sqrt(5) L,
       S_off = sum over c != 2b of gcd(det M2, adj(M2)u'); bound 9 pi R^2 g_1(M2) d(det M2).
Prints the worst ratio S_off / bound (Lemma 4 needs <= 1) and the normalized size
S_off / (|B| g_{d-1}(M) d(det M)), plus the on-plane sum for comparison.
Run: python3 core_lemma_check.py
"""
import math
import random
import numpy as np
from sympy import divisor_count

C3 = 4 * math.pi / 3 * (1 + 9 / 2) ** 3
C2 = math.pi * (1 + 2) ** 2


def g2_of(M):
    m = []
    for r in ((0, 1), (0, 2), (1, 2)):
        for c in ((0, 1), (0, 2), (1, 2)):
            m.append(M[r[0]][c[0]] * M[r[1]][c[1]] - M[r[0]][c[1]] * M[r[1]][c[0]])
    g = 0
    for x in m:
        g = math.gcd(g, x)
    return g


def adj3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return [[e * i - f * h, c * h - b * i, b * f - c * e],
            [f * g - d * i, a * i - c * g, c * d - a * f],
            [d * h - e * g, b * g - a * h, a * e - b * d]]


def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def check3(lam, L, trials, rng):
    a4 = np.arange(1, L)
    g = np.arange(-2 * L + 1, 2 * L)
    U = np.array(np.meshgrid(-a4, g, g, indexing="ij")).reshape(3, -1)
    worst, norm_max, out = 0.0, 0.0, []
    for _ in range(trials):
        while True:
            a, b = rng.randrange(1, L), rng.randrange(1, L)
            c = rng.randrange(-2 * L + 1, 2 * L)
            M = [[lam, -a, -b], [-a, 2 * a, c], [-b, c, 2 * b]]
            if 4 * a * b - c * c > 0 and det3(M) > 0:
                break
        D = det3(M)
        A = np.array(adj3(M), dtype=np.int64)
        V = A @ U
        gg = np.gcd(np.gcd(np.gcd(V[0], V[1]), V[2]), D)
        off = V[0] != 0
        S_off = int(gg[off].sum())
        S_on = int(gg[~off].sum())
        g2 = g2_of(M)
        dd = int(divisor_count(D))
        bound = C3 * (3 * L) ** 3 * g2 * dd
        worst = max(worst, S_off / bound)
        nm = S_off / (U.shape[1] * g2 * dd)
        norm_max = max(norm_max, nm)
        out.append((S_off, S_on, U.shape[1], g2, dd))
    return worst, norm_max, out


def check2(lam, L):
    b = np.arange(1, L)
    c = np.arange(-2 * L + 1, 2 * L)
    Bb, Cc = np.meshgrid(b, c, indexing="ij")
    Bb, Cc = Bb.ravel(), Cc.ravel()
    worst, norm_max = 0.0, 0.0
    for a in range(1, L):
        D = a * (2 * lam - a)
        v1 = a * (Cc - 2 * Bb)
        v2 = lam * Cc - a * Bb
        gg = np.gcd(np.gcd(v1, v2), D)
        off = v1 != 0
        S_off = int(gg[off].sum())
        g1 = math.gcd(lam, a)
        dd = int(divisor_count(D))
        bound = C2 * 5 * L * L * g1 * dd
        worst = max(worst, S_off / bound)
        norm_max = max(norm_max, S_off / (len(Bb) * g1 * dd))
    return worst, norm_max


def exhaustive3(lam, L):
    """All M in the family (not a sample)."""
    a4 = np.arange(1, L)
    g = np.arange(-2 * L + 1, 2 * L)
    U = np.array(np.meshgrid(-a4, g, g, indexing="ij")).reshape(3, -1)
    worst, wM = 0.0, None
    nm_max = 0.0
    count = 0
    for a in range(1, L):
        for b in range(1, L):
            for c in range(-2 * L + 1, 2 * L):
                M = [[lam, -a, -b], [-a, 2 * a, c], [-b, c, 2 * b]]
                if 4 * a * b - c * c <= 0 or det3(M) <= 0:
                    continue
                count += 1
                D = det3(M)
                V = np.array(adj3(M), dtype=np.int64) @ U
                gg = np.gcd(np.gcd(np.gcd(V[0], V[1]), V[2]), D)
                S_off = int(gg[V[0] != 0].sum())
                g2 = g2_of(M)
                dd = int(divisor_count(D))
                r = S_off / (C3 * (3 * L) ** 3 * g2 * dd)
                nm_max = max(nm_max, S_off / (U.shape[1] * g2 * dd))
                if r > worst:
                    worst, wM = r, (a, b, c, g2, dd, S_off)
    return count, worst, wM, nm_max


def main():
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "exhaustive":
        for lam, L in ((720720, 8), (2 ** 12 * 3 ** 2, 8), (10007, 8), (5040, 10), (3 ** 9, 10)):
            cnt, w, wM, nm = exhaustive3(lam, L)
            print(f"exhaustive d=3 lam={lam} L={L}: {cnt} matrices, worst ratio={w:.2e} at "
                  f"(a,b,c,g2,d,S_off)={wM}, max S_off/(|B| g2 d)={nm:.3f}")
        return
    rng = random.Random(20261205)
    lams = [10007, 5040, 9240, 2 ** 13, 3 ** 8, 720720, 1081080, 4 * 3 ** 7, 30030 * 7]
    print("d=3 core lemma: lam, L, trials, worst S_off/bound, max S_off/(|B| g2 d)")
    w3 = 0.0
    for lam in lams:
        for L in (6, 12, 20):
            w, nm, out = check3(lam, L, 60, rng)
            w3 = max(w3, w)
            on_ratio = max(o[1] / max(1, o[0]) for o in out)
            print(f"  {lam:8d} {L:3d}  worst={w:.2e}  max_norm={nm:.3f}  max S_on/S_off={on_ratio:.1f}")
    print("d=2 core lemma: lam, L, worst S_off/bound, max S_off/(|B| g1 d)")
    w2 = 0.0
    for lam in lams:
        for L in (6, 12, 20, 40):
            w, nm = check2(lam, L)
            w2 = max(w2, w)
            print(f"  {lam:8d} {L:3d}  worst={w:.2e}  max_norm={nm:.3f}")
    print("OVERALL worst ratio d=3:", f"{w3:.2e}", " d=2:", f"{w2:.2e}", "(Lemma 4 needs <= 1)")


if __name__ == "__main__":
    main()
