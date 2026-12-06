#!/usr/bin/env python3
"""AUDITOR1 independent checks for targets/monotone-pnt (CONSTRUCTOR.md, ALT.md).

Written from scratch (no code shared with constructor/alt/killer scripts).  Tags:
  EXACT     : integer / Fraction arithmetic, so a pass is a proof of the identity for that data.
  NUMERICAL : floating point with the true von Mangoldt function (evidence only).

Conventions: x = sum_j x_j 2^j, |x| = popcount, w_S(x) = (-1)^{popcount(x & S)},
G(S) = sum_x g(x) w_S(x) = 2^n hat g(S) (unnormalized), <g,h> = 2^-n sum g h,
Dg(y) = sum_{j: y_j=0} g(y+2^j), Ug(y) = sum_{j: y_j=1} g(y-2^j).

Usage: python3 audit1_checks.py [exact|lambda|sieve|all] [n ...]
"""
import math
import sys
import time
from fractions import Fraction

import numpy as np

RNG = np.random.default_rng(31415926)


# ------------------------------------------------------------------ primitives (own implementation)
def popcounts(n):
    pc = np.zeros(1 << n, dtype=np.int64)
    for j in range(n):
        pc[1 << j:1 << (j + 1)] = pc[:1 << j] + 1
    return pc


def wht(a):
    """Unnormalized WHT (exact for int64/object input of moderate size)."""
    a = np.array(a, copy=True)
    N = len(a)
    h = 1
    while h < N:
        a = a.reshape(-1, 2 * h)
        lo = a[:, :h].copy()
        hi = a[:, h:].copy()
        a[:, :h] = lo + hi
        a[:, h:] = lo - hi
        a = a.reshape(N)
        h *= 2
    return a


def D_shadow(g, n):
    N = 1 << n
    x = np.arange(N)
    out = np.zeros_like(g)
    for j in range(n):
        sel = (x >> j) & 1 == 0
        out[sel] = out[sel] + g[x[sel] + (1 << j)]
    return out


def U_shadow(g, n):
    N = 1 << n
    x = np.arange(N)
    out = np.zeros_like(g)
    for j in range(n):
        sel = (x >> j) & 1 == 1
        out[sel] = out[sel] + g[x[sel] - (1 << j)]
    return out


def up_closure(gen, n):
    f = gen.copy()
    x = np.arange(1 << n)
    for j in range(n):
        sel = (x >> j) & 1 == 0
        f[x[sel] + (1 << j)] |= f[x[sel]]
    return f


def is_monotone(f, n):
    x = np.arange(1 << n)
    for j in range(n):
        sel = (x >> j) & 1 == 0
        if np.any(f[x[sel]] > f[x[sel] + (1 << j)]):
            return False
    return True


def influence_counts(f, n):
    """c_j = #{x : f(x) != f(x xor 2^j)}  (so Inf_j = c_j / 2^n)."""
    x = np.arange(1 << n)
    return [int(np.count_nonzero(f != f[x ^ (1 << j)])) for j in range(n)]


def random_odd_upsets(n, count, rng):
    """Random monotone f with f <= x_0: up-closures of random odd generators at random levels."""
    N = 1 << n
    pc = popcounts(n)
    x = np.arange(N)
    out = []
    for _ in range(count):
        gen = np.zeros(N, dtype=np.int64)
        lev = int(rng.integers(1, n + 1))
        cand = x[(x & 1 == 1) & (pc == lev)]
        k = int(rng.integers(1, min(len(cand), 6) + 1))
        gen[rng.choice(cand, size=k, replace=False)] = 1
        if rng.random() < 0.5:
            lev2 = int(rng.integers(max(1, lev - 3), n + 1))
            cand2 = x[(x & 1 == 1) & (pc == lev2)]
            gen[rng.choice(cand2, size=min(len(cand2), int(rng.integers(1, 4 * n))), replace=False)] = 1
        out.append(up_closure(gen, n))
    return out


