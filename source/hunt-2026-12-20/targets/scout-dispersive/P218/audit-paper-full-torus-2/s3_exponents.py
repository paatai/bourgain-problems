"""Exponent bookkeeping of Section 10 of v02, exact rational arithmetic, p = 1,...,400.

A statement  x^{a} * R^C <= x^{b}  (0 < x < 1) is true for L >= L_0 iff a > b strictly
(powers of R are negligible); without the factor R^C it is enough that a >= b.
Every line of 'req' is (name, a, b, strict).
rho = rho_m, rho_+ = rho^{Aa}, Aa = A^alpha >= 10^4 p (2 J beta2 + 2).
"""
from fractions import Fraction as F


def check(p, factor=F(1)):
    b1 = F((p + 1) * (p + 2))
    b2 = b1 + 4
    b3 = 100 * p * p * b1
    J = 5 * b3
    rf = 2 * J * b2 + 2                      # r_fin = rho^rf
    Aa = factor * 10 ** 4 * p * rf           # smallest possible value of A^alpha
    f = rf / Aa                              # r_fin = rho_+^f
    req = []
    S = lambda name, a, b: req.append((name, a, b, True))
    W = lambda name, a, b: req.append((name, a, b, False))
    W("beta3 >= 600", b3, 600)
    W("r_fin >= rho_+^{1/(10^4 p)}", F(1, 10 ** 4 * p), f)
    S("(10.12) K_old", F(1, 10), 0)
    S("(10.12) K_new", F(22, 10) * p, 0)
    S("(10.12) P_sm", 4 * b3, 4 * b3 - F(1, 2))
    S("delta^2 R^C <= rho^{p+0.8}", 2 * (p - F(5, 100)), p + F(8, 10))
    S("R^C delta <= rho^0.9", p - F(5, 100), F(9, 10))
    W("rbar_{2J+3} >= r_fin", rf, 2 * J * b2 + F(11, 10) + F(1, 1000))
    S("(10.14) at rbar', D=3", b2 - b1 - F(1, 10), F(35, 10))
    S("(d) total loss < r_fin^{-3}", 3 * rf, 4 * J * b2 + F(18, 10))
    S("(d) P^{sm,1}", 4 * b3 - F(1, 2) - 3 * f, 4 * b3 - 1)
    # size of X_D : recursion, exponent x_D with x_{D+1} >= min(x_D, -b1-0.4+min(b3/2-0.1, x_D)) - (small)
    small = F(1, 100)
    x = None                                 # X_3 = 0
    for D in range(3, 2 * p + 2):
        cand = -b1 - F(4, 10) + (b3 / 2 - F(1, 10) if x is None else min(b3 / 2 - F(1, 10), x))
        x = cand - small if x is None else min(x, cand) - small
        W(f"x_{D + 1}", x, b3 / 2 - (D + 1 - 3) * (b1 + 1) - F(1, 10))
    S("chi_D, D<=2p+1", b3 / 2 - (2 * p - 2) * (b1 + 1) - F(1, 10) - b1 - F(1, 10), b3 / 2 - 2 * p * (b1 + 1))
    W("rbar' >= rho^{2p b2}", 2 * p * b2, (2 * p - 1) * b2 + F(11, 10) + small)
    W("(c)", b3 / 2 - 2 * p * (b1 + 1) - 2 * p * b2, b3 / 4)
    W("(c) as displayed: 4p b1 + 10p <= 6p b1 <= b3/4", b3 / 4, 6 * p * b1)
    W("(c) as displayed, first", 6 * p * b1, 4 * p * b1 + 10 * p)
    S("(e) X-part", b3 / 2 - 2 * p * (b1 + 1) - 4 * p * p * b2, 1)
    S("(e) Err", F(7, 10), F(65, 100))
    # opening
    S("q_*/r_fin", F(4, 10) - f, F(39, 100))
    W("r_fin^{-(2p+2)}", -(2 * p + 2) * f, -F(4, 10 ** 4))
    jp = 2 * J + 3 - 2 - (2 * p + 1)
    W("(E) j'", jp, 10 * b3 - 2 * p)
    S("(E) sum", F(39, 100) * jp, F(37, 10) * b3)
    S("(E) small radius", F(37, 10) * b3 - 2 * (b3 + 10), b3 + 60)
    S("(E) large radius", F(37, 10) * b3 - 2, 3 * b3)
    S("P^{sm,1} small radius", 4 * b3 - 1 - 2 * (b3 + 10), b3 + 60)
    S("P^{sm,1} large radius", 4 * b3 - 1 - 2, 3 * b3)
    S("(A),(B),(D) norm", 2 * (1 - f), F(195, 100))
    S("d_n", 1 - 2 * f, F(96, 100))
    S("d_n, n in O_+", p * (1 - 2 * f), p - F(4, 100))
    S("|i| >= p+1", (p + 1) * (1 - 2 * f), p + F(9, 10))
    S("(c2) error", 1 - (2 * p + 2) * f, F(9, 10))
    S("(c3) error", F(78, 100) - 2 * p * f, F(75, 100))
    S("coefficients of (C),(E),P^sm", 2 * b3 - 2 * p, 1)
    # KAM
    W("e_hat_N", F(9, 10) * 10 * b3, 9 * b3)
    W("e_N <= rho_{m+2}^{4 b3}", 9 * b3, 4 * b3)
    W("r_0 <= e_0 rbar_0", b3 + 10, b3 + 1)
    S("change of P^{>=3}", F(85, 100) * b3, F(84, 100) * b3)
    S("(c1)", F(84, 100) * b3, b3 / 2)
    S("(c2),(c3)", F(84, 100) * b3 - 2 * p, 1)
    S("twist, KAM part", b3, p + 1)
    S("twist, main error in rho", F(6, 10), F(55, 100))
    S("twist, rho_+^{0.9} against rho^{0.55}", F(9, 10) * Aa, F(55, 100))
    # measure
    W("gamma <= 2 rho^{p+2} in the KAM steps", b3 / (50 * (p + 1)), p + 2)
    W("  = 2p^2(p+2)", b3 / (50 * (p + 1)), 2 * p * p * (p + 2))
    S("later stages", F(4, 10) * Aa, p + 1)
    # end
    W("sum F_j", F(89, 100) * b3, 200)
    W("beta3/4 >= 150", b3 / 4, 150)
    S("(ii) second term", 2 * p * (Aa / 2 - rf), 120 + Aa / 2)
    S("(ii) first term", b3 / 4, 120)
    S("rational independence", F(9, 10) * Aa, p + 2)
    # the alternative
    W("0.48", p - F(p + 1) / F(39, 10), F(48, 100))
    bad = [r for r in req if not (r[1] > r[2] if r[3] else r[1] >= r[2])]
    return req, bad, Aa


worst = {}
for p in range(1, 401):
    for factor in (F(1), F(2), F(10)):
        req, bad, Aa = check(p, factor)
        for b in bad:
            print("FAIL p =", p, "factor", factor, b[0], float(b[1]), float(b[2]))
    if p <= 3:
        b1 = (p + 1) * (p + 2)
        b3 = 100 * p * p * b1
        J = 5 * b3
        print(f"p={p}: beta1={b1} beta2={b1 + 4} beta3={b3} J={J} 2J+2={2 * J + 2} A^alpha>={float(check(p)[2]):.4g}",
              "inequalities:", len(req))
print("done")
