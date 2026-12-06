#!/usr/bin/env python3
"""ALT constructor checks for targets/monotone-pnt/ALT.md.

Part E (exact, integer arithmetic): every algebraic identity used in ALT.md, on random data.
Part L (floating point, NUMERICAL evidence only): von Mangoldt data for n <= 24.
Part R (floating point, NUMERICAL): Romanoff-type averages of the singular-series factor.

Conventions (as in ALT.md): x = sum_j x_j 2^j, w_S(x) = prod_{j in S} (1 - 2 x_j) = (-1)^{popcount(x & S)},
hat g(S) = 2^{-n} sum_x g(x) w_S(x).  Unnormalized transforms G(S) = 2^n hat g(S) are integers for integer g.
Dg(y) = sum_{j : y_j = 0} g(y + 2^j)  (Bourgain's tilde Lambda).  phi(y) = 2^n - y on odd y.

Usage: python3 alt_checks.py [E|L|R|all] [nmax]
"""
import sys
import math
import random
from fractions import Fraction

import numpy as np


def popcount_array(n):
    pc = np.zeros(1 << n, dtype=np.int64)
    for j in range(n):
        pc[1 << j:1 << (j + 1)] = pc[:1 << j] + 1
    return pc


def fwht_int(a):
    """Unnormalized Walsh-Hadamard transform, exact for integer object/int64 arrays."""
    a = a.copy()
    h = 1
    N = len(a)
    while h < N:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :].copy()
        y = a[:, 1, :].copy()
        a[:, 0, :] = x + y
        a[:, 1, :] = x - y
        a = a.reshape(N)
        h *= 2
    return a


def shadow_down(g, n):
    N = 1 << n
    idx = np.arange(N)
    D = np.zeros_like(g)
    for j in range(n):
        m = (idx >> j) & 1
        sel = m == 0
        D[sel] += g[idx[sel] | (1 << j)]
    return D


def up_closure(gen, n):
    f = gen.copy()
    N = 1 << n
    idx = np.arange(N)
    for j in range(n):
        sel = ((idx >> j) & 1) == 1
        f[sel] = np.maximum(f[sel], f[idx[sel] ^ (1 << j)])
    return f


def is_monotone(f, n):
    N = 1 << n
    idx = np.arange(N)
    for j in range(n):
        sel = ((idx >> j) & 1) == 0
        if np.any(f[idx[sel]] > f[idx[sel] | (1 << j)]):
            return False
    return True


def phi_odd(n):
    """Array P with P[y] = 2^n - y for odd y, P[y] = -1 for even y."""
    N = 1 << n
    P = -np.ones(N, dtype=np.int64)
    odd = np.arange(1, N, 2)
    P[odd] = N - odd
    return P


# ----------------------------------------------------------------------------------------------
# Part E: exact identities
# ----------------------------------------------------------------------------------------------

