"""AUDITOR1: exact local densities for (m,n) = (5,4) and the local bound of Lemma 2(c)-(d).

Ground truth: A(I_5,T) by exhaustive count (rep5.c); M_2(T) by exhaustive count mod 4/8 (alpha2_54.c).
The genus of I_5 has one class, so Siegel's formula (Theorem S, epsilon = 1/2 for m = n+1) reads
    A(I_5,T) = (4 pi^6/3) * prod_p alpha_p(T) = 1024 * alpha_2(T) * prod_{p | det T, p odd} alpha_p(T)/((1-p^-2)(1-p^-4)),
using alpha_p = (1-p^-2)(1-p^-4) for p not dividing 2 det T (Lemma 2(b)).

Checks:
 (S) Siegel normalisation + Lemma 2(a) at p = 2: if o_2(det T) <= 1 (all solutions primitive, so
     alpha_2 = 2^{n-2D} M_2 = M_2/2^16) and the odd part q_1...q_s of det T is squarefree (alpha_q = 2 or 0 times
     the good factor, from the hyperplane count of Sec. 2.2), then A = (M_2/64) * prod_q c_q with
     c_q = 2 if -C_ii is a nonzero square mod q for a principal 3x3 minor C_ii != 0 mod q, else 0.  Exact equality.
 (L2) det T = 2^k: alpha_2 = A/1024 exactly; compare with s_2(T) (subgroups of Z_2^4/T Z_2^4, Birkhoff) and with
     C_2 s_2(T), C_2 = 2^24 (Lemma 2(c)), and with 2^{Phi_4}.
 (Lp) det T = p^k * (unit or 2 x unit at 2), p odd: alpha_p = 64 A (1-p^-2)(1-p^-4) / M_2; compare with C_p s_p(T),
     C_p = 32.
 (G)  global: max A/(g1 g3) and max A/(g1 g3 d(det)^2) over all tested T (Cor. 2.6(i)).
Run: python3 local54.py   (needs /tmp/rep5_aud1 and /tmp/alpha2_54_aud1, built by run_local54.sh)
"""
import math
import random
import subprocess
from fractions import Fraction
from itertools import combinations

from sympy import factorint, divisor_count, legendre_symbol

from subgroups_birkhoff import num_subgroups

MAXN = 200


def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return sum((-1) ** j * M[0][j] * det([r[:j] + r[j + 1:] for r in M[1:]]) for j in range(n))


def gk(T, k):
    g = 0
    n = len(T)
    for R in combinations(range(n), k):
        for C in combinations(range(n), k):
            g = math.gcd(g, det([[T[r][c] for c in C] for r in R]))
    return abs(g)


def vp(x, p):
    x = abs(x)
    if x == 0:
        return 10 ** 9
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def elem_divisors(T, p, G):
    """p-adic elementary divisor exponents e_1 <= ... <= e_n from determinantal divisors G = [g_1..g_n]."""
    out, prev = [], 0
    for g in G:
        v = vp(g, p)
        out.append(v - prev)
        prev = v
    return out


def gram(X):
    n = len(X[0])
    return [[sum(X[r][i] * X[r][j] for r in range(len(X))) for j in range(n)] for i in range(n)]


def upper(T):
    return " ".join(str(T[i][j]) for i in range(4) for j in range(i, 4))


def run(prog, Ts):
    inp = "\n".join(upper(T) for T in Ts) + "\n"
    out = subprocess.run([prog], input=inp, capture_output=True, text=True, check=True).stdout.split()
    return [int(x) for x in out]


def families(rng):
    Ts = {}

    def add(T, tag):
        if max(T[i][i] for i in range(4)) > MAXN:
            return
        d = det(T)
        if d <= 0:
            return
        key = tuple(tuple(r) for r in T)
        Ts.setdefault(key, tag)

    for _ in range(2500):
        X = [[rng.randint(-2, 2) for _ in range(4)] for _ in range(5)]
        add(gram(X), "random2")
    for _ in range(1500):
        X = [[rng.randint(-3, 3) for _ in range(4)] for _ in range(5)]
        add(gram(X), "random3")
    for _ in range(300):
        X = [[rng.randint(-1, 1) for _ in range(4)] for _ in range(5)]
        T0 = gram(X)
        for t in (2, 3, 4, 5, 8, 9, 16, 25, 27):
            add([[t * x for x in r] for r in T0], f"scaled{t}")
    for p in (2, 3, 5):
        for _ in range(600):
            Y = [[rng.randint(-1, 1) for _ in range(4)] for _ in range(5)]
            G = [[0] * 4 for _ in range(4)]
            for i in range(4):
                G[i][i] = p ** rng.choice([0, 0, 1, 1, 2, 3])
                for j in range(i + 1, 4):
                    G[i][j] = rng.randint(0, p ** 2)
            X = [[sum(Y[r][k] * G[k][j] for k in range(4)) for j in range(4)] for r in range(5)]
            add(gram(X), f"YG{p}")
    for _ in range(300):
        X3 = [[rng.randint(-2, 2) for _ in range(3)] for _ in range(5)]
        M = gram(X3)
        if det(M) <= 0:
            continue
        for k in range(1, 30):
            add([M[0] + [0], M[1] + [0], M[2] + [0], [0, 0, 0, k]], "M+k")
    return Ts