# ------------------------------------------------------------------ PART X: exact identities
def check_walsh_identities_bruteforce(n, trials=3):
    """EXACT: Lemma 4.1 (both identities) by brute-force Walsh sums, no WHT, Python ints."""
    N = 1 << n
    pc = [bin(s).count("1") for s in range(N)]
    ok = True
    for _ in range(trials):
        g = [int(v) for v in RNG.integers(-9, 10, size=N)]
        Dg = [sum(g[y + (1 << j)] for j in range(n) if not (y >> j) & 1) for y in range(N)]
        Ug = [sum(g[y - (1 << j)] for j in range(n) if (y >> j) & 1) for y in range(N)]

        def W(h, S):
            return sum(h[x] * (-1) ** pc[x & S] for x in range(N))
        G = [W(g, S) for S in range(N)]
        for S in range(N):
            ins = [j for j in range(n) if (S >> j) & 1]
            outs = [j for j in range(n) if not (S >> j) & 1]
            rD = Fraction(n, 2) * G[S] - pc[S] * G[S] + Fraction(1, 2) * sum(G[S ^ (1 << j)] for j in ins) \
                - Fraction(1, 2) * sum(G[S | (1 << j)] for j in outs)
            rU = Fraction(n, 2) * G[S] - pc[S] * G[S] - Fraction(1, 2) * sum(G[S ^ (1 << j)] for j in ins) \
                + Fraction(1, 2) * sum(G[S | (1 << j)] for j in outs)
            ok &= (W(Dg, S) == rD) and (W(Ug, S) == rU)
    return ok


