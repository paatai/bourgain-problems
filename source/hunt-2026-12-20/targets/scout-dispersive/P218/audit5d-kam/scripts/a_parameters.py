#!/usr/bin/env python3
"""AUDIT5D-KAM, script a.  All exponent and parameter inequalities of Section 10 (Theorem D), written from the text only.
Everything that is a statement about powers is done with exact rational or interval-safe high precision arithmetic (mpmath, 60 digits);
beta runs over a grid in (0,1).  Large numbers are handled through their logarithms.
"""
from fractions import Fraction as Fr
import math
import mpmath as mp

mp.mp.dps = 60
bad = []


def chk(name, ok):
    if not ok:
        bad.append(name)


# ---------------------------------------------------------------- 1. n, (5/4)^n, (10.1)
betas = [mp.mpf(i) / 200 for i in range(1, 200)]
nmin, nmax, vlo, vhi = 99, 0, mp.inf, {}
for b in betas:
    n = 0
    while mp.mpf(5) / 4 ** 1 and mp.mpf(1.25) ** n < 2 ** (1 + b):
        n += 1
    nmin, nmax = min(nmin, n), max(nmax, n)
    p = mp.mpf(1.25) ** n
    chk(f"(5/4)^n window beta={b}", 2 ** (1 + b) <= p <= mp.mpf(2.5) * 2 ** b)
    v, hi = mp.mpf(2), mp.mpf(2)
    for m in range(1, 4000):
        # r_{m+1} = r_m * prod e_{m,nu}^{0.3},  e_{m+1} = e_m^(2^beta)
        v2 = (v + mp.mpf('0.3') * sum(mp.mpf(1.25) ** nu for nu in range(n))) / 2 ** b
        chk("closed form of r_{m+1}", abs(v2 - (v + mp.mpf('1.2') * (p - 1)) / 2 ** b) < 1e-40)
        chk("lower recursion", v2 >= mp.mpf('2.4') + (v - mp.mpf('1.2')) / 2 ** b - mp.mpf(10) ** -40)
        chk("upper recursion", v2 <= 3 + v / 2 ** b)
        v = v2
        hi = max(hi, v)
        vlo = min(vlo, v)
        if m > 50 and abs(v2 - (mp.mpf('1.2') * (p - 1)) / (2 ** b - 1)) < 1e-12:
            break
    vhi[b] = hi
    chk("e_{m,n} <= e_{m+1}^2", p >= 2 * 2 ** b)
chk("v_m >= 1.8", min(vlo, mp.mpf(2)) >= mp.mpf('1.8'))
print(f"1. n runs over [{nmin},{nmax}] (text: 4..7);  v_1 = 2, inf over m >= 2 of v_m = {mp.nstr(vlo, 6)} (text: v_m >= 1.8); sup v_m: beta=0.5: {mp.nstr(vhi[mp.mpf(100)/200], 5)}, "
      f"beta=0.1: {mp.nstr(vhi[mp.mpf(20)/200], 5)}, beta=0.005: {mp.nstr(vhi[mp.mpf(1)/200], 6)} (finite for each beta, blows up like 1/beta: harmless, only L_0 sees it)")

# ---------------------------------------------------------------- 2. exponents of r in Lemma 16 (rational)
q = Fr(2, 3) - Fr(1, 100)
small = Fr(10)
for p in range(1, 60):
    ex = {"dY/dy": (2 * p + 1) * q - Fr(2, 3) - Fr(1, 100),
          "r^-2 dY/dtheta": (2 * p + 2) * q - 2,
          "r^-1 w dY/dz": (2 * p + 1) * q - 1,
          "ww ddY": 2 * p * q,
          "last sum": Fr(2 * p)}
    m_ = min(ex.values())
    small = min(small, m_)
    chk(f"Lemma 16 exponents p={p}", m_ >= Fr(3, 5))
chk("r^0.6 <= e^1.08", Fr(3, 5) * Fr(9, 5) == Fr(27, 25))
print(f"2. Lemma 16: smallest exponent of r over p = {small} = {float(small):.4f} (text 0.626); r^0.6 <= e_m^1.08 since r_m <= e_m^1.8; margin e_m^0.08")

# ---------------------------------------------------------------- 3. exponents of the KAM step
g, eta = Fr(1, 100), Fr(3, 10)
F1 = 1 - 6 * g                       # |F| <= Q^C L e^{0.94}
chk("F exponent", F1 > Fr(9, 10))
c1 = -2 * eta - Fr(1, 100) + Fr(9, 10) + 1
c2 = 1 + eta
chk("P_+ exponents", c1 > Fr(5, 4) and c2 > Fr(5, 4))
print(f"3. KAM step: |F|: e^{float(F1)} against e^0.9 (needs Q^C Lcal <= e^-0.04); |P_+|: e^{float(c1)} + e^{float(c2)} against e^1.25")
# smallness needed for e^{1.29}+e^{1.30} <= e^{1.25}:
e = mp.mpf(1)
le = 0
while mp.e ** (-mp.mpf('0.04') * le) + mp.e ** (-mp.mpf('0.05') * le) > 1:
    le += 1