def main():
    rng = random.Random(1811)
    fam = families(rng)
    Ts = [[list(r) for r in key] for key in fam]
    tags = list(fam.values())
    A = run("/tmp/rep5_aud1", Ts)
    M2 = run("/tmp/alpha2_54_aud1", Ts)
    print(f"{len(Ts)} positive definite T (diag <= {MAXN}); {sum(a > 0 for a in A)} with A > 0")
    nS = nS_ok = 0
    L2rows, Lprows = [], []
    worstG, worstGd = (0, None), (0, None)
    for T, a, m2, tag in zip(Ts, A, M2, tags):
        D = det(T)
        G = [gk(T, k) for k in range(1, 5)]
        g1, g3 = G[0], G[2]
        fac = factorint(D)
        e2 = fac.get(2, 0)
        odd = {q: e for q, e in fac.items() if q != 2}
        if a > 0:
            r = Fraction(a, g1 * g3)
            if r > worstG[0]:
                worstG = (r, (tag, T, a, g1, g3, D))
            rd = Fraction(a, g1 * g3 * int(divisor_count(D)) ** 2)
            if rd > worstGd[0]:
                worstGd = (rd, (tag, T, a, g1, g3, D))
        if e2 <= 1 and all(e == 1 for e in odd.values()):
            nS += 1
            pred = Fraction(m2, 64)
            for q in odd:
                cq = 0
                for i in range(4):
                    Cii = det([[T[r][c] for c in range(4) if c != i] for r in range(4) if r != i])
                    if Cii % q:
                        cq = 2 if legendre_symbol((-Cii) % q, q) == 1 else 0
                        break
                pred *= cq
            if pred == a:
                nS_ok += 1
            else:
                print("  SIEGEL MISMATCH", tag, T, "A =", a, "pred =", pred)
        if not odd and e2 >= 1 and a > 0:
            al2 = Fraction(a, 1024)
            e = elem_divisors(T, 2, G)
            s2 = num_subgroups(sorted(e), 2)
            phi = 2 * e[0] + e[1] + e[2]
            L2rows.append((al2 / s2, al2, s2, phi, e, tag, T))
        if e2 <= 1 and len(odd) == 1 and a > 0 and m2 > 0:
            (p, k), = odd.items()
            if k >= 1:
                alp = Fraction(64 * a, m2) * (1 - Fraction(1, p * p)) * (1 - Fraction(1, p ** 4))
                e = elem_divisors(T, p, G)
                sp = num_subgroups(sorted(e), p)
                phi = 2 * e[0] + e[1] + e[2]
                Lprows.append((alp / sp, alp, sp, phi, p, e, tag, T))
    print(f"(S) Siegel normalisation + p=2 device: {nS_ok}/{nS} exact matches A = (M_2/64) prod c_q")
    L2rows.sort(key=lambda r: -r[0])
    print(f"(L2) det T = 2^k, k >= 1: {len(L2rows)} matrices; max alpha_2/s_2 = {float(L2rows[0][0]):.4f}"
          f" (Lemma 2(c) allows C_2 = 2^24); max alpha_2 = {float(max(r[1] for r in L2rows)):.3f};"
          f" max alpha_2/2^Phi4 = {max(float(r[1]) / 2 ** r[3] for r in L2rows):.4f}")
    for r in L2rows[:5]:
        print(f"     alpha_2={r[1]} ({float(r[1]):.4f}) s_2={r[2]} Phi4={r[3]} e={r[4]} {r[5]}")
    big = sorted(L2rows, key=lambda r: -r[1])[:3]
    for r in big:
        print(f"     largest alpha_2: {r[1]} ({float(r[1]):.3f}) s_2={r[2]} 2^Phi4={2 ** r[3]} e={r[4]} {r[5]}")
    Lprows.sort(key=lambda r: -r[0])
    for p in (3, 5, 7, 11, 13):
        rows = [r for r in Lprows if r[4] == p]
        if not rows:
            continue
        print(f"(Lp) p={p}: {len(rows)} matrices with det = p^k (x 2^{{0,1}}); max alpha_p/s_p = {float(rows[0][0]):.4f}"
              f" (Lemma 2(c) allows C_p = 32); max alpha_p = {float(max(r[1] for r in rows)):.3f};"
              f" max e = {max(sum(r[5]) for r in rows)}")
        for r in rows[:3]:
            print(f"     alpha_p={r[1]} ({float(r[1]):.4f}) s_p={r[2]} Phi4={r[3]} e={r[5]} {r[6]}")
    print(f"(G) max A/(g1 g3) = {float(worstG[0]):.1f} at {worstG[1][0]} A={worstG[1][2]} g1={worstG[1][3]} "
          f"g3={worstG[1][4]} det={worstG[1][5]}")
    print(f"    max A/(g1 g3 d(det)^2) = {float(worstGd[0]):.2f} at {worstGd[1][0]} A={worstGd[1][2]} "
          f"g1={worstGd[1][3]} g3={worstGd[1][4]} det={worstGd[1][5]}")


if __name__ == "__main__":
    main()
