# Audit of Theorem F (Section 12): (1) all fixed exponents, exact arithmetic; (2) all conditions "for L >= L_0" in double logarithms, m = 0..60.
# a = A^beta >= 1e7: rho_m = rho_{m+1}^{1/a}.  Unit of every exponent in part (1): powers of rho = rho_{m+1}, losses R^C counted as rho_m^{-1/1000}-type powers (delta = 1e-9 in the unit rho).
import math
from fractions import Fraction as F
J = 1300; ok = lambda n, l, s, r: print("%-88s %14.6f %s %12.6f  %s" % (n, float(l), s, float(r), "ok" if ((l >= r) if s == ">=" else (l <= r)) else "*** FAILS"))
def part1(a):
    rf = F(20 * J + 2, a); d = F(1, 1000) * F(50, a)                                                   # r_f = rho^rf;  50 factors R^C <= rho_m^{-1/1000}
    print("\n(1) exponents of rho = rho_{m+1}, A^beta = %.2e, J = %d, exponent of r_f: %.6f" % (a, J, float(rf)))
    ok("r_f >= rho^0.005", rf, "<=", F(5, 1000))
    ok("rhob_{2J+3} = (1-sig)^{2J} rho_m^{20J+1.1} >= r_f (exponents of rho_m; spare 0.9)", F(20 * J + 1) + F(1, 10), "<=", 20 * J + 2)
    ok("q_*/r_f = 3 rho^0.4/r_f <= rho^0.39", F(4, 10) - rf - d, ">=", F(39, 100))
    ok("(12.4) P^high part at r_0 = rho_m^1.1: rho_m^{0.1} R^C (exponent of rho_m)", F(1, 10) - F(5, 100), ">=", 0)
    ok("(12.4) P^sm <= rho^1900: R^C rho^2000", 2000 - d, ">=", 1900)
    ok("chi_D at rhob' (exponent of rho_m, D = 3): 10(D-2) - 6.1 - log 2", F(39, 10) - F(1, 1000), ">=", F(35, 10))
    ok("16 f <= rho_m with f = R^C rho_m^3.5 -> 3.4 (exponent of rho_m)", F(34, 10) - F(1, 100), ">=", 1)
    ok("(d) losses of the 2J steps: (4 rho_m^-20)^{2J} rho_m^-1.8 <= r_f^-3 (exponents of rho_m)", 40 * J + 2 + 1, "<=", 3 * (20 * J + 2))
    ok("P^{sm,1}: 1900 - 3 rf >= 1800", 1900 - 3 * rf, ">=", 1800)
    ok("(E): nu >= 2J-2 = 2598; 0.38 nu - 2*310 at r = rho^310", F(38, 100) * (2 * J - 2) - 620 + 2 * rf - d, ">=", 366)
    ok("(E) at r = rho: 0.38 nu - 2", F(38, 100) * (2 * J - 2) - 2 + 2 * rf - d, ">=", 980)
    ok("P^{sm,1} o Op at r = rho^310", 1800 - 620 - d, ">=", 1100)
    ok("P^low at the start of the KAM steps: 366 - log 2 >= 360 >= 300 (= e_{m+1})", 366, ">=", 360)
    ok("(A),(B),(D)>=2: (rho/r_f)^2", 2 - 2 * rf - d, ">=", F(195, 100))
    ok("err_n: (3 rho/r_f^2)^2", 2 - 4 * rf - d, ">=", F(19, 10))
    ok("|delta_{m+1}|: r_f^-2 rho", 1 - 2 * rf - d, ">=", F(95, 100))
    ok("(b) D-part: rho/r_f^4", 1 - 4 * rf - d, ">=", F(9, 10))
    ok("(b) quartic, nu >= 2: r_f^-2 (rho^0.39)^2", F(78, 100) - 2 * rf - d, ">=", F(76, 100))
    ok("KAM: r_{m+1} = rho^310 <= e_{m+1} rhob_0 = rho^301", 310, ">=", 301)
    ok("KAM: r_{nu+1} <= e_{nu+1} rhob_{nu+1}: exponent of eh_nu 0.3+1", F(13, 10), ">=", F(5, 4))
    N = 0
    while F(6, 5)**N < 10 * a: N += 1
    print("   N = %d, N_* = N+2J+1 = %d; strips lose 2N_* sum 1/(8N_*(k^2)) = pi^2/24 = %.3f of Str_q" % (N, N + 2 * J + 1, math.pi**2 / 24))
    ok("KAM end: 300*(6/5)^N/a (minus 1 for constants) >= 2990", (300 - 1) * F(6, 5)**N / a, ">=", 2990)
    ok("(c) KAM changes of P^high: 0.85*300 - 1 at 7rho/8; coefficients lose 2", F(85, 100) * 300 - 1, ">=", 250)
    ok("chi_*: 2(8 rho^{1/2}/r_f)^2 <= rho_m^180 rho^{1/2}/2", 1 - 2 * rf - d, ">=", F(1, 2) + F(180, a))
    ok("(12.9): |y'-y| <= 64 rho chi_* -> 1.4", F(3, 2) - d, ">=", F(14, 10))
    ok("convergence: t_0 = rho^-0.4, t_0 chi_* small, t_0 y' <= rho_m^2/4, t_0 z' <= rho_m/2", F(49, 100) - F(4, 10), ">=", F(2, a))
    ok("independence: rho_{m+1}^0.9 against rho_m^3 (exponents of rho_m)", F(9, 10) * a, ">=", 3 + 1)
    ok("(12.12) y-term: rho_{q-1}^-3 rho_q^1.4 against rho_q^{1/2} rho_{q-1}^{0.2}", F(14, 10) - F(3, a), ">=", F(1, 2) + F(2, 10 * a))
    ok("measure: thr/twist = 2 rho_m^3/rho_m, exponent of rho_m", 2, ">=", 1)