def part_E(trials=6, ns=(5, 6, 7, 8, 9, 10)):
    rng = random.Random(20261205)
    out = []
    for n in ns:
        N = 1 << n
        pc = popcount_array(n)
        idx = np.arange(N)
        odd = (idx & 1) == 1
        PHI = phi_odd(n)
        for t in range(trials):
            # random nonnegative integer g supported on odd integers in (0, N)
            g = np.zeros(N, dtype=np.int64)
            for y in range(1, N, 2):
                g[y] = rng.randint(0, 9)
            G = fwht_int(g)
            Dg = shadow_down(g, n)
            DG = fwht_int(Dg)
            # (E1) Walsh identity: 2 DG(S) = (n - 2|S|) G(S) + sum_{j in S} G(S-j) - sum_{j notin S} G(S+j)
            ok1 = True
            for S in range(N):
                s = int(pc[S])
                rhs = (n - 2 * s) * int(G[S])
                for j in range(n):
                    if (S >> j) & 1:
                        rhs += int(G[S ^ (1 << j)])
                    else:
                        rhs -= int(G[S | (1 << j)])
                if 2 * int(DG[S]) != rhs:
                    ok1 = False
                    break
            # (E2) oddness: G(S u {0}) = -G(S) for 0 notin S
            ok2 = all(int(G[S | 1]) == -int(G[S]) for S in range(0, N, 2))
            # (E3) reflection: g'(y) = g(2^n - y) on odd y; G'(S) = (-1)^{|S \ {0}|} G(S)
            gp = np.zeros(N, dtype=np.int64)
            gp[odd] = g[PHI[odd]]
            Gp = fwht_int(gp)
            ok3 = all(int(Gp[S]) == (-1) ** int(pc[S >> 1]) * int(G[S]) for S in range(N))
            # (E4) digit sums: |phi(x)| = n + 1 - |x| for odd x
            ok4 = all(int(pc[N - x]) == n + 1 - int(pc[x]) for x in range(1, N, 2))
            # (E5) pair sums: P, P_D, P_+, Q for g and g'
            def pair_sums(h):
                P = PD = Pp = Q = 0
                for j in range(n):
                    for k in range(n):
                        if j == k:
                            continue
                        d = (1 << k) - (1 << j)
                        e = (1 << k) + (1 << j)
                        for z in range(N):
                            if h[z] == 0:
                                continue
                            if 0 <= z + d < N:
                                P += int(h[z]) * int(h[z + d])
                            if 0 <= z + e < N:
                                Pp += int(h[z]) * int(h[z + e])
                            w = z ^ (1 << j) ^ (1 << k)
                            Q += int(h[z]) * int(h[w])
                            if (z >> j) & 1 == 1 and (z >> k) & 1 == 0:
                                PD += int(h[z]) * int(h[w])
                return P, PD, Pp, Q
            if n <= 8:
                Pg, PDg, Ppg, Qg = pair_sums(g)
                Pgp, PDgp, Ppgp, Qgp = pair_sums(gp)
                ok5 = (Pg == Pgp and PDg == PDgp and Qg == Qgp and PDg <= Pg and PDg <= Qg
                       and Qg <= 2 * Pg + 2 * Ppg)
                # (E6) ||Dg||^2 = sum_x g(x)^2 |x| + 2^n P_D   (unnormalized: sum_y Dg(y)^2)
                ok6 = int(np.sum(Dg * Dg)) == int(np.sum(g * g * pc)) + PDg
            else:
                ok5 = ok6 = None
            # random monotone f supported on odd integers: up-closure of random odd generators
            gen = np.zeros(N, dtype=np.int64)
            for _ in range(rng.randint(1, 6)):
                y = rng.randrange(1, N, 2)
                gen[y] = 1
            f = up_closure(gen, n)
            f[~odd] = 0
            assert is_monotone(f, n)
            F = fwht_int(f)
            mu_num = int(np.sum(f))  # mu = mu_num / N
            # (E7) comparison: N <Dg,f> = sum_y Dg f <= sum_x g (|x|-1) f
            lhs7 = int(np.sum(Dg * f))
            rhs7 = int(np.sum(g * (pc - 1) * f))
            ok7 = lhs7 <= rhs7
            # (E8) hat f({j}) = -Inf_j(f)/2 for j >= 1, and the odd-support tail bound
            infl = []
            ok8 = True
            for j in range(n):
                Inf_num = int(np.sum(f != f[idx ^ (1 << j)]))  # Inf_j = Inf_num / N
                infl.append(Inf_num)
                if 2 * int(F[1 << j]) != -Inf_num:
                    ok8 = False
            Ip_num = sum(infl[1:])  # I'(f) = Ip_num / N
            for m in range(1, n):
                tail = sum(int(F[S]) ** 2 for S in range(N) if pc[S] > m)  # = N^2 * tail
                # tail/N^2 <= I'/(4m) = Ip_num/(4 m N)  <=>  4 m tail <= Ip_num * N
                if 4 * m * tail > Ip_num * N:
                    ok8 = False
            # (E9) main-term decomposition (exact rational arithmetic)
            a = Fraction(int(G[0]), N)
            hg = lambda S: Fraction(int(G[S]), N)
            hD = lambda S: Fraction(int(DG[S]), N)
            hf = lambda S: Fraction(int(F[S]), N)
            mu = Fraction(mu_num, N)
            sigma1 = sum(hg(1 << j) for j in range(1, n))
            ok9 = (hD(0) == Fraction(n + 1, 2) * a - sigma1 / 2
                   and hD(1) == -Fraction(n - 3, 2) * a + sigma1 / 2)
            rr = {}
            for j in range(1, n):
                rj = Fraction(n - 1, 2) * hg(1 << j) - Fraction(1, 2) * sum(
                    hg((1 << j) | (1 << k)) for k in range(1, n) if k != j)
                rpj = -Fraction(n - 5, 2) * hg(1 << j) + Fraction(1, 2) * sum(
                    hg((1 << j) | (1 << k)) for k in range(1, n) if k != j)
                if hD(1 << j) != a / 2 + rj or hD((1 << j) | 1) != -a / 2 + rpj:
                    ok9 = False
                rr[j] = (rj, rpj)
            main = set([0, 1] + [1 << j for j in range(1, n)] + [(1 << j) | 1 for j in range(1, n)])
            total = sum(hD(S) * hf(S) for S in range(N))
            nonmain = sum(hD(S) * hf(S) for S in range(N) if S not in main)
            decomp = ((n - 1) * a * mu - mu * sigma1
                      + sum(hf(1 << j) * (a + rr[j][0] - rr[j][1]) for j in range(1, n)) + nonmain)
            ok9 = ok9 and (total == decomp) and (total == Fraction(lhs7, N))
            # (E10) reflection of f: h = (1_odd - f) o phi is monotone, supported on odd, I'(h) = I'(f)
            hh = np.zeros(N, dtype=np.int64)
            hh[odd] = 1 - f[PHI[odd]]
            ok10 = is_monotone(hh, n) and int(np.sum(hh[~odd])) == 0
            Iph = sum(int(np.sum(hh != hh[idx ^ (1 << j)])) for j in range(1, n))
            ok10 = ok10 and Iph == Ip_num and int(np.sum(hh)) == N // 2 - mu_num
            # (E11) <g', h> = a - <g, f>
            ok11 = int(np.sum(gp * hh)) == int(np.sum(g[odd])) - int(np.sum(g * f))
            out.append((n, t, ok1, ok2, ok3, ok4, ok5, ok6, ok7, ok8, ok9, ok10, ok11))
    allok = all(all(v is None or v for v in row[2:]) for row in out)
    print("Part E: exact identity checks (n, trial, E1..E11); None = skipped (too slow)")
    for row in out:
        print("  ", row)
    print("Part E ALL PASSED:", allok)
    return allok


