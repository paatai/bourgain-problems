#!/usr/bin/env python3
"""The scheme of CONSTRUCTOR4-frozen-1350.md with numbers: p = 1, d = 1, mu = 1.  All quantities are kept as natural
logarithms.  Slow factors are NOT dropped: every "for small delta" inequality of Sections 3-6 is evaluated with explicit
constants, C = CC for all constants of the type C(V,p,lam,S).  Aim: (1) is the set of admissible delta non-empty,
(2) is the same delta admissible for ALL nu (uniformity in nu), (3) what are the sizes.
"""
import math
import sys

iota = 1e-3
p, d, mu, J = 1, 1, 1.0, 999
M = (J + 1) * p + 1
rp = (J + 1) ** 2 * p + 1
a = mu / (32 * rp)
kap = 4 * a * (M - 1)
CC = 100.0
lam = 1.0
R0 = 10.0


def seq(l0, nu, case):
    l = l0 * 1.2 ** nu
    sig = 1 / (20 * (nu + 1) ** 2)
    K = 2 / sig * l
    L = 12 / (5 * kap) * l
    if case == "one":
        b = 1
    elif case == "two":
        b = 2
    else:
        b = 1 + max(0.0, math.floor(math.log2(2 * L / R0)))
    logN = math.log(CC) + (2 * d + 1) * math.log(1 + L)     # (P2) with x = 0
    logTh = b * math.log(1 / math.tanh(sig / 4))
    logKk = b * math.log(2 * K + 1)
    return dict(l=l, sig=sig, K=K, L=L, b=b, logN=logN, logTh=logTh, logKk=logKk)


def ineqs(l0, nu, case):
    """list of (name, log(LHS/RHS)); all must be <= 0"""
    q = seq(l0, nu, case)
    l, sig, K, b, N, Th, Kk = q['l'], q['sig'], q['K'], q['b'], q['logN'], q['logTh'], q['logKk']
    n = seq(l0, nu + 1, case)
    lC, ln = math.log(CC), math.log
    e = lambda x: -x * l            # log eps_nu^x
    ld = -l0 / (2 * M - 1)          # log delta
    out = []
    A = out.append
    F2, F85 = ln(2), ln(8)
    if nu == 0:
        A(("start: C r^4", lC + ln(2) + e(1.5) - e(1)))
        A(("start: C delta^{2M}", (2 * M) * (ln(5)) * 0 + lC + ln(2) + ld))   # C' delta <= 1/2, C' := CC (see text)
        A(("r_0 <= delta", e(.375) - ld))
    A(("rho' <= rho/8", ln(8) - 9 * iota * .2 * l))
    A(("r' <= r/4", ln(4) - .375 * .2 * l))
    A(("||Qh||", N + e(.25 - 3 * iota) - e(.25 - 4 * iota)))
    A(("||dQh||", ln(2) + N + e(.25 - 18 * iota) - e(.25 - 19 * iota)))
    A(("(4.2) g", ln(16) + e(iota)))
    A(("(4.2) Qh", ln(8) + e(iota)))
    A(("St2 Lipschitz", ln(2 * (K + 2) * CC) + e(iota)))
    A(("St3 added term", ln(b * K * CC * 2) + N + e(.75 - 8 * iota)))
    f0 = ln(2) + Th + e(1 - 8 * iota)
    f1 = ln(4) + N + Th + e(1 - 9.5 * iota)
    f2 = ln(16) + 2 * N + Th + e(1 - 11 * iota)
    top = max(f0, f1, f2) + ln(3)
    A(("(4.8)", top - e(1 - 12 * iota)))
    A(("dF/dth", -ln(sig) + e(iota)))
    A(("y stays", ln(8) + e(1 - 13 * iota) - e(15 * iota)))
    A(("th stays", ln(8 / sig) + e(1 - 27 * iota)))
    A(("z stays", ln(64) + e(1 - 12 * iota) - e(.75 + 3 * iota)))
    A(("(4.9) I", ln(16) + e(2 * iota)))
    A(("|Phi-1|_*", ln(8) + e(.625 - 15 * iota) - e(.6)))
    A(("sig >= eps^{3/8}/4", e(.375) - ln(4) - ln(sig)))
    A(("(4.10)", ln(4) + e(.225) - e(.2)))
    A(("P>=3", ln(32) + e(1 + 9 / 40) - e(1.2)))
    A(("tail", ln(48) + Th + e(2) - e(1.2)))
    er = ln(2 * b * CC) + N + e(.75 + 1 - 13 * iota)
    A(("Er <= eps^{3/2}", er - e(1.5)))
    A(("Er", ln(16) + e(1.5) - e(1.2)))
    A(("G_t", ln(20) + Th + e(iota)))
    A(("{G,F}", max(ln(2 * b * 16 / sig) + e(2 - 28 * iota), ln(256) + N + e(1.25 - 16 * iota)) - e(1.25 - 17 * iota)))
    A(("{G,F} small", ln(16) + e(1.25 - 17 * iota) - e(1.2)))
    A(("St6a", ln(8 * CC) + 2 * M * ld * 0 + e(1.2)))
    x = (5 / 12) * (1 - 14 * iota) + .75
    A(("St6b normal", ln(16 * CC) + N + n['logN'] + 10 * ln(1 + 2 * q['L']) - 1.2 * l * (x - 1)))
    A(("St6b S", ln(16 * CC) + N + n['logN'] + 10 * ln(1 + 2 * q['L']) - 1.2 * l))
    A(("St6c", ln(8 * CC) - 1.2 * l * .5))
    A(("L8 other part", ln(8 * (b + 2) / (p * abs(lam))) + ln(3) + e(.25 - 14 * iota) - e(6 * iota)))
    A(("L8 Prob(Zone)", ln(16 / (p * abs(lam))) + Kk + ln(6) + 2 * N + e(iota)))
    A(("freq", ln(4 * CC) + 10 * ln(1 + 2 * q['L']) + N + e(iota)))
    A(("k.om > 0", ln(4 * K) + e(1 - 16 * iota - 8 * iota)))
    A(("X_P", ln(2) + e(.625 - 3 * iota) - e(.6)))
    return out


