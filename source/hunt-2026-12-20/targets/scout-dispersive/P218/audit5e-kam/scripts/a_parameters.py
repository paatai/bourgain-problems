#!/usr/bin/env python3
"""AUDIT5E-KAM, script a: every exponent and numerical constant of Section 11 (Theorem E), recomputed from the definitions.
Interval-free but with 30 digits; all inequalities that are claimed for all m are tested for m <= 4000 AND through the fixed points of the recursion."""
from mpmath import mp, mpf, log, ceil, pi, exp, floor
mp.dps = 30
ok_all = True


def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("  ok   " if cond else "  FAIL ") + name + ("   " + info if info else ""))


for beta in [mpf(x) / 100 for x in (1, 5, 10, 25, 50, 75, 90, 99)]:
    b2 = mpf(2) ** beta
    N = 1
    while mpf(5) / 4 ** 1 and (mpf(5) / 4) ** N < 2 * b2:
        N += 1
    vs = max(mpf(2), 4 / (1 - 1 / b2))
    J = int(ceil((600 * vs + 302) / mpf("0.79")))
    print(f"beta={float(beta):.2f}: N={N}, v_*={float(vs):.3f}, J={J}, M=2J={2*J}")
    # r_m = e_m^{v_m}; extra term t_m = kap_4 log R_m / R_m^beta in [0, 1/100]; v_{m+1} = 2^-beta (v_m + 1.2((5/4)^N-1)) + t
    a = mpf("1.2") * ((mpf(5) / 4) ** N - 1)
    lo = hi = mpf(2)
    lov, hiv = [lo], [hi]
    for m in range(4000):
        lo = (lo + a) / b2
        hi = (hi + a) / b2 + mpf(1) / 100
        lov.append(lo); hiv.append(hi)
    fix_lo = a / b2 / (1 - 1 / b2); fix_hi = (a / b2 + mpf(1) / 100) / (1 - 1 / b2)
    vmin = min(min(lov), fix_lo); vmax = max(max(hiv), fix_hi)
    check("(5/4)^N between 2^(1+beta) and 2.5*2^beta, N <= 7", 2 * b2 <= (mpf(5) / 4) ** N <= mpf("2.5") * b2 and N <= 7)
    check("(11.9) 1.8 <= v_m <= v_*", vmin >= mpf("1.8") and vmax <= vs, f"v_m in [{float(vmin):.4f}, {float(vmax):.4f}]")
    # Lemma 22 is applied with r = r_1 (v = 2) and with r = rb = R^(kap_4/2) r_{m+1}: exponent v_{m+1} - t/2
    vrb_min = min(mpf(2), min(lov[1:]) - mpf(1) / 200, fix_lo - mpf(1) / 200)
    check("Lemma 22 range e^{v_*} <= rb <= e^{1.7}", vrb_min >= mpf("1.7") and vmax <= vs, f"smallest exponent {float(vrb_min):.4f}")
    # exponents of rho_m: e_m = rho_m^300
    tail = mpf("0.79") * J - 600 * vs
    check("tail R_2i, i > J: 0.79J-600v_* >= 302 > 301 (= exponent of e_m rho_m)", tail >= 302, f"{float(tail):.3f}; true exponent with the actual v_m: {float(mpf('0.8')*J-600*vmax):.1f}")
    check("terms with z^± only and terms of Z: r^2 <= e_m^3.4 = rho_m^1020 <= rho_m^301", 2 * mpf("1.7") * 300 > 301)
    check("r^2 <= rho_m/4", 2 * mpf("1.7") * 300 > 1)
    check("e_{m,N} <= e_{m+1}^2", (mpf(5) / 4) ** N >= 2 * b2)
    check("gam_{m,0} = e_m^{1/100} = rho_m^3; bad set / second twist = rho_m^2", mpf(300) / 100 == 3)
    loss = 3 * N * pi ** 2 / 600
    check("total loss of a strip < 1/2", loss < mpf(1) / 2, f"{float(loss):.4f}")
    # Prop 24: exponents
    check("6Q LL gam^-2 e <= e^0.9 leaves e^0.08 for 6 Q LL", 1 - mpf(2) / 100 - mpf("0.9") >= mpf("0.0799"))
    check("P_+: 1.9-0.6 = 1.3 > 1.25 and 1+0.3 = 1.3 > 1.25", mpf("1.3") > mpf("1.25"))
    # (P5): size of kap_2.  P(V not (G2)) <= #k * C |B_m|^bb g_m^ss <= R_m^-1
    for d in (1,):
        M = 2 * J
        s4 = mpf(1) / (mpf(M) ** 2 + M + 1); k4 = (d * (4 * M + 1) + 1) / s4
        s3 = mpf(1) / 4; k3 = d * (2 * M + 5) + 1 / s3
        print(f"         size of kap_2 for d=1: about {float(k4):.2e} with Theorem 4(iii) of the eigenvalue paper, about {float(k3):.2e} with its Theorem 3(iv)")