# ----------------------------------------------------------------------------------------------
# Part L: von Mangoldt data
# ----------------------------------------------------------------------------------------------

def mangoldt(N):
    sieve = np.ones(N, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(N ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = False
    L = np.zeros(N, dtype=np.float64)
    primes = np.nonzero(sieve)[0]
    for p in primes:
        lp = math.log(p)
        q = int(p)
        while q < N:
            L[q] = lp
            q *= p
    return L, sieve


def fwht_float(a):
    a = a.astype(np.float64).copy()
    N = len(a)
    h = 1
    while h < N:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :].copy()
        a[:, 0, :] += a[:, 1, :]
        a[:, 1, :] = x - a[:, 1, :]
        a = a.reshape(N)
        h *= 2
    return a


def part_L(nmax=24):
    print("Part L (NUMERICAL): von Mangoldt quantities, g = Lambda * 1_odd on (0, 2^n)")
    Lfull, isp = mangoldt(1 << nmax)
    rows = []
    for n in range(12, nmax + 1, 2):
        N = 1 << n
        idx = np.arange(N)
        g = Lfull[:N].copy()
        g[(idx & 1) == 0] = 0.0
        a = g.sum() / N
        # pair sums (normalized by 2^n), over ordered pairs j != k
        P = Pp = Q = PD = 0.0
        for j in range(1, n):
            for k in range(1, n):
                if j == k:
                    continue
                d = (1 << k) - (1 << j)
                if d > 0:
                    P += float(np.dot(g[:N - d], g[d:]))
                else:
                    P += float(np.dot(g[-d:], g[:N + d]))
                e = (1 << k) + (1 << j)
                if e < N:
                    Pp += float(np.dot(g[:N - e], g[e:]))
                w = idx ^ ((1 << j) | (1 << k))
                prod = g * g[w]
                Q += float(prod.sum())
                sel = (((idx >> j) & 1) == 1) & (((idx >> k) & 1) == 0)
                PD += float(prod[sel].sum())
        P /= N; Pp /= N; Q /= N; PD /= N
        diag = float(np.sum(g * g * popcount_array(n))) / N
        # Walsh level weights of g (excluding {} and {0})
        G = fwht_float(g) / N
        pc = popcount_array(n)
        W = np.bincount(pc, weights=G * G, minlength=n + 1)
        W1 = W[1] - G[1] ** 2       # level 1 minus {0}
        W2 = W[2]
        rows.append((n, a, P / n ** 2, PD / n ** 2, Pp / n ** 2, Q / n ** 2, diag / n ** 2, W1, W2, W[3]))
        print(f"  n={n:2d}  a={a:.5f}  P/n^2={P/n**2:.4f}  P_D/n^2={PD/n**2:.4f}  P_+/n^2={Pp/n**2:.4f}"
              f"  Q/n^2={Q/n**2:.4f}  diag/n^2={diag/n**2:.4f}  W1'={W1:.3e}  W2={W2:.3e}  W3={W[3]:.3e}"
              f"  total L2={np.sum(G*G):.3f}")
    return rows


def monotone_family_test(n=22, seed=1):
    """<Lambda, f> versus 2 mu for several monotone f supported on odd integers (NUMERICAL)."""
    print(f"Part L2 (NUMERICAL): <Lambda,f> - 2mu for monotone f on odd integers, n = {n}")
    rng = np.random.default_rng(seed)
    N = 1 << n
    Lfull, isp = mangoldt(N)
    idx = np.arange(N)
    odd = (idx & 1) == 1
    g = Lfull.copy()
    g[~odd] = 0.0
    a = g.sum() / N
    pc = popcount_array(n)
    t = math.sqrt((n - 1) * math.log(n))

    def report(name, f):
        f = f.astype(np.int64)
        f[~odd] = 0
        mu = f.sum() / N
        val = float(np.dot(g, f)) / N
        Ip = sum(float(np.sum(f != f[idx ^ (1 << j)])) for j in range(1, n)) / N
        print(f"   {name:34s} mu={mu:.4f}  <L,f>={val:.4f}  2a mu={2*a*mu:.4f}  diff={val-2*a*mu:+.4f}"
              f"  ratio={val/(2*a*mu) if mu>0 else float('nan'):.4f}  I'={Ip:.3f}"
              f"  mu*sqrt(log n/n)={mu*math.sqrt(math.log(n)/n):.4f}")

    wsum = pc - 1  # digit sum of x' = (x-1)/2 for odd x
    for k in [(n - 1) // 2 - 3, (n - 1) // 2, (n - 1) // 2 + 3]:
        report(f"digit-sum threshold |x'|>={k}", (wsum >= k))
    for c in [0.25, 0.5, 0.75]:
        report(f"interval x >= {c}*2^n", idx >= int(c * N))
    # tribes on digits 1..n-1 (blocks of size b)
    b = 4
    blocks = [list(range(1 + i * b, min(n, 1 + (i + 1) * b))) for i in range((n - 1 + b - 1) // b)]
    tri = np.zeros(N, dtype=bool)
    for B in blocks:
        mask = sum(1 << j for j in B)
        tri |= (idx & mask) == mask
    report("tribes(b=4) on digits 1..n-1", tri)
    # weighted threshold with random positive weights on digits 1..n-1
    wts = rng.random(n)
    wts[0] = 0.0
    score = np.zeros(N)
    for j in range(1, n):
        score += wts[j] * ((idx >> j) & 1)
    thr = np.median(score[odd])
    report("random positive weighted threshold", score >= thr)
    # up-closures of random odd points of weight ~ w
    for w in [6, 8, 10]:
        cand = np.nonzero(odd & (pc == w + 1))[0]
        gens = rng.choice(cand, size=200, replace=False)
        gen = np.zeros(N, dtype=np.int64)
        gen[gens] = 1
        report(f"up-closure of 200 random odd |x|={w+1}", up_closure(gen, n))
    # adversarial attempt: up-closure of primes with small digit sum
    for w in [4, 5, 6]:
        cand = np.nonzero(isp & odd & (pc <= w))[0]
        gen = np.zeros(N, dtype=np.int64)
        gen[cand] = 1
        report(f"up-closure of primes with |p|<={w}", up_closure(gen, n))
    # adversarial attempt: up-closure of non-primes (odd composites) of small weight
    for w in [4, 5]:
        cand = np.nonzero((~isp) & odd & (pc <= w) & (idx > 1))[0]
        gen = np.zeros(N, dtype=np.int64)
        gen[cand] = 1
        report(f"up-closure of odd composites |x|<={w}", up_closure(gen, n))
    print(f"   (t = sqrt((n-1) log n) = {t:.2f}; a = {a:.5f})")


def chain_test(n=20, m=6, seed=2):
    """Sizes of the terms in Theorem 1 / Theorem 2 / Theorem 3 of ALT.md for g = Lambda 1_odd (NUMERICAL).
    For each f: main = (n-1) a mu - (a/2) I', the exact remainder <Dg,f> - main split into
    E_low (|S| <= m, non-main and the r_j terms) and High (|S| > m), with the Cauchy-Schwarz bound
    for High; then the two Hoeffding-side quantities."""
    print(f"Part L3 (NUMERICAL): term sizes in the proof, n = {n}, m = {m}")
    rng = np.random.default_rng(seed)
    N = 1 << n
    Lfull, isp = mangoldt(N)
    idx = np.arange(N)
    odd = (idx & 1) == 1
    g = Lfull.copy()
    g[~odd] = 0.0
    a = g.sum() / N
    pc = popcount_array(n)
    Dg = shadow_down(g, n)
    DGh = fwht_float(Dg) / N
    Lsup = n * math.log(2)
    PD = 0.0
    for j in range(1, n):
        for k in range(1, n):
            if j != k:
                sel = (((idx >> j) & 1) == 1) & (((idx >> k) & 1) == 0)
                PD += float(np.sum(g[sel] * g[idx[sel] ^ ((1 << j) | (1 << k))]))
    PD /= N
    t = math.sqrt((n - 1) * math.log(n))
    fams = []
    wsum = pc - 1
    fams.append(("digit-sum |x'|>=(n-1)/2", wsum >= (n - 1) // 2))
    fams.append(("interval x>=2^n/3", idx >= N // 3))
    cand = np.nonzero(odd & (pc == 8))[0]
    gen = np.zeros(N, dtype=np.int64)
    gen[rng.choice(cand, size=300, replace=False)] = 1
    fams.append(("up-closure 300 random |x|=8", up_closure(gen, n) > 0))
    for name, f in fams:
        f = f.astype(np.float64)
        f[~odd] = 0.0
        mu = f.mean()
        Fh = fwht_float(f) / N
        Ip = sum(float(np.sum(f != f[idx ^ (1 << j)])) for j in range(1, n)) / N
        pair = float(np.dot(Dg, f)) / N
        main = (n - 1) * a * mu - 0.5 * a * Ip
        high = float(np.sum((DGh * Fh)[pc > m]))
        elow = pair - main - high
        cs_high = 0.5 * math.sqrt((n * Lsup * a + PD) * Ip / m)
        cmp_rhs = float(np.sum(g * (pc - 1) * f)) / N
        gf = float(np.dot(g, f)) / N
        refined_lhs = float(np.sum(g * (n - pc) * f)) / N
        print(f"   {name:28s} mu={mu:.4f} I'={Ip:.3f} <Dg,f>={pair:9.4f} main={main:9.4f}"
              f" E_low={elow:+.2e} High={high:+.4f} (CS bound {cs_high:.3f})"
              f" | sum g(|x|-1)f/2^n={cmp_rhs:9.4f} ((n-1)/2+t)<g,f>={((n-1)/2+t)*gf:9.4f}"
              f" | sum g(n-|x|)f/2^n={refined_lhs:9.4f} vs (n-1)a mu={(n-1)*a*mu:9.4f}")
    print(f"   (P_D/n^2 = {PD/n**2:.4f}, a = {a:.5f}, t = {t:.2f})")


# ----------------------------------------------------------------------------------------------
# Part R: Romanoff-type averages
# ----------------------------------------------------------------------------------------------

def part_R(Dmax=600, c=3.0, pmax=2_000_000):
    """(1/D) sum_{d<=D} F_c(2^d - 1), F_c(m) = prod_{p | m, p odd} (1 + c/p).
    Lower estimate: primes p <= pmax only (exact p | 2^d - 1 test via ord_p(2) | d).
    Upper estimate: add the factor (1 + c/pmax)^{d / log2(pmax)} for the at most d/log2(pmax)
    prime factors > pmax.  NUMERICAL (floating point)."""
    print(f"Part R (NUMERICAL): Romanoff averages, c = {c}")
    sieve = np.ones(pmax + 1, dtype=bool)
    sieve[:2] = False
    for p in range(2, int(pmax ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = False
    primes = np.nonzero(sieve)[0][1:]  # odd primes
    logF = np.zeros(Dmax + 1)
    for p in primes:
        p = int(p)
        # multiplicative order of 2 mod p
        o = p - 1
        # reduce o by prime factors
        m = o
        fac = []
        q = 2
        while q * q <= m:
            if m % q == 0:
                fac.append(q)
                while m % q == 0:
                    m //= q
            q += 1
        if m > 1:
            fac.append(m)
        for q in fac:
            while o % q == 0 and pow(2, o // q, p) == 1:
                o //= q
        if o <= Dmax:
            logF[o::o] += math.log(1 + c / p)
    lo = np.exp(logF[1:])
    d = np.arange(1, Dmax + 1)
    hi = lo * (1 + c / pmax) ** (d / math.log2(pmax))
    for D in [50, 100, 200, 400, Dmax]:
        print(f"   D={D:4d}  avg_lower={lo[:D].mean():.4f}  avg_upper={hi[:D].mean():.4f}  max_d<=D={lo[:D].max():.3f}")
    # also 2^d + 1 (odd part): F_c(2^d+1) <= F_c(2^{2d}-1)
    print("   (2^d+1 handled via 2^d+1 | 2^{2d}-1 in ALT.md)")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 22
    if which in ("E", "all"):
        part_E()
    if which in ("L", "all"):
        part_L(nmax)
        monotone_family_test(n=min(nmax, 22))
    if which in ("C", "all"):
        chain_test(n=min(nmax, 20))
    if which in ("R", "all"):
        part_R()
