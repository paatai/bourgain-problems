# Audit of Section 10: all inequalities "for L >= L_0", in logarithms, for all m = 1..MM, all generic constants C = 1e8 (exponents and factors),
# kap_0 = 1e6, kap_1 = 100, kap_2 = 100. Part 1: exact evaluation of the bound for log L_m in (10.5). Part 2: all other inequalities. Part 3: exponents of Lemma 16.
import math
from fractions import Fraction as Fr
C = 1e8; k0, k1, k2 = 1e6, 100.0, 100.0
log = math.log

MGRID = sorted(set(range(1, 21)) | {int(20 * 1.15**i) for i in range(48)})   # m = 1..20 and then a geometric grid up to 14000

def nval(beta):
    n = 0
    while 1.25**n < 2**(1 + beta): n += 1
    return n

def fmax(sig, lj, d):
    """max over integers a >= 1 of 2 log(1+a)+6 log(1+a^2 <j>^{d+1}) - sig a, lj = log<j>"""
    def f(a): return 2 * log(1 + a) + 6 * (2 * log(a) + (d + 1) * lj + math.log1p(math.exp(-min(700, 2 * log(a) + (d + 1) * lj)))) - sig * a
    a0 = max(1, int(14 / sig)) if sig < 14 else 1
    return max(f(a) for a in {1, 2, 3, max(1, a0 - 1), a0, a0 + 1, 2 * a0, max(1, a0 // 2)})

def logLm(m, x1, beta, d):
    """upper bound of log L_m: all sites of all rings are in S; x1 = log L; returns log of the sum (or -inf)"""
    terms = []
    for q in range(1, m + 1):
        x = x1 + q * log(2)
        sig = 0.018 * math.exp(min(700, beta * x)) / (100 * (m - q + 1)**2)
        g = fmax(sig, log(2 + math.exp(min(x, 700))) if x < 700 else x, d)
        if g <= 0: break                                      # sigma/log<j> increases with q, so all later rings contribute 0
        terms.append(d * (x + log(3)) + log(g))               # |B(0,R)| <= (3R)^d (number of points of the l^1-ball <= (2R+1)^d)
    if not terms: return -math.inf
    t = max(terms); return t + log(sum(math.exp(u - t) for u in terms))

def la(*t):
    """log of the sum of exp(t_i)"""
    M = max(t); return M + log(sum(math.exp(u - M) for u in t))

def checks(x1, beta, d, MM):
    """returns the list of violated inequalities; every quantity is represented by its logarithm (so R_m^beta is beta*x); 'a <= b' for positive a, b"""
    bad = set(); n = nval(beta); v = 2.0; lC = log(C)
    grid = set(MGRID)
    for m in range(1, MM + 1):
        x = x1 + m * log(2)                              # log R_m
        vnext = 2**(-beta) * (v + 1.2 * (1.25**n - 1))
        if m not in grid: v = vnext; continue
        Rb = beta * x; ell = (1 + beta) / 2 * x; Rb1 = beta * (x + log(2)); lx = log(x)
        ellm1 = (1 + beta) / 2 * (x - log(2)) if m > 1 else ell
        r = log(v) + Rb; r1 = log(vnext) + Rb1           # log log(1/r_m), log log(1/r_{m+1})
        if not (1.8 <= v <= 3 / (1 - 2**(-beta)) + 2): bad.add("(10.1)")
        for name, val in (("R^C", lC + lx), ("r_m^-C", lC + r), ("r_{m+1}^-C", lC + r1), ("e_{m+1}^-C", lC + Rb1)):
            if val > ellm1 - log(10): bad.add(name + " <= exp(ell_{m-1}/10)")
        if lC + lx > Rb - log(1000): bad.add("R_m^C <= e_m^{-1/1000}")
        if Rb < log(k0) + la(log(log(100 * m * m)), log(k1) + lx, beta / 2 * x): bad.add("e_m <= (sig/(Q L))^kap_0")
        if logLm(m, x1, beta, d) > beta / 2 * x: bad.add("(10.5)")
        if log(0.018) + Rb < log(4): bad.add("strips >= 2")
        # T_m: R^C r^{-2} e^{-(ell'-2)} <= e_m/8
        if la(lC + lx, log(2) + r, Rb, log(2 + log(8))) > ellm1: bad.add("T_m")
        if log(log(8 * C)) > log(0.08) + Rb: bad.add("Y_m, last sum")
        # Lemma 17: 7*4^7 (r_m/r_{m+1})^2 e^{-ell_m} <= e_{m+1}^2
        if la(log(log(7 * 4**7)), log(2) + r1, log(2) + Rb1) > ell: bad.add("Lemma 17, last line")
        if la(log(C + log(100 * m * m)), lC + lx) > log(0.9) + Rb: bad.add("Lemma 17, C/sig |Lam|^2 p <= 1")
        if la(log(log(7000) + m * log(2)), log(2 * k1) + lx) > Rb: bad.add("sum 7 Q^2 e_q")
        if la(log(C), log(2 * d + k2 + 3) + lx) > Rb - log(100): bad.add("Prop. 18")
        if la(log(k2) + lx, lC + lx) > log(4) + x / 4: bad.add("Lemma 19: e^{-4l} l^C <= h_m")
        if math.exp(-(1 - beta) / 2 * (x + log(2))) > 0.5 - 2 * math.exp(-min(x, 690)): bad.add("Lam_m^+ in core_{m+1}")
        if m > 1 and math.exp(-(1 - beta) / 2 * (x - log(2))) + 2 * math.exp(-(1 - beta) / 2 * x) > 0.9: bad.add("B_m^in not empty")
        if la(log(C + log(1000) + m * log(2)), log(d) + lx) > log(0.9) + Rb: bad.add("sum |S_m| dd_m")
        v = vnext
    return bad

if __name__ == "__main__":
    print("smallest log L (step 2%) such that all inequalities hold for all m of the grid up to 14000, and which one is the last to be satisfied", flush=True)
    for d in (1, 2, 3):
        for beta in (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.95):
            x = 5.0; last = None
            while True:
                b = checks(x, beta, d, 14000)
                if not b: break
                last = b; x *= 1.02
                if x > 1e6: break
            ok_after = all(not checks(x * f, beta, d, 14000) for f in (1.02, 1.1, 1.3, 2.0, 3.0))
            print("d=%d beta=%.2f n=%d: log L_0 = %.3g; last violated: %s; holds also for larger L: %s" % (d, beta, nval(beta), x, sorted(last), ok_after), flush=True)
    print("\n(10.5) alone: smallest log L such that log L_m <= R_m^{beta/2} for all m of the grid")
    for d in (1, 2, 3):
        for beta in (0.05, 0.1, 0.25, 0.5, 0.75, 0.95):
            x = 1.0
            while any(logLm(m, x, beta, d) > beta / 2 * (x + m * log(2)) for m in MGRID): x *= 1.02
            print("d=%d beta=%.2f: log L_0 = %.4g" % (d, beta, x), flush=True)
    print("\nLemma 16, exponents of r_m (q = r^{2/3-1/100}, e^{Z_m} = r^{-1/100}):")
    q = Fr(2, 3) - Fr(1, 100)
    for p in (1, 2, 3):
        ex = dict(dy=(2 * p + 1) * q - Fr(2, 3) - Fr(1, 100), dtheta=(2 * p + 2) * q - 2, dz=(2 * p + 1) * q - 1, dzdz=2 * p * q)
        print("  p=%d: " % p + ", ".join("%s: %.4f" % (a, float(b)) for a, b in ex.items()), "-> times 1.8 = exponent of e_m:", "%.4f" % (1.8 * float(min(ex.values()))))
    print("strip loss: 3n/100*pi^2/6 for n = 7: %.4f < 1/2;  exponent of <j> for a >= 1: 8+14a+6d+6-(6d+28)a = (14+6d)(1-a)" % (21 / 100 * math.pi**2 / 6))
    print("v_m after many stages: " + ", ".join("beta=%.2f: %.2f..%.2f" % ((lambda b: (b,) + (lambda L: (min(L), max(L)))((lambda n: [v for v in __import__('itertools').accumulate(range(400), lambda v, _: 2**(-b) * (v + 1.2 * (1.25**n - 1)), initial=2.0)])(nval(b))))(b)) for b in (0.05, 0.25, 0.5, 0.75, 0.95)))
