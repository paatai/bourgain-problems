#!/usr/bin/env python3
"""AUDIT8-KAM, script a.  All exponent inequalities of Section 13 (Theorem G), written again from the text, for p = 1,...,60.
Notation: every quantity is written as rho_m^x; ab = A^beta, so rho_{m+1} = rho_m^ab.  R^C, Q^C, exp(R_m^{beta/2}) and numbers are absorbed by an
explicit slack 'sl' (rho_m^{-sl}); the text allows R_{m+2}^C <= rho_m^{-1/1000}, and for L >= L_0(p) the slack may be as small as one likes.
'margin' = (exponent that is available) - (exponent that is needed); it has to be >= 0 (>= slack where constants must be absorbed)."""
from fractions import Fraction as F
sl = F(1, 1000)
def table(p):
    P0 = (p + 1) * (p + 2); b0 = P0 + 4; M = 100 * p * p * P0; J = 5 * M; ab = 10**4 * p * (2 * J * b0 + 2); t = F(1, 10**4 * p)      # r_f >= rho_{m+1}^t
    rf = 2 * J * b0 + 2                                      # r_f = rho_m^rf
    rb = lambda D: F(11, 10) + (D - 3) * b0                  # rhob_D without the factors (1-sig)
    o = []
    add = lambda name, m: o.append((name, F(m)))
    # 13.2
    add("J = 500p^2(p+1)(p+2)", -abs(J - 500 * p * p * (p + 1) * (p + 2)))
    add("r_f >= rho_{m+1}^{1/(10^4 p)}", ab * t - rf)
    # Prop. 24/29 with gam = eh^{1/(50(p+1))}
    add("gam^{-p-1} = eh^{-1/50}: eh^{1-1/50} <= eh^0.9 with slack", F(49, 50) - F(9, 10) - sl)
    # 13.5 / 13.6: shell frequencies
    add("del^2 = rho_m^{2p-0.1} <= rho_m^{p+0.8} with slack", 2 * p - F(1, 10) - sl - (p + F(8, 10)))
    add("|delta_m(n)|^* <= R^C rho_m^{p-0.05} <= rho_m^0.9", p - F(5, 100) - sl - F(9, 10))
    # (13.6)
    add("K_old at r_0: rho_m^0.1 R^C <= 1", F(1, 10) - sl)
    add("K_new at r_0: r_0^{2p} R^C <= 1", F(11, 10) * 2 * p - sl)
    # Step D
    for D in (3, 4, 2 * p + 1, 2 * p + 2, 2 * J + 2):
        add("(13.8) chi_D, D = %d: b0(D-2)-P0-0.1 >= 3.5" % D, b0 * (D - 2) - P0 - F(1, 10) - sl - F(35, 10))
    add("rhob_{2J+3} >= r_f (loss (7/8))", rf - rb(2 * J + 3) - sl)
    # X_D: recursion kap_{D+1} <= kap_D + rho^{-P0-0.4}(rho^{M/2-0.1}+kap_D)
    kap = None
    for D in range(3, 2 * p + 2):                            # D = 3..2p+1
        a = F(M, 2) - F(1, 10)
        lo = a if kap is None else min(a, kap)
        new = lo - P0 - F(4, 10) - sl                        # exponent of kap_{D+1} (sum of at most 3 terms: slack)
        if kap is not None: new = min(new, kap - sl)
        claim = F(M, 2) - (D + 1 - 3) * (P0 + 1) - F(1, 10)
        o.append(("kap_%d <= rho^{M/2-(D-3)(P0+1)-0.1}" % (D + 1), new - claim) if D in (3, 2 * p + 1) else ("kap", new - claim))
        chi = lo - P0 - F(1, 10) - sl
        o.append(("|chi_%d|_{rhob'} <= rho^{M/2-2p(P0+1)}" % D, chi - (F(M, 2) - 2 * p * (P0 + 1))) if D == 2 * p + 1 else ("chi", chi - (F(M, 2) - 2 * p * (P0 + 1))))
        kap = claim
    add("rhob' >= rho_m^{2pb0} for D <= 2p+1", 2 * p * b0 - (rb(2 * p + 1) + b0) - sl)
    add("(c): M/2-2p(P0+1)-2pb0 >= M/4", F(M, 2) - 2 * p * (P0 + 1) - 2 * p * b0 - F(M, 4) - sl)
    add("(e): kap_{2p+2} rhob^{-2p} <= rho_m", kap - 2 * p * rb(2 * p + 2) - sl - 1)
    add("e^{-ell_m} terms: only L >= L_0", 0)
    # Lemma 39, exponents of rho = rho_{m+1}
    add("q_*/r_f <= rho^0.39", F(4, 10) - t - sl - F(39, 100))
    add("(A),(B): (rho/r_f)^2 <= rho^1.9", 2 * (1 - t) - sl - F(19, 10))
    add("(E): 0.38(2J-2p) >= 3.7M", F(38, 100) * (2 * J - 2 * p) - sl - F(37, 10) * M)
    add("(E) at r_{m+1}: 3.7M-2(M+10) >= M+60", F(37, 10) * M - 2 * (M + 10) - (M + 60))
    add("(E) at rho: 3.7M-2 >= 3M", F(37, 10) * M - 2 - 3 * M)
    add("P^sm,1 : loss r_f^{-3}: 4M-1/2-3t >= 4M-1", F(1, 2) - 3 * t - sl)
    add("P^sm,1 at r_{m+1}: 4M-1-2(M+10) >= M+60", 4 * M - 1 - 2 * (M + 10) - sl - (M + 60))
    add("P^sm,1 at rho: 4M-3 >= 3M", 4 * M - 3 - sl - 3 * M)
    add("(c) |d_n| <= rho^0.96", 1 - 2 * t - sl - F(96, 100))
    add("(c) out: rho^{p-0.04}", p * (1 - 2 * t) - sl - (p - F(4, 100)))
    add("(c) |gam| >= p+1: rho^{p+0.9}", (p + 1) * (1 - 2 * t) - sl - (p + F(9, 10)))
    add("(c2) rho r_f^{-2p-2} <= rho^0.9", 1 - (2 * p + 2) * t - sl - F(9, 10))
    add("(c3) nu >= 2: r_f^{-2p}(q_*/r_f)^2 <= rho^0.76", F(78, 100) - 2 * p * t - sl - F(76, 100))
    add("(C),(E),P^sm in (c2),(c3): 2M-2p >= 1", 2 * M - 2 * p - 1)
    # KAM
    add("r_{m+1} <= e_{m+1} rhob_0", (M + 10) - (M + 1))
    add("P^low°: rho^{M+50} <= e_{m+1}", 50)
    add("(E)(a): (6/5)^N >= 10 A^beta gives rho_{m+2}^{9M} (factor 2^{10ab} absorbed)", 1)
    add("coefficients change by rho^{0.84M-2p-1} <= rho", F(84, 100) * M - 2 * p - 2)
    add("out: rho^{p-0.04}+2rho^M <= rho^{p-0.05}", min(p - F(4, 100), M) - sl - (p - F(5, 100)))
    # (13.5) q = m+1, in exponents of rho_m: rho^p rho_m^{0.6} etc.
    add("(13.5): rho^{0.9} <= rho_m^{0.6} (rel.)", F(9, 10) * ab - F(6, 10))
    add("(13.5): rho_m^{0.6} <= rho_m^{0.55} with slack", F(5, 100) - sl)
    add("(13.5) at Rot: 0.55 -> 1/2", F(5, 100) / ab * 1)     # exponents of rho_{m-1}; R^C absorbed for L >= L_0
    # 13.8
    add("A^beta >= 10(p+1)", ab - 10 * (p + 1))
    add("rho_{q''}^{0.4} <= rho_q^{p+1}", F(4, 10) * ab - (p + 1))
    add("thr: M/(50(p+1)) >= p+2", F(M, 50 * (p + 1)) - (p + 2))
    add("|[...]| >= 0.48 kap |B|^-p", p - F((p + 1) * 10, 39) - F(48, 100))
    add("0.48 - small >= 1/3", F(48, 100) - F(1, 3))
    # 13.9
    add("(r_*/r_f)^{2p} <= rho_m^{M/5}rho_{m+1}^{1/2}", ab * (p - 2 * p * t - F(1, 2)) - sl - F(M, 5))
    add("rho_m^{M/4} -> rho_m^{M/5}", F(M, 4) - F(M, 5) - sl)
    add("M/2 >= 300, M/5 >= 120", min(F(M, 2) - 300, F(M, 5) - 120))
    add("y moves by r_*^2 chi_* <= rho^{1.4}", F(3, 2) - F(14, 10) - sl)
    add("Independence: 0.9 ab > p+2", F(9, 10) * ab - (p + 2))
    return P0, b0, M, J, ab, o
if __name__ == "__main__":
    for p in (1, 2, 3):
        P0, b0, M, J, ab, o = table(p)
        print(f"p = {p}: P_0 = {P0}, b_0 = {b0}, M = {M}, J = {J}, tuples of length 2J+2 = {2*J+2}, A^beta >= {ab}")
        for n, m in o:
            if n not in ("kap", "chi"): print("   %-78s margin %12.4g %s" % (n, float(m), "" if m >= 0 else "   <<<<<< FAILS"))
    bad = [(p, n, float(m)) for p in range(1, 61) for n, m in table(p)[5] if m < 0]
    mn = {}
    for p in range(1, 61):
        for n, m in table(p)[5]:
            n = n.split(", D =")[0]
            if n not in mn or m < mn[n][0]: mn[n] = (m, p)
    print("p = 1..60: number of inequalities that fail:", len(bad), bad[:10])
    print("smallest margins over p = 1..60:"); [print("   %-78s %10.4g at p = %d" % (n, float(m), p)) for n, (m, p) in sorted(mn.items(), key=lambda t: t[1][0])[:14]]