def exact_part(ns):
    print("=" * 100)
    print("PART X (EXACT)")
    t0 = time.time()
    for n in (5, 6, 7):
        print(f"  X1 Lemma 4.1 (hat Dg, hat Ug) by brute-force Walsh sums, n={n}: "
              f"{'OK' if check_walsh_identities_bruteforce(n) else 'FAILED'}")
    for n in ns:
        N = 1 << n
        pc = popcounts(n)
        x = np.arange(N)
        x0 = x & 1
        res = {}
        # X2 adjointness (int64 exact)
        okadj = True
        for _ in range(3):
            g = RNG.integers(-50, 51, size=N).astype(np.int64)
            h = RNG.integers(-50, 51, size=N).astype(np.int64)
            okadj &= int(U_shadow(g, n) @ h) == int(g @ D_shadow(h, n))
            okadj &= int(D_shadow(g, n) @ h) == int(g @ U_shadow(h, n))
        res["X2 adjointness <Ug,h>=<g,Dh>, <Dg,h>=<g,Uh>"] = okadj
        # X3 Lemma 4.1 via WHT, int64 (independent implementation)
        okw = True
        for _ in range(2):
            g = RNG.integers(-30, 31, size=N).astype(np.int64)
            G, GD, GU = wht(g), wht(D_shadow(g, n)), wht(U_shadow(g, n))
            rD = (n - 2 * pc) * G
            rU = (n - 2 * pc) * G
            for j in range(n):
                inS = ((x >> j) & 1) == 1
                Gf = G[x ^ (1 << j)]
                rD = rD + np.where(inS, Gf, -Gf)
                rU = rU - np.where(inS, Gf, -Gf)
            okw &= np.array_equal(2 * GD, rD) and np.array_equal(2 * GU, rU)
        res["X3 Lemma 4.1 via WHT (2*2^n hat Dg = ..., 2*2^n hat Ug = ...)"] = okw
        # X4 Lemma 5.1 closed forms + table with a = 1 (Lambda_0 = 2 x_0)
        L0 = 2 * x0
        UL0, DL0 = U_shadow(L0, n), D_shadow(L0, n)
        ok_cf = np.array_equal(UL0, 2 * x0 * (pc - 1)) and np.array_equal(DL0, 2 * (x0 * (n - pc) + 1 - x0))
        WU, WD = wht(UL0), wht(DL0)
        # use 2*W to stay in integers: 2 W_U(S) = N*(n-1) at {}, etc.
        twoU = 2 * WU
        twoD = 2 * WD
        expU = np.zeros(N, dtype=np.int64)
        expD = np.zeros(N, dtype=np.int64)
        expU[0], expD[0] = N * (n - 1), N * (n + 1)
        expU[1], expD[1] = -N * (n - 1), -N * (n - 3)
        for j in range(1, n):
            expU[1 << j], expD[1 << j] = -N, N
            expU[(1 << j) | 1], expD[(1 << j) | 1] = N, -N
        ok_tab = np.array_equal(twoU, expU) and np.array_equal(twoD, expD)
        res["X4 U L0=2x0(|x|-1), D L0=2(x0(n-|x|)+1-x0), level<=2 table, zero elsewhere"] = ok_cf and ok_tab
        # X5 monotone f in M_n: D2, D3, Inf_0 = 2mu, main terms of Lemma 5.1.4, tail D1, S1/S2 with random g>=0
        fs = random_odd_upsets(n, 25, RNG)
        fs.append(x0.copy())
        fs.append((x0 & (pc >= n // 2 + 1)).astype(np.int64))
        ok5 = {"monotone": True, "D2": True, "D3": True, "Inf0": True, "main": True, "tail": True,
               "S1": True, "S2": True, "S1S2_nonmono_fails_sometimes": False}
        for f in fs:
            f = f.astype(np.int64)
            ok5["monotone"] &= is_monotone(f, n) and np.all(f <= x0)
            c = influence_counts(f, n)
            F = wht(f)
            cnt = int(f.sum())  # = N mu
            NI = sum(c)  # = N I
            # D2: hat f({j}) = -Inf_j/2  <=>  F(2^j) = -c_j/2
            ok5["D2"] &= all(2 * int(F[1 << j]) == -c[j] for j in range(n))
            # D3: E[|x| f] = (n/2) mu + I/4  <=>  4 sum |x| f = 2 n cnt + NI
            ok5["D3"] &= 4 * int(pc @ f) == 2 * n * cnt + NI
            ok5["Inf0"] &= c[0] == 2 * cnt
            # Lemma 5.1.4 with a=1: 2 sum UL0 f = 2(n-2) cnt + NI ; 2 sum DL0 f = 2 n cnt - NI
            ok5["main"] &= (2 * int(UL0 @ f) == 2 * (n - 2) * cnt + NI) and (2 * int(DL0 @ f) == 2 * n * cnt - NI)
            # D1 tail: sum_{|S|>m} hat f^2 <= I/(4(m+1))  <=>  sum_{|S|>m} F^2 * 4(m+1) <= N * NI
            for m in range(0, n):
                ok5["tail"] &= int(np.sum(F[pc > m].astype(object) ** 2)) * 4 * (m + 1) <= N * NI
            for _ in range(2):
                g = RNG.integers(0, 40, size=N).astype(np.int64)
                ok5["S1"] &= int(D_shadow(g, n) @ f) <= int(g @ (pc * f))
                ok5["S2"] &= int(U_shadow(g, n) @ f) >= int(g @ ((n - pc) * f))
        # sensitivity: S1 and S2 must fail for decreasing f (down-sets of the odd subcube)
        failS1 = failS2 = False
        for u in fs[:10]:
            f = x0 * (1 - u)
            if f.sum() == 0:
                continue
            g = RNG.integers(1, 40, size=N).astype(np.int64)
            failS1 |= int(D_shadow(g, n) @ f) > int(g @ (pc * f))
            failS2 |= int(U_shadow(g, n) @ f) < int(g @ ((n - pc) * f))
        ok5["S1S2_nonmono_fails_sometimes"] = failS1 and failS2
        for k, v in ok5.items():
            res[f"X5 {k}"] = v
        # X6 Lemma 6.1 low-part counting inequality, for arbitrary E (exact):
        #   sum_{|S|<=m} (2^n hat UE(S))^2 <= n^2 sum_{|T|<=m+1} (2^n hat E(T))^2   (and same for D)
        ok6 = True
        for _ in range(3):
            E = RNG.integers(-20, 21, size=N).astype(np.int64)
            GE = wht(E).astype(object)
            GUE = wht(U_shadow(E, n)).astype(object)
            GDE = wht(D_shadow(E, n)).astype(object)
            for m in range(0, n + 1):
                rhs = n * n * int(np.sum(GE[pc <= m + 1] ** 2))
                ok6 &= int(np.sum(GUE[pc <= m] ** 2)) <= rhs and int(np.sum(GDE[pc <= m] ** 2)) <= rhs
        # border: with |T| <= m instead of m+1 the inequality is false (E = w_T, |T| = m+1)
        m = 2
        T = 0b1110 if n >= 4 else 0b110
        wT = np.array([(-1) ** int(pc[xx & T]) for xx in range(N)], dtype=np.int64)
        GE = wht(wT).astype(object)
        GUE = wht(U_shadow(wT, n)).astype(object)
        border_needed = int(np.sum(GUE[pc <= m] ** 2)) > n * n * int(np.sum(GE[pc <= m] ** 2))
        res["X6 Lemma 6.1 low-part bound (U and D, all m)"] = ok6
        res["X6' border: bound FAILS if level m+1 replaced by m (so the extra level is needed)"] = border_needed
        # X7 Prop C decomposition (exact, g >= 0): ||Ug||^2 = diag + offdiag, offdiag <= 2 sum_{j<k} T_g(j,k)
        ok7 = True
        for _ in range(2):
            g = RNG.integers(0, 30, size=N).astype(np.int64)
            Ug, Dg = U_shadow(g, n), D_shadow(g, n)
            diagU = int((g * g) @ (n - pc))
            diagD = int((g * g) @ pc)
            Tsum = 0
            for k in range(1, n):
                for j in range(k):
                    hh = (1 << k) - (1 << j)
                    Tsum += int(g[:N - hh] @ g[hh:])
            ok7 &= int(Ug @ Ug) - diagU <= 2 * Tsum and int(Dg @ Dg) - diagD <= 2 * Tsum
            ok7 &= int(Ug @ Ug) >= diagU and int(Dg @ Dg) >= diagD
        res["X7 Prop C: ||Ug||^2 = diag + offdiag, offdiag <= (2/N) sum T(j,k) (U and D)"] = ok7
        # X8 ALT reflection (odd-supported g): digits of 2^n - y, signs, h monotone, pairing, P_D, R_g, Q
        ok8 = True
        odd = x[x & 1 == 1]
        phi = np.zeros(N, dtype=np.int64)
        phi[odd] = N - odd
        ok8 &= np.all(phi[odd] & 1 == 1) and np.array_equal(pc[phi[odd]], n + 1 - pc[odd])
        ok8 &= all(((int(phi[y]) >> j) & 1) == 1 - ((int(y) >> j) & 1) for y in odd[:200] for j in range(1, n))
        for _ in range(2):
            g = np.zeros(N, dtype=np.int64)
            g[odd] = RNG.integers(0, 30, size=len(odd))
            gp = np.zeros(N, dtype=np.int64)
            gp[odd] = g[phi[odd]]
            G, Gp = wht(g), wht(gp)
            sgn = np.array([(-1) ** int(pc[S >> 1]) for S in range(N)])  # (-1)^{|S \ {0}|}
            ok8 &= np.array_equal(Gp, sgn * G)
            for f in fs[:8]:
                hfun = np.zeros(N, dtype=np.int64)
                hfun[odd] = 1 - f[phi[odd]]
                ok8 &= is_monotone(hfun, n) and int(gp @ hfun) == int(g.sum()) - int(g @ f)
                ok8 &= influence_counts(hfun, n)[1:] == influence_counts(f, n)[1:]

            def PD(u):
                s = 0
                for j in range(n):
                    for k in range(n):
                        if j == k:
                            continue
                        z = x[((x >> j) & 1 == 1) & ((x >> k) & 1 == 0)]
                        s += int(u[z] @ u[z - (1 << j) + (1 << k)])
                return s

            def R(u, hh):
                return int(u[:N - hh] @ u[hh:]) if hh >= 0 else int(u[-hh:] @ u[:N + hh])

            def Q(u):
                return sum(int(u @ u[x ^ ((1 << j) | (1 << k))]) for j in range(n) for k in range(n) if j != k)
            ok8 &= PD(gp) == PD(g) and Q(gp) == Q(g)
            ok8 &= all(R(gp, hh) == R(g, hh) for hh in list(range(-40, 41)) + [(1 << 5) - 2, (1 << (n - 1)) - 4])
        res["X8 ALT Lemmas 4.1-4.3 (reflection 2^n - y; signs; h monotone; <g',h> = a - <g,f>; P_D, Q, R_g)"] = ok8
        # X9 ALT Theorem 1 Steps 1-2 exact (odd-supported g, f in M_odd), and Lemma 2.5 (||Dg||^2 = diag + P_D)
        ok9 = True
        for _ in range(2):
            g = np.zeros(N, dtype=np.int64)
            g[odd] = RNG.integers(0, 30, size=len(odd))
            G = [Fraction(int(v), N) for v in wht(g)]
            GD = [Fraction(int(v), N) for v in wht(D_shadow(g, n))]
            a = G[0]
            ok9 &= G[1] == -a
            sig1 = sum(G[1 << j] for j in range(1, n))
            ok9 &= GD[0] == Fraction(n + 1, 2) * a - sig1 / 2
            ok9 &= GD[1] == -Fraction(n - 3, 2) * a + sig1 / 2
            for j in range(1, n):
                rj = Fraction(n - 1, 2) * G[1 << j] - Fraction(1, 2) * sum(G[(1 << j) | (1 << k)] for k in range(1, n) if k != j)
                rjp = -Fraction(n - 5, 2) * G[1 << j] + Fraction(1, 2) * sum(G[(1 << j) | (1 << k)] for k in range(1, n) if k != j)
                ok9 &= GD[1 << j] == a / 2 + rj and GD[(1 << j) | 1] == -a / 2 + rjp
            for f in fs[:6]:
                Fh = [Fraction(int(v), N) for v in wht(f.astype(np.int64))]
                mu = Fh[0]
                Ip = Fraction(sum(influence_counts(f, n)[1:]), N)
                main = [0, 1] + [1 << j for j in range(1, n)] + [(1 << j) | 1 for j in range(1, n)]
                lhs = sum(GD[S] * Fh[S] for S in main)
                E1 = -mu * sig1
                for j in range(1, n):
                    rj_minus = (n - 3) * G[1 << j] - sum(G[(1 << j) | (1 << k)] for k in range(1, n) if k != j)
                    E1 += Fh[1 << j] * rj_minus
                ok9 &= lhs == (n - 1) * a * mu - a / 2 * Ip + E1
            Dg = D_shadow(g, n)
            pd = 0
            for j in range(n):
                for k in range(n):
                    if j != k:
                        z = x[((x >> j) & 1 == 1) & ((x >> k) & 1 == 0)]
                        pd += int(g[z] @ g[z - (1 << j) + (1 << k)])
            ok9 &= int(Dg @ Dg) == int((g * g) @ pc) + pd
        res["X9 ALT Thm 1 Steps 1-2 (table + main-term decomposition) and Lemma 2.5"] = ok9
        print(f"  n = {n}:")
        for k, v in res.items():
            print(f"    {'OK    ' if v else 'FAILED'} {k}")
    print(f"  (part X: {time.time() - t0:.1f}s)")


# ------------------------------------------------------------------ PART L: true von Mangoldt (NUMERICAL)
def von_mangoldt(N):
    lam = np.zeros(N)
    isp = np.ones(N, dtype=bool)
    isp[:2] = False
    for p in range(2, int(N ** 0.5) + 1):
        if isp[p]:
            isp[p * p::p] = False
    for p in np.nonzero(isp)[0]:
        q = int(p)
        while q < N:
            lam[q] = math.log(p)
            q *= int(p)
    return lam, isp


def lambda_part(ns):
    print("=" * 100)
    print("PART L (NUMERICAL, true Lambda)")
    for n in ns:
        t0 = time.time()
        N = 1 << n
        pc = popcounts(n)
        x = np.arange(N)
        x0 = (x & 1).astype(float)
        lam, isp = von_mangoldt(N)
        Lh = wht(lam) / N
        a = Lh[0]
        beta = Lh[1] + a
        print(f"  n = {n}: a = {a:.6f}, beta = {beta:.4e} vs 2^(1-n)(n-1)log2 = {2 * (n - 1) * math.log(2) / N:.4e}, "
              f"max Lambda / (n log 2) = {lam.max() / (n * math.log(2)):.4f}")
        lev = np.bincount(pc, weights=Lh ** 2, minlength=n + 1)
        lev[1] -= Lh[1] ** 2
        lev[0] = 0.0
        eta = np.cumsum(lev)  # eta[k] = sum_{1<=|S|<=k, S != {0}}
        UL, DL = U_shadow(lam, n), D_shadow(lam, n)
        nu = max(math.sqrt(np.mean(UL ** 2)), math.sqrt(np.mean(DL ** 2)))
        print(f"    eta(1..6) = " + ", ".join(f"{eta[k]:.2e}" for k in range(1, 7))
              + f";  nu_n/n = {nu / n:.4f}")
        # families of f in M_n
        fams = {}
        for L in range(n // 2 - 1, n // 2 + 4):
            gen = (isp & (pc == L) & (x & 1 == 1)).astype(np.int64)
            AL = up_closure(gen, n)
            fams[f"A_{L} (upclos primes |p|={L})"] = AL
            TL = ((pc >= L) & (x & 1 == 1)).astype(np.int64)
            fams[f"B_{L} (T_L minus primes)"] = TL * (1 - (isp & (pc == L)).astype(np.int64))
            fams[f"T_{L} threshold"] = TL
        fams["x_0"] = (x & 1).astype(np.int64)
        fams["interval [3N/4,N) odd"] = ((x >= 3 * N // 4) & (x & 1 == 1)).astype(np.int64)
        fams["subcube x0 x1 x5 x_{n-1}"] = ((x & 1) & ((x >> 1) & 1) & ((x >> 5) & 1) & ((x >> (n - 1)) & 1)).astype(np.int64)
        for i, f in enumerate(random_odd_upsets(n, 12, RNG)):
            fams[f"random upset #{i}"] = f
        worst = {"7.1U": -1e9, "7.1D": -1e9, "HU": -1e9, "HD": -1e9, "finU": -1e9, "finD": -1e9}
        ok = True
        nfun = 0
        for name, f in fams.items():
            f = f.astype(np.int64)
            assert is_monotone(f, n) and np.all(f <= (x & 1))
            mu = f.mean()
            if mu == 0:
                continue
            nfun += 1
            I = sum(influence_counts(f, n)) / N
            ff = f.astype(float)
            Lf = lam @ ff / N
            Uf = UL @ ff / N
            Df = DL @ ff / N
            for m in (2, 3, 4, 6, 8):
                R = n * math.sqrt((beta ** 2 + eta[min(m + 1, n)]) * mu) + nu * math.sqrt(I / (4 * (m + 1)))
                s1 = Uf - (a * ((n - 2) * mu + I / 2) + R)       # must be <= 0
                s2 = (a * (n * mu - I / 2) - R) - Df              # must be <= 0
                worst["7.1U"] = max(worst["7.1U"], s1 / R)
                worst["7.1D"] = max(worst["7.1D"], s2 / R)
                ok &= s1 <= 1e-9 and s2 <= 1e-9
                for t in np.linspace(0.5, n / 2 - 0.5, 9):
                    big = pc >= n / 2 + t
                    exc_frac = np.count_nonzero(big) / N
                    ok &= exc_frac <= math.exp(-2 * t * t / n) + 1e-15
                    exc = lam[big] @ ff[big] / N
                    # upper split: (n/2 - t) <L,f> <= <U L,f> + (n/2 - t) * exc
                    hu = (n / 2 - t) * Lf - (Uf + (n / 2 - t) * exc)
                    # lower split: <D L,f> <= (n/2 + t) <L,f> + n * n log2 * Pr[|x| >= n/2 + t]
                    hd = Df - ((n / 2 + t) * Lf + n * n * math.log(2) * exc_frac)
                    worst["HU"] = max(worst["HU"], hu)
                    worst["HD"] = max(worst["HD"], hd)
                    ok &= hu <= 1e-9 and hd <= 1e-9
                    # final two-sided inequality (Theorem A' before using t <= n/4), any 0 < t < n/2
                    Y = abs(a - 1) * n * mu + 2 * t * mu + a * I / 2 + R
                    up = Lf - 2 * mu - (Y / (n / 2 - t) + n * math.log(2) * math.exp(-2 * t * t / n))
                    lo = -(Y + n * n * math.log(2) * math.exp(-2 * t * t / n)) / (n / 2 + t) - (Lf - 2 * mu)
                    worst["finU"] = max(worst["finU"], up)
                    worst["finD"] = max(worst["finD"], lo)
                    ok &= up <= 1e-9 and lo <= 1e-9
        print(f"    {nfun} monotone f (A_L, B_L, T_L, x_0, interval, subcube, random up-sets) x m in {{2,3,4,6,8}} x 9 values of t:")
        print(f"    (7.1) max[(lhs - rhs)/R]: U {worst['7.1U']:.3f}, D {worst['7.1D']:.3f} (must be <= 0); "
              f"Hoeffding split slack max: U {worst['HU']:.3e}, D {worst['HD']:.3e} (<= 0); "
              f"final two-sided bound max violation: up {worst['finU']:.3e}, low {worst['finD']:.3e} (<= 0)")
        print(f"    -> {'ALL OK' if ok else 'SOME FAILED'}   ({time.time() - t0:.1f}s)")
        # Lemma L1 (level-1) on these functions
        okL1 = True
        maxratio = 0.0
        for name, f in fams.items():
            mu = f.mean()
            if mu == 0:
                continue
            F = wht(f.astype(float)) / N
            W1 = float(np.sum(F[pc == 1] ** 2))
            Lg = math.log(1 / mu)
            okL1 &= W1 <= mu * mu * (2 * Lg + 2 + 1 / (2 * Lg)) + 1e-15 and W1 <= 6 * mu * mu * Lg + 1e-15
            maxratio = max(maxratio, W1 / (mu * mu * Lg))
        print(f"    Lemma L1 (W^1 <= mu^2(2L+2+1/2L) <= 6 mu^2 L): {'OK' if okL1 else 'FAILED'}; max W^1/(mu^2 log(1/mu)) = {maxratio:.3f}")


# ------------------------------------------------------------------ PART S: sieve / Romanoff (NUMERICAL + EXACT pieces)
def sieve_part(n=20, Rmax=72):
    print("=" * 100)
    print("PART S (pair sieve and Romanoff average)")
    from sympy import factorint, primerange
    from sympy.ntheory import n_order
    C2 = 1.0
    for p in primerange(3, 10 ** 6):
        C2 *= 1 - 1 / (p - 1) ** 2
    t0 = time.time()
    gvals = {}
    for r in range(1, Rmax + 1):
        fac = factorint((1 << r) - 1)
        gv = Fraction(1)
        for p in fac:
            gv *= Fraction(p - 1, p - 2)
        gvals[r] = gv
        # EXACT: g(m) = sum_{d | m squarefree} w(d), w(d) = prod 1/(p-2)
        if r <= 30:
            ps = list(fac)
            tot = Fraction(0)
            for mask in range(1 << len(ps)):
                w = Fraction(1)
                for i, p in enumerate(ps):
                    if (mask >> i) & 1:
                        w /= (p - 2)
                tot += w
            assert tot == gv, r
            # EXACT: d | 2^r - 1 <=> ord_d(2) | r, for prime d
            for p in ps:
                assert r % n_order(2, p) == 0
    avg = [float(sum(gvals[r] for r in range(1, R + 1)) / R) for R in range(1, Rmax + 1)]
    mx = max(gvals, key=lambda r: gvals[r])
    print(f"  S1 exact g(2^r-1) for r <= {Rmax} (sympy factorint): (1/R) sum_(r<=R) g = "
          + ", ".join(f"R={R}:{avg[R - 1]:.4f}" for R in (10, 20, 40, 60, Rmax))
          + f"; max g = {float(gvals[mx]):.3f} at r = {mx};  identity g = sum_(d|m sqfree) w(d) checked r<=30 ({time.time() - t0:.1f}s)")
    # Lemma C2(c): A(E) <= prod_{p | Q_E} (p-1)/(p-2) grows like log E
    prs = set()
    out = []
    for E in range(1, 61):
        prs |= set(factorint((1 << E) - 1))
        prod = 1.0
        for p in prs:
            prod *= (p - 1) / (p - 2)
        if E in (5, 10, 20, 30, 40, 50, 60):
            out.append(f"E={E}: k={len(prs)}, prod={prod:.3f}, prod/log(E+1)={prod / math.log(E + 1):.3f}")
    print("  S2 Lemma C2(c) bound prod_{p|Q_E}(p-1)/(p-2): " + "; ".join(out))
    # pair sums with true Lambda
    N = 1 << n
    lam, _ = von_mangoldt(N)
    _, isp2 = von_mangoldt(2 * N)
    logN = n * math.log(2)
    maxodd = 0.0
    rat_sieve = []
    rat_T = []
    tot_T = 0.0
    for k in range(1, n):
        for j in range(k):
            h = (1 << k) - (1 << j)
            T = float(lam[:N - h] @ lam[h:])
            tot_T += T
            if j == 0:
                maxodd = max(maxodd, T)
                continue
            gh = float(gvals[k - j])
            # #{p <= N : p + h prime}, p + h allowed up to 2N (the quantity bounded by the sieve with x = N)
            cnt = int(np.count_nonzero(isp2[:N + 1] & isp2[h:N + 1 + h]))
            rat_T.append(T / (N * gh))
            rat_sieve.append(cnt / (8 * C2 * gh * N / logN ** 2))
    print(f"  S3 n={n}: max_(k) T(0,k) = {maxodd:.1f} <= 2(n-1)(n log2)^2 = {2 * (n - 1) * (n * math.log(2)) ** 2:.1f}: "
          f"{'OK' if maxodd <= 2 * (n - 1) * (n * math.log(2)) ** 2 else 'FAILED'}")
    print(f"      over 1<=j<k<n: T/(N g(2^(k-j)-1)) in [{min(rat_T):.3f}, {max(rat_T):.3f}] (HL predicts ~2C2(1-h/N) <= {2 * C2:.4f}); "
          f"#{{p<=N: p+h prime}} / (8 C2 g N/log^2 N) in [{min(rat_sieve):.3f}, {max(rat_sieve):.3f}] (sieve bound needs <= 1+o(1))")
    print(f"      (2/N) sum_(j<k) T(j,k) / n^2 = {2 * tot_T / N / n ** 2:.3f}")


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    ns = [int(v) for v in sys.argv[2:]]
    if which in ("exact", "all"):
        exact_part(ns or [6, 8, 10])
    if which in ("lambda", "all"):
        lambda_part(ns or [16, 18, 20])
    if which in ("sieve", "all"):
        sieve_part()


if __name__ == "__main__":
    main()
