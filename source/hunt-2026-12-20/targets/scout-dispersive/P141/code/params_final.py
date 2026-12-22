# Sanity check for Lemma 3 of P141/CONSTRUCTOR.md (not used in the proof).
# For L_0 = exp(ell0) it evaluates upper bounds for the quantities called "negligible", divided by L_nu,
# takes the maximum over nu, and tests the inequalities that are derived from them.
# Everything is done with ell = log L_nu, so that huge L_0 cause no overflow.
import numpy as np, math

q = 1.25; lq = math.log(q)

def zeta(a, N=200000):
    j = np.arange(1, N + 1, dtype=float)
    return float(np.sum(j**-a) + N**(1 - a) / (a - 1))

class Model:
    def __init__(self, d, gam, cV, eta, m):
        self.d, self.gam, self.cV, self.eta, self.m = d, gam, cV, eta, m
        self.a = gam / 2
        self.sstar = 1 / (6 * zeta(self.a))

    def loglogS(self, lsig):
        """log of the bound (4/sigma) sum_n exp(-sigma s_n) for log S(sigma), sigma = exp(lsig) <= 1."""
        sig = math.exp(lsig); b = sig * self.cV / 2; d, g = self.d, self.gam
        tstar = (d / (b * g))**(1 / (g - 1))
        t = np.linspace(math.log(2), 4 * tstar + 5, 20001)
        # number of n with log(2+|n|) in dt: at most d 2^d e^{dt} dt (n = 0 is counted separately)
        ex = math.log(d * 2**d) + d * t - b * t**g
        M = ex.max(); integ = M + math.log(np.sum(np.exp(ex - M)) * (t[1] - t[0]) + math.exp(-M))
        return math.log(4) - lsig + integ - sig

    def ratios(self, ell0, nu):
        d, g, cV = self.d, self.gam, self.cV
        ell = ell0 + nu * lq                      # log L_nu
        lsig = math.log(self.sstar) - self.a * math.log(nu + 1)
        lsig1 = math.log(self.sstar) - self.a * math.log(nu + 2)
        def over(x):                              # x / L_nu
            return 0.0 if x <= 0 else math.exp(math.log(x) - ell)
        rad = math.exp(math.log(10 / cV) / g + ell / g - ell)   # (10 L/c_V)^{1/gamma} / L
        N = d * rad + over(d * math.log(2))
        Lam = 2 * rad + over(math.log(d + 3))
        w = self.m * rad
        sg = over(-lsig1)
        S = math.exp(min(690.0, self.loglogS(lsig - math.log(2)) - ell))   # capped, only relevant for small L_0
        lK = math.log(2) + ell - lsig
        # Rankin: log #{|k|_s <= K} <= min over theta of theta K + log S(theta)
        best = float('inf')
        for lth in np.linspace(-0.0, -self.a * 0 - max(1.0, (g - 1) * math.log(max(ell, 3)) + 6), 160):
            v = math.exp(lth + lK - ell) + math.exp(min(700, self.loglogS(lth) - ell))
            best = min(best, v)
        cnt = best + over(math.log(2))
        al = over(-math.log(self.eta) + (nu + 3) * math.log(2)) + w + cnt
        rho = over(nu * math.log(16) + math.log(4) + lK) + al
        c = (d + 1) * rad + over(-math.log(self.eta) + 10)      # part of log(1/c^(nu)) without (2/3)L_0
        return dict(N=N, Lam=Lam, S=S, sigma=sg, count=cnt, alpha=al, rho=rho, c=c)

    def test(self, ell0):
        nus = sorted(set([0, 1, 2, 3, 5, 8, 13, 20, 30, 50] + [int(x) for x in np.logspace(1, math.log10(400 * ell0 + 1000), 40)]))
        mx = {}; worstQ = worstl = -9
        for nu in nus:
            r = self.ratios(ell0, nu)
            for k, v in r.items(): mx[k] = max(mx.get(k, 0), v)
            # exponents divided by L_nu, case (a), with (2/3)L_0 <= (2/3) q^{-nu} L_nu
            twothird = (2 / 3) * math.exp(-nu * lq)
            Q = r['N'] + r['Lam'] + 2 * r['S'] + r['alpha'] + r['rho'] + r['sigma'] + r['c'] + twothird
            worstQ = max(worstQ, -2 + Q + q)                    # (P1): must be < 0
            tau = -1 + r['Lam'] + r['S'] + r['alpha'] + 2 * r['rho'] + 2 * r['sigma'] + r['c'] + twothird
            Nl = -1 + r['N'] + r['Lam'] + 2 * r['rho'] + r['c'] + twothird
            Nk = -1 + r['N'] + r['Lam'] + r['S'] + r['alpha'] + r['rho'] + r['sigma'] + r['c'] + twothird
            worstl = max(worstl, tau, Nl, Nk)                   # (P2),(P3): must be <= -1/4
        return mx, worstQ, worstl

for (d, gam, cV, eta, m) in [(1, 3.0, 1.0, 0.1, 0.0), (1, 4.0, 1.0, 0.1, 100.0), (2, 4.0, 1.0, 0.01, 2.0), (3, 6.0, 0.5, 0.1, 0.0)]:
    M = Model(d, gam, cV, eta, m)
    print(f"d={d} gamma={gam} c_V={cV} eta={eta} m={m}")
    for ell0 in [1e2, 1e3, 1e4, 1e5, 1e6, 1e8, 1e10, 1e12]:
        mx, wQ, wl = M.test(ell0)
        print("  log L_0 = %.0e: max over nu of X_nu/L_nu: " % ell0 + ", ".join("%s %.1e" % kv for kv in mx.items())
              + "; (P1) exponent %.4f (<0: %s); (P2),(P3) exponent %.4f (<=-1/4: %s)" % (wQ, wQ < 0, wl, wl <= -0.25))