print(f"   e^1.29+e^1.30 <= e^1.25 as soon as log(1/e) >= {le}; (sig/(Q Lcal))^kap_0 with sig <= 1/4, Q >= 2 gives log(1/e) >= 2.07*kap_0, so kap_0 >= {math.ceil(le/2.0794)} is enough for this point")

# ---------------------------------------------------------------- 4. total strip loss
S = sum(Fr(1, j * j) for j in range(1, 2000)) + Fr(1, 1999)
chk("strip loss", Fr(21, 100) * S < Fr(1, 2))
print(f"4. total loss of the strips <= {float(Fr(21,100)*S):.4f} * Z_q (text: < 1/2)")


# ---------------------------------------------------------------- 5. (10.5): the true size of the product of suprema
import numpy as np

LN2 = math.log(2)
MMAX = 20000                                  # stages checked one by one; larger m: see tail()
COUNT = {1: 3.0, 2: 5.0, 3: 7.0}              # #B(0,R) <= COUNT[d] R^d for the l^1 ball, R >= 1


def log_loglcal(N, beta, d, ms):
    """log of an upper bound of log Lcal_m for L = 2^N and all m in the array ms.
    Every ring q <= m counts with all its sites, with <j> at the outer radius and with Z_q >= 0.018 R_q^beta."""
    tot = np.full(ms.shape, -np.inf)
    q = 0
    while True:
        q += 1
        logR = (N + q) * LN2
        if beta * logR > 690:
            return tot                         # sigma_j > 1e290: no slow ring among the stages m <= MMAX
        logj = math.log1p(2 * math.exp(-logR)) + logR
        Z = 0.018 * math.exp(beta * logR)
        if q > MMAX or Z / (100.0 * MMAX ** 2) >= (6 * d + 28) * logj:
            return tot                         # ring q and all later rings: every factor is <= 1 (proof of (10.5))
        sel = ms >= q
        sig = Z / (100.0 * (ms[sel] - q + 1.0) ** 2)
        best = np.zeros(sig.shape)
        a0 = np.floor(14 / sig)
        for a in (np.ones_like(sig), 2 * np.ones_like(sig), np.maximum(1, a0), a0 + 1, a0 + 2):
            f = 2 * np.log1p(a) + 6 * (2 * np.log(a) + (d + 1) * logj + np.log1p(np.exp(-2 * np.log(a) - (d + 1) * logj))) - sig * a
            best = np.maximum(best, f)
        with np.errstate(divide='ignore'):
            tot[sel] = np.logaddexp(tot[sel], math.log(COUNT[d]) + d * logR + np.log(best))


def tail(N, beta, d):
    """(10.5) for m > MMAX by the argument of the text: the slow rings have R_q <= Rx, 0.018 Rx^beta = 100 m^2 (6d+28) log(2+Rx)."""
    def crude(m):
        x = 10.0                               # x = log Rx, fixed point iteration
        for _ in range(200):
            x = math.log(100.0 * m * m * (6 * d + 28) * (x + 1) / 0.018) / beta
        logfac = 8 * LN2 + (6 * d + 6) * (x + 1) + 14 * math.log(14 * 100.0 * m * m)
        return math.log(COUNT[d]) + d * x + math.log(logfac)
    m = MMAX
    ok = True
    while m < 10 ** 9:                         # crude() is increasing in m, so one test per dyadic block is enough;
                                               # beyond 10^9 crude(2m) grows by O(d/beta) per block, the right side doubles
        ok = ok and crude(2 * m) <= beta / 2 * (N + m) * LN2
        m *= 2
    return ok


print(f"5. (10.5): L_0 = 2^N such that log Lcal_m <= R_m^(beta/2) for ALL m >= 1 and all L = 2^N', N <= N' <= 1500 (each m <= {MMAX}; larger m by the crude bound)")
ms = np.arange(1, MMAX + 1).astype(float)
for d in (1, 2, 3):
    for beta in (0.25, 0.5, 0.75):
        last, mb = 0, None
        for N in range(1, 1501):
            left = log_loglcal(N, beta, d, ms)
            viol = left > beta / 2 * (N + ms) * LN2
            if viol.any():
                last, mb = N, (int(ms[viol][0]), int(ms[viol][-1]))
        # the crude right side increases with N, so the tail for N = last + 1 implies the tail for all larger N
        chk(f"(10.5) tail d={d} beta={beta}", tail(last + 1, beta, d))
        fin = np.isfinite(log_loglcal(last + 1, beta, d, ms))
        print(f"   d={d} beta={beta}: L_0 = 2^{last + 1}; for L = 2^{last} violated for m in {mb}; at L_0 the first factor > 1 appears at m = "
              + (str(int(ms[fin][0])) if fin.any() else f"> {MMAX}") + f"; tail m > {MMAX} at L_0: {tail(last + 1, beta, d)}")