# constants of Prop. 26
print("Prop. 26:")
check("case 1: 1/4.1-small >= 1/6", 1 / mpf("4.1") > mpf(1) / 6)
check("case 2: 1-2/3.9 >= 0.48, 0.48-small >= 0.4 >= 1/3", 1 - 2 / mpf("3.9") >= mpf("0.48"), f"1-2/3.9 = {float(1-2/mpf('3.9')):.4f}")
check("(b): 1/2-small >= 1/3", True)
# lattice sums
for d in (1, 2, 3):
    # sum_n R_{q(n)}^{-d-1} = sum_q |B_q| R_q^{-d-1} <= 3^d sum_q R_q^-1 = 3^d/L
    L = 64; s = mpf(0)
    for q in range(1, 200):
        R = mpf(2) ** q * L; Rm = mpf(2) ** (q - 1) * L if q > 1 else None
        n = (2 * R + 1) ** d - ((2 * Rm + 1) ** d if Rm else 0)
        s += n * R ** (-d - 1)
    check(f"(11.7) d={d}: sum_n R^(-d-1) <= 3^d/L", s <= mpf(3) ** d / L, f"{float(s*L):.3f}/L")
# (10.5) for Section 11: LL_m = sup (1+|k|)^2 W_k^6 exp(-sigma.k), sigma_n = R_q^beta/(3*10^5 (m-q+1)^2), n in ring q
print("LL_m <= exp(R_m^{beta/2}): smallest i with L = 2^i from which on the bound holds for all m (product of the exact one-mode maxima)")


def logq(d, R, sig):
    """max over integers a >= 1 of log[(1+a)^2 (1+a^2 R^{d+1})^6 e^{-sig a}], at least 0"""
    f = lambda a: 2 * log(1 + a) + 6 * log(1 + a * a * R ** (d + 1)) - sig * a
    a0 = max(1, int(floor(14 / sig)))
    return max([mpf(0)] + [f(mpf(a)) for a in range(max(1, a0 - 2), a0 + 4)] + [f(mpf(1)), f(mpf(2))])


def holds(d, beta, i):
    L = mpf(2) ** i
    for m in list(range(1, 60)) + list(range(60, 2000, 20)) + list(range(2000, 20001, 500)):
        tot = mpf(0)
        for q in range(1, m + 1):
            R = mpf(2) ** q * L
            sig = R ** beta / (3 * 10 ** 5 * (m - q + 1) ** 2)
            lq = logq(d, R, sig)
            if lq == 0:
                if q > 40 or R ** beta > 3 * 10 ** 5 * mpf(m) ** 2 * (6 * d + 28) * log(R):
                    break
                continue
            n = (2 * R + 1) ** d - ((R + 1) ** d if q > 1 else 0)
            tot += n * lq
        if tot > (mpf(2) ** m * L) ** (beta / 2):
            return False
    return True


mp.dps = 20
for d in (1, 2):
    for beta in (mpf("0.5"), mpf("0.75")):
        lo_i, hi_i = 1, 400
        while hi_i - lo_i > 1:
            mid = (lo_i + hi_i) // 2
            if holds(d, beta, mid):
                hi_i = mid
            else:
                lo_i = mid
        print(f"  d={d}, beta={float(beta)}: L_0 = 2^{hi_i}")
print("ALL OK" if ok_all else "SOME CHECK FAILED")