def LL0(b, d, c, k0):
    """smallest log L such that all scale conditions hold for m = 0..60; C = c kap_2, kap_2 from (P5) in the form 'linear forms' (iv): s = 1/4, b = 2M+5, M = 2J+2."""
    M = 2 * J + 2; k2 = d * (2 * (M) + 6) * 1.0 + 4 * (M + 2) * d; C = c * k2; la = math.log(math.ceil(10**(7 / b))) if 7 / b < 300 else 7 / b * math.log(10); a = math.exp(b * la)
    N = math.ceil(math.log(10 * a) / math.log(1.2)); Ns = N + 2 * J + 1
    def good(x1):
        for m in range(0, 61):
            x = x1 + m * la; ly = b * x                                                               # log R_m, log of R_m^beta = log log(1/rho_m)
            if math.log(C) + math.log(x + 2 * la) > ly - math.log(1000): return "(a) R_{m+2}^C <= rho_m^{-1/1000}"
            if math.log(C) + b * (x + 2 * la) > (1 + b) / 2 * x - math.log(10): return "(b) rho_{m+2}^{-C} <= exp(ell_m/10)"
            if m >= 1:
                # log of L_m: modes of ring q <= m, sigma = R_q^beta/(80 N_* (m-q+1)^2)
                T = 0.
                for q in range(1, m + 1):
                    X = x1 + q * la; ls = b * X - math.log(80 * Ns * (m - q + 1)**2); s = math.exp(min(ls, 700))
                    f = lambda t: 2 * math.log(1 + t) + 6 * (2 * math.log(t) + (d + 1) * X + 1e-9) - s * t
                    g = max(f(1), f(2), f(max(1, 14 / s)))
                    if g > 0: T += math.exp(min(700, d * (X + math.log(3)))) * 2 * g
                if T > 0 and math.log(T) > b / 2 * x: return "(c) L_m <= exp(R_m^{beta/2})"
                if math.log(300) + ly < math.log(k0) + math.log(2 * math.log(16 * Ns * (m + 1)**2) + C * (x + la) + math.exp(min(700, b / 2 * x))): return "(d) KAM smallness"
                if ly < math.log(40): return "(e) strips"
        return None
    x = 5.
    while True:
        r = good(x)
        if r is None: return k2, C, a, la, x, last
        last = r; x *= 1.01
if __name__ == "__main__":
    part1(10**7); part1(10**9)
    print("\n(2) d beta  c  kap_0 |  kap_2     C    log10 A | log10 L_0 | -log10 of the largest action rho_1 | last condition to become true")
    for d, b in ((1, .1), (1, .25), (1, .5), (1, .75), (1, .9), (2, .5), (3, .5)):
        for c, k0 in ((3, 1e3), (100, 1e6)):
            k2, C, a, la, x, last = LL0(b, d, c, k0)
            print("    %d %.2f %3d %.0e | %.1e %.1e %6.1f | %7.1f | 10^%.1f | %s" % (d, b, c, k0, k2, C, la / math.log(10), x / math.log(10), (b * (x + la) - math.log(math.log(10))) / math.log(10), last), flush=True)
    print("\n(3) geometry of the rings.  Needed: ell_m <= R_m/100 (in_m and out_m disjoint, the two boundaries of a ring far apart).  It follows from the second relation of 12.1 with C >= 1: ell_m/R_m = R_m^{-(1-beta)/2} <= A^{-2 beta}/10 <= 1e-15.")
    print("    Not needed (only for the coarse wording of Lemma 35(a)): ell_{m+1} <= R_m/100; it follows from the same relation if C >= A.  Smallest log10 L for it:")
    for b in (.1, .25, .5, .75, .9): la = 7 / b; print("    beta %.2f: log10 L >= %.1f" % (b, max(0., ((1 + b) / 2 * la + 2) / ((1 - b) / 2) - la)))
