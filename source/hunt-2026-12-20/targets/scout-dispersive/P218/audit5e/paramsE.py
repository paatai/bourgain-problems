# Audit of Section 11: all inequalities "for L >= L_0", in (double) logarithms, for m = 1..20 and a geometric grid of m up to 14000.
# v_* = max(2, 4/(1-2^{-beta})), J = least integer with 0.79 J >= 600 v_*+302.  Generic constant C (every exponent of R_m, every factor) = max(1e8, 1e3 (d+1) J^4)
# (kap_2 from (P5) with M = 2J, s = 1/(M^2+M+2), b = 4M+1 is computed and printed; it is below C), kap_3 = 3 kap_2, kap_4 = C, kap_1 = 10 C, kap_0 = 1e6.
import math
from fractions import Fraction as Fr
log = math.log
MGRID = sorted(set(range(1, 21)) | {int(20 * 1.15**i) for i in range(48)})

def la(*t): M = max(t); return M + log(sum(math.exp(u - M) for u in t))
def Nval(b):
    n = 0
    while 1.25**n < 2**(1 + b): n += 1
    return n
def vstar(b): return max(2., 4 / (1 - 2**-b))
def Jval(b): return math.ceil((600 * vstar(b) + 302) / 0.79)
def kap2(b, d): M = 2 * Jval(b); return (M * M + M + 2) * (d * (4 * M + 1) + d * M + 1 + 1)         # R^{dM + d(4M+1)} g^s <= R^{-1-1}

def logLm(m, x1, b, d):
    """log of the bound of log L_m, L_m = sup_k (1+|k|)^2 W_k^6 exp(-sum sigma_l |k_l|): all modes of all rings q <= m are taken"""
    T = []
    for q in range(1, m + 1):
        x = x1 + q * log(2); sig = math.exp(min(700, b * x)) / 3000 / (100 * (m - q + 1)**2)
        def f(a): return 2 * log(1 + a) + 6 * la(0., 2 * log(a) + (d + 1) * x) - sig * a
        a0 = max(1, int(14 / sig)) if sig < 14 else 1; g = max(f(a) for a in {1, 2, 3, max(1, a0 - 1), a0, a0 + 1, 2 * a0, max(1, a0 // 2)})
        if g <= 0: break
        T.append(d * (x + log(3)) + log(g))
    return la(*T) if T else -math.inf

def checks(x1, b, d, k0=1e6):
    bad = set(); N = Nval(b); vs = vstar(b); J = Jval(b); C = max(1e8, 1e3 * (d + 1) * J**4); lC = log(C); k1 = 10 * C; k4 = C; v = 2.0; inc = 1.2 * (1.25**N - 1)
    for m in range(1, 14001):
        x = x1 + m * log(2); xp = x + log(2); xm = max(x1 + log(2), x - log(2)); Rbp = b * xp
        vN = v + inc; vn = 2**-b * vN + math.exp(log(k4) + log(xp) - Rbp)                        # r_{m,N} = e_m^{vN}, r_{m+1} = e_{m+1}^{vn}
        vb = vn - .5 * math.exp(log(k4) + log(xp) - Rbp)                                         # rb = e_{m+1}^{vb}
        if m in MSET:
            Rb = b * x; ell = (1 + b) / 2 * x; ellm = (1 + b) / 2 * xm; lx = log(x)
            if lC + log(xp) > b * xm - log(3e5): bad.add("(a) R_{m+1}^C <= rho_{m-1}^{-1/1000}")
            if lC + Rbp > ellm - log(10): bad.add("(b) e_{m+1}^{-C} <= exp(ell_{m-1}/10)")
            if not (1.8 <= vn <= vs and 1.7 <= vb <= vs): bad.add("(c) (11.9)")
            if Rb < log(k0) + la(log(log(100 * m * m)), log(k1) + lx, b / 2 * x): bad.add("(d) e_m <= (sig/(Q L_m))^kap_0")
            if logLm(m, x1, b, d) > b / 2 * x: bad.add("(e) L_m <= exp(R_m^{beta/2})")
            if m == 1 and Rb < log(12000): bad.add("(f) strips >= 2")
            # Lemma 22(a): J(0.8/300 R^b - C log R) - 2 v_* R^b - log C >= 301/300 R^b + log 3
            if J * .8 / 300 - 2 * vs - 301 / 300 <= 0 or la(log(J) + lC + lx, log(log(3 * C))) > log(J * .8 / 300 - 2 * vs - 301 / 300) + Rb: bad.add("(g1) high degrees")
            if la(lC + lx, log(2 * vs + 301 / 300) + Rb, log(log(3 * C))) > ell - log(2): bad.add("(g2) mixed terms")
            if la(lC + lx, log(log(3 * C))) > log(3.4 - 301 / 300) + Rb: bad.add("(g3) quadratic terms")
            if la(lC + lx, log(2 * vs) + Rb, log(4 + log(C))) > ell - log(2): bad.add("(h) Lemma 22(b)")
            if la(lC + lx, log(2 * vN) + Rb, log(2) + Rbp) > ell: bad.add("(j) Lemma 25")
            if la(lC + log(xp), log(log(2))) > Rbp - log(300): bad.add("(k) P_{m+1}")
            if la(lC + lx, log(log(1000))) > b * xm - log(1200): bad.add("(l) rho_{q-1}^{1/4} against R_q^{-C}")
            if la(lC + lx, log(m) + log(2)) > Rb - log(150): bad.add("(m) R_m^C rho_m^2 summable")
        v = vn
    return bad
MSET = set(MGRID)

if __name__ == "__main__":
    print("exponents: 0.8J-600v_* >= 301 + 1 with loss 0.01J for R^{CJ};  r^2 <= e^{3.4} < e^{1+1/300};  q^2/rho = rho^{-1/5} <= r^{-2};  gam = e^{1/100} = rho^3;  twist rho: gam/rho = rho^2")
    print("strip loss 3N/100 pi^2/6 for N = 7: %.3f < 1/2" % (.21 * math.pi**2 / 6))
    for d in (1, 2, 3):
        for b in (.05, .1, .25, .5, .75, .9, .95):
            x = 5.; last = None
            while True:
                bd = checks(x, b, d)
                if not bd: break
                last = bd; x *= 1.05
                if x > 1e7: break
            ok = all(not checks(x * f, b, d) for f in (1.1, 2., 4.)); J = Jval(b)
            print("d=%d beta=%.2f: N=%d v_*=%.1f J=%d kap_2=%.1e C=%.1e: log L_0 = %.3g; last violated %s; also for larger L: %s" % (d, b, Nval(b), vstar(b), J, kap2(b, d), max(1e8, 1e3 * (d + 1) * J**4), x, sorted(s[:4] for s in last), ok), flush=True)