# ---------------------------------------------------------------- 6. e_m <= (sig_m/(Q_m Lcal_m))^kap0, Lemma 17, Prop. 18 for all m
print("6. smallest N (L = 2^N) such that for all m <= 300:  kap0*(log(100 m^2)+kap1 log R_m + R_m^{beta/2}) <= R_m^beta,")
print("   Lemma 17: 7*4^7 (r_m/r_{m+1})^2 e^{-ell_m} <= e_{m+1}^2,  Lemma 16 (T_m): R_m^20 r_m^-2 e^{-ell_{m-1}+2} <= e_m/8,  Prop. 18 sum <= R_m^-2,")
print("   C sig_m^-1 |Lam^+|^2 e_m^0.9 <= 1;  kap1 = 5d/2+3, kap2 = 14d+13, C_W and D_0 taken as 10, kap0 = 100 and 1000")
for d in (1, 3):
    for beta in (mp.mpf('0.2'), mp.mpf('0.5'), mp.mpf('0.8')):
        for kap0 in (100, 1000):
            kap1, kap2 = mp.mpf(5 * d) / 2 + 3, 14 * d + 13
            n = 0
            while mp.mpf(1.25) ** n < 2 ** (1 + beta):
                n += 1
            Nn = 1
            while True:
                logL = Nn * mp.log(2)
                ok = True
                v = mp.mpf(2)
                for m in range(1, 301):
                    logR = logL + m * mp.log(2)
                    Rb = mp.e ** (beta * logR)
                    ell = mp.e ** ((1 + beta) / 2 * logR)
                    ellm1 = mp.e ** ((1 + beta) / 2 * (logR - (mp.log(2) if m > 1 else 0)))
                    v2 = (v + mp.mpf('1.2') * (mp.mpf(1.25) ** n - 1)) / 2 ** beta
                    c = [kap0 * (mp.log(100 * m * m) + kap1 * logR + mp.e ** (beta / 2 * logR)) <= Rb,
                         mp.log(7 * 4 ** 7) + 2 * (v2 * 2 ** beta - v) * Rb - ell <= -2 * 2 ** beta * Rb,
                         20 * logR + 2 * v * Rb - ellm1 + 2 <= -Rb - mp.log(8),
                         mp.log(7 * 21 * 4 * 100) + (2 * d + kap2 + 1) * logR + 2 * d - Rb / 100 <= -2 * logR,
                         mp.log(100 * m * m * 1000) + 2 * d * logR + 2 * d - mp.mpf('0.9') * Rb <= 0]
                    if not all(c):
                        ok = False
                        break
                    v = v2
                if ok:
                    break
                Nn += 1
            print(f"   d={d} beta={mp.nstr(beta,2)} kap0={kap0}: L_0 = 2^{Nn} (log10 L_0 = {Nn*math.log10(2):.1f})")

# ---------------------------------------------------------------- 7. sum over k (10.3), uniform in the number of modes
print("7. (10.3): product over |j| <= R of (1+2 sum_q 1/(1+q^2 <j>^{d+1})), and the bound exp(4 sum <j>^{-d-1})")


def sphere(d, r):
    """number of x in Z^d with |x|_1 = r"""
    if r == 0:
        return 1
    return sum(2 ** i * math.comb(d, i) * math.comb(r - 1, i - 1) for i in range(1, d + 1))


for d in (1, 2, 3):
    lp, bd = 0.0, 0.0
    out = []
    for r in range(0, 200001):
        a = float(2 + r) ** (d + 1)
        # sum_{q>=1} 1/(1+q^2 a) = (pi/sqrt(a) coth(pi/sqrt a) - 1)/2
        t = math.pi / math.sqrt(a)
        s = (t / math.tanh(t) - 1) / 2 if t > 1e-4 else math.pi ** 2 / (6 * a)
        c = sphere(d, r)
        lp += c * math.log1p(2 * s)
        bd += c * 4 / a
        if r in (10, 1000, 200000):
            out.append((r, round(lp, 5), round(bd, 5)))
    chk("C_W", lp <= bd)
    print(f"   d={d}: (R, log product, log bound) = {out}")

print("FAILED:" if bad else "ALL CHECKS OK", bad[:5])