def ok(l0, case, numax=80):
    worst = (-1e99, None, None)
    for nu in range(numax):
        for name, v in ineqs(l0, nu, case):
            if v > worst[0]:
                worst = (v, name, nu)
    return worst


for case in ("one", "two", "I"):
    lo, hi = 1.0, 1e12
    while hi / lo > 1.0001:
        mid = math.sqrt(lo * hi)
        if ok(mid, case)[0] <= 0:
            hi = mid
        else:
            lo = mid
    l0 = hi * 1.02
    w = ok(hi, case)
    print(f"\n=== p = 1, d = 1, mu = 1, S: {case};  a = {a:.3e}, kappa = {kap:.4e}, M = {M}, all constants C = {CC:g}")
    print(f"smallest admissible log(1/eps_0) = {hi:.4g}, that is log10(delta) = {-hi/(2*M-1)/math.log(10):.2f};  last inequality: {w[1]} at nu = {w[2]}")
    for nu in range(4):
        q = seq(l0, nu, case)
        lg = lambda x: -x * q['l'] / math.log(10)
        print(f"  nu={nu}: log10 eps={lg(1):.4g} r={lg(.375):.4g} al={lg(8*iota):.4g} rho={lg(9*iota):.4g}  sig={q['sig']:.4g} K={q['K']:.3g} "
              f"L={q['L']:.3g} b={q['b']:.0f} log10N={q['logN']/math.log(10):.3g} log10Th={q['logTh']/math.log(10):.3g} log10#Kk={q['logKk']/math.log(10):.4g}")
    # uniformity: the maximum of every margin over nu; is it attained at nu = 0,1 and decreasing afterwards?
    names = [n for n, _ in ineqs(l0, 1, case)]
    first = dict(ineqs(l0, 0, case))
    notdec = []
    for i, name in enumerate(names):
        vals = [dict(ineqs(l0, nu, case))[name] for nu in range(1, 80)]
        if max(vals) > 0:
            notdec.append((name, max(vals)))
    print("  positive margins for nu = 1..79:", notdec, ";  slowest at nu = 79:", max(ineqs(l0, 79, case), key=lambda t: t[1])[0])
    # Lemma 8: total excluded measure
    tot = sum(math.exp(-iota * l0 * 1.2 ** nu) for nu in range(80))
    print(f"  sum eps_nu^iota = {tot:.3e},  2 eps_0^iota = {2*math.exp(-iota*l0):.3e},  delta^(2p) = {math.exp(-2*p*l0/(2*M-1)):.3e}")
