# Independent check of Lemma 2, (4.1)-(4.3) and Lemma 3 ((P1)-(P4)) of P141/CONSTRUCTOR.md.
# Written for the audit without using code/params*.py.  Differences to the constructor's script:
#   * L_nu itself (not log L_nu) is a double; every quantity is the ABSOLUTE logarithm of the number in Section 4;
#   * r_nu, rho_nu are computed by the exact recursion rho = min(r/4, alpha/(4K)), r' = rho/4;
#   * the constants S_d, B_*, C_F, C_6, C_7 are computed for a concrete equation (H = |z|^4/2, v_n = exp(-c_V log^gamma(2+|n|)));
#   * log S(sigma) is an exact partial sum plus an integral bound for the tail (no use of the bound (4/sigma) sum e^{-sigma s}).
# One core, a few minutes at most.
import math, sys
import numpy as np

q = 1.25
LQ = math.log(q)


def zeta(a, n=4000):
    """zeta(a) from below plus Euler-Maclaurin tail; accurate to about 1e-12 for a >= 1.25."""
    s = sum(j ** -a for j in range(1, n))
    return s + n ** (1 - a) / (a - 1) + 0.5 * n ** -a + a * n ** (-a - 1) / 12


def log_logcoth_half(x):
    """log( log coth(x/2) ) for an array x > 0, stable for small and large x."""
    x = np.asarray(x, float)
    out = np.empty_like(x)
    big = x > 30
    out[big] = math.log(2) - x[big]
    y = x[~big]
    out[~big] = np.log(np.log1p(2 / np.expm1(y)))      # coth(x/2) = 1 + 2/(e^x-1)
    return out


class Eq:
    def __init__(self, d, gam, cV, eta, m, J=3000):
        self.d, self.g, self.cV, self.eta, self.m = d, gam, cV, eta, m
        self.a = gam / 2
        self.sstar = 1 / (6 * zeta(self.a))
        assert abs(3 * self.sstar * zeta(self.a) - 0.5) < 1e-9
        # shells |n|_max = j have (2j+1)^d-(2j-1)^d points
        j = np.arange(0, J + 1, dtype=float)
        self.mult = np.where(j == 0, 1.0, (2 * j + 1) ** d - np.abs(2 * j - 1) ** d)
        t = np.log(2 + j)
        self.s = 1 + 0.5 * cV * t ** gam
        self.lJ = math.log(2 + J)
        # constants of Section 4 for H = |z|^4/2 (h_22 = 1/2), v_n = exp(-c_V t^gamma), a_n = 1+n_1^2+..+n_d^2
        self.Sd = 4 * self._sum(lambda jj: (1 + jj) ** (-d - 1.0), tailpow=True)
        eta_n = eta * (1 + j) ** (-d - 1.0) / self.Sd
        Cn = np.log(1 / eta_n)
        ev = np.exp(1 + 0.5 * cV * t ** gam - cV * t ** gam)
        self.B = 1 + 2 * float(np.sum(self.mult * np.sqrt(Cn) * ev))
        self.CF = 1 + 0.5 * 4 * self.B ** 3
        self.C7 = 1 + 3 * float(np.sum(self.mult * ev))
        self.C6 = 2 * math.e * float(np.sum(self.mult * np.sqrt(Cn) * np.exp(-0.25 * cV * t ** gam)))
        self.Ca = 4.0 * d + 2           # <n>^2/Ca <= a_n <= Ca <n>^2 (checked below), w_n = <n>^{-m}
        for jj in range(0, 50):
            lo, hi = 1 + jj ** 2, 1 + d * jj ** 2
            assert (1 + jj) ** 2 / self.Ca <= lo and hi <= self.Ca * (1 + jj) ** 2
        # table of log log S on a grid of log sigma; S decreases in sigma, so rounding sigma DOWN gives an upper bound
        self.lgrid = np.linspace(-60, 0, 6001)
        self.tab = np.array([self._loglogS(math.exp(x)) for x in self.lgrid])

    def _sum(self, f, tailpow=False, J=200000):
        j = np.arange(0, J + 1, dtype=float)
        mult = np.where(j == 0, 1.0, (2 * j + 1) ** self.d - np.abs(2 * j - 1) ** self.d)
        s = float(np.sum(mult * f(j)))
        if tailpow:                     # sum_{j>J} mult_j (1+j)^{-d-1} <= d 2^d / J
            s += self.d * 2 ** self.d / J
        return s

    def _loglogS(self, sig):
        head = log_logcoth_half(sig * self.s) + np.log(self.mult)
        # tail: sum_{j>J} mult_j f(j) <= int_J^infty 2d(2x+3)^{d-1} f(x) dx, x = e^t-2, f decreasing
        d, g = self.d, self.g
        b = 0.5 * self.cV * sig
        tmax = max(2 * self.lJ, 3 * (2 * (d + 1) / b) ** (1 / (g - 1)) + 5)
        t = np.linspace(self.lJ, tmax, 4001)
        ex = math.log(d * 2 ** d) + d * t + log_logcoth_half(sig * (1 + 0.5 * self.cV * t ** g))
        ex_up = np.maximum(ex[:-1], ex[1:]) + 1e-2        # upper Riemann sum with a small safety margin
        parts = np.concatenate([head, ex_up + math.log(t[1] - t[0])])
        M = parts.max()
        return M + math.log(np.sum(np.exp(parts - M)))

    def loglogS(self, lsig):
        i = int(np.searchsorted(self.lgrid, lsig, side='right')) - 1
        assert 0 <= i, "sigma below the table"
        return float(self.tab[min(i, len(self.lgrid) - 1)])

    def logS(self, lsig):
        x = self.loglogS(lsig)
        return math.exp(x) if x < 709 else float('inf')

    def logcount(self, K):
        """min over theta <= 1 of theta K + log S(theta): upper bound for log #{|k|_s <= K}."""
        with np.errstate(over='ignore'):
            v = np.exp(self.lgrid) * K + np.exp(np.minimum(self.tab, 709.0))
        v = np.where(self.tab > 709, np.inf, v)
        return float(v.min())

    def run(self, ell0, numax, case, verbose=False):
        """returns dict with the worst margins; all logs are absolute."""
        d, g, cV, eta = self.d, self.g, self.cV, self.eta
        L0 = math.exp(ell0)
        lr = math.log(0.5)
        rows = []
        for nu in range(numax + 1):
            L = q ** nu * L0
            Lnext = q * L
            tR = (10 * L / cV) ** (1 / g)                # = log(R_nu+2)
            lN = d * (tR + math.log(2))
            lLam = 2 * tR + math.log(self.Ca + 2)
            lwinv = self.m * tR
            lc_b = math.log(self.Sd / eta) + (d + 1) * tR
            if case == 'a':
                lcinv = max(2 / 3 * (L0 + math.log(self.CF * self.C7 ** 3)), lc_b)
            else:
                lcinv = lc_b
            ls = math.log(self.sstar) - self.a * math.log(nu + 1)
            ls1 = math.log(self.sstar) - self.a * math.log(nu + 2)
            K = 2 * L * math.exp(-ls)
            lS, lS2 = self.logS(ls), self.logS(ls - math.log(2))
            cnt = self.logcount(K)
            lainv = -math.log(eta) + (nu + 3) * math.log(2) + lwinv + cnt + math.log(2)     # 1+#K <= 2 exp(cnt)
            lrho = min(lr - math.log(4), -lainv - math.log(4 * K))
            # intermediate claim of Lemma 3: rho_nu >= 16^{-nu} alpha_nu/(4K_nu)
            ok16 = lrho >= -nu * math.log(16) - lainv - math.log(4 * K) - 1e-9 * abs(lrho)
            eps = -L
            lM = math.log(2) + eps + lS + lainv
            lkap = math.log(2) + lLam + lM - lrho - ls + lcinv
            lell = math.log(16) + lLam + eps - 2 * lr + lcinv
            ltau = math.log(8) + lkap - lrho - ls1
            lQ = math.log(17) + lN + lLam + 2 * lS2 + lainv - lrho - ls + lcinv
            rows.append(dict(nu=nu, L=L, P1a=(2 * eps + lQ + math.log(2) + Lnext) / L,
                             P1b=(math.log(self.CF * self.C6 * 2) - 2.5 * L + Lnext) / L,
                             lNl=lN + lell, ltau=ltau, lNk=lN + lkap, lell=lell, lainv=lainv, lkap=lkap,
                             cnt=cnt / L, S=2 * lS2 / L, lrho=lrho, ok16=ok16))
            lr = lrho - math.log(4)
        R = {}
        R['P1a'] = max(r['P1a'] for r in rows)
        R['P1b'] = max(r['P1b'] for r in rows)
        def lsum(key):
            x = np.array([r[key] for r in rows])
            M = x.max()
            return M + math.log(np.sum(np.exp(x - M))) if np.isfinite(M) else M
        R['log sum N ell'] = lsum('lNl')
        R['log sum tau'] = lsum('ltau')
        R['log sum N kappa'] = lsum('lNk')
        tail = -np.inf
        p4 = []
        for r in reversed(rows):
            tail = np.logaddexp(tail, r['lell'])
            p4.append((r['lainv'] + tail) / r['L'])
        R['P4 max exponent'] = max(p4)
        R['max log(1/alpha)/L'] = max(r['lainv'] / r['L'] for r in rows)
        R['16^-nu'] = all(r['ok16'] for r in rows)
        R['last'] = rows[-1]
        R['ok'] = (R['P1a'] <= 0 and R['P1b'] <= 0 and R['log sum N ell'] <= math.log(0.5)
                   and R['log sum tau'] <= math.log(math.log(2)) and R['log sum N kappa'] <= math.log(eta / 8)
                   and R['P4 max exponent'] < 0 and R['16^-nu'])
        R['rows'] = rows
        return R


def exact_count(E, K, h=1e-3):
    """#{k : |k|_s <= K} by dynamic programming; weights rounded down / up to multiples of h: upper / lower count."""
    res = []
    for mode in ('up', 'low'):
        M = int(round(K / h))
        c = np.zeros(M + 1); c[0] = 1
        for j in range(len(E.s)):
            if E.s[j] > K: break
            w = int(math.floor(E.s[j] / h)) if mode == 'up' else int(math.ceil(E.s[j] / h))
            for _ in range(int(E.mult[j])):
                # multiply by (1+x^w)/(1-x^w) = sum_{k in Z} x^{w|k|}: prefix sums along residue classes, then a shift
                full = np.zeros(((M // w) + 1) * w)
                full[:M + 1] = c
                full = full.reshape(-1, w).cumsum(axis=0).reshape(-1)[:M + 1]
                shifted = np.zeros(M + 1); shifted[w:] = full[:M + 1 - w]
                c = full + shifted
        res.append(float(c.sum()))
    return res


if __name__ == '__main__':
    print("== Lemma 2: exact counts against min_theta(theta K + log S(theta)), d=1, gamma=3, c_V=1")
    E = Eq(1, 3.0, 1.0, 0.1, 0.0)
    for K in (3, 6, 10, 15, 20, 30):
        up, low = exact_count(E, K)
        print(f"  K={K}: log count in [{math.log(low):.4f},{math.log(up):.4f}]   Rankin bound {E.logcount(K):.4f}")
        assert math.log(up) <= E.logcount(K) + 1e-9
    print("  Lemma 2 (3.1): loglog S(sigma) * sigma^{1/(gamma-1)} for sigma=1,1e-2,..: ",
          [round(E.loglogS(math.log(10.0) * -p) * 10 ** (-p / 2), 3) for p in (0, 2, 4, 6, 8, 10)])
    sys.stdout.flush()

    sets = [(1, 3.0, 1.0, 0.1, 0.0), (1, 4.0, 1.0, 0.1, 100.0), (2, 4.0, 1.0, 0.01, 2.0), (3, 6.0, 0.5, 0.1, 0.0), (1, 6.0, 0.05, 0.1, 3.0)]
    for (d, g, cV, eta, m) in sets:
        E = Eq(d, g, cV, eta, m)
        print(f"== d={d} gamma={g} c_V={cV} eta={eta} m={m}:  S_d={E.Sd:.3f} B_*={E.B:.3f} C_F={E.CF:.3e} C_6={E.C6:.3e} C_7={E.C7:.3f}")
        for case in 'ab':
            # find the least log L_0 (on a grid) from which on all inequalities hold
            found = None
            for ell0 in [2, 3, 5, 7, 10, 14, 20, 28, 40, 56, 80, 110, 150, 200, 250, 300, 350, 400, 450, 500]:
                numax = int(min(4000, (690 - ell0) / LQ - 2))
                R = E.run(ell0, numax, case)
                if R['ok']:
                    found = ell0
                    break
            if found is None:
                R = E.run(500, int((690 - 500) / LQ - 2), case)
                print(f"  case ({case}): not satisfied for log L_0 <= 500 (double range).  At log L_0=500: P1a {R['P1a']:.4f}, "
                      f"max count/L {max(r['cnt'] for r in R['rows']):.3f}")
                continue
            print(f"  case ({case}): all of (P1)-(P4) hold at log L_0={found}, nu=0..{numax}: (P1) exponents {R['P1a']:.4f}, {R['P1b']:.4f}; "
                  f"log10 of sums: N*ell {R['log sum N ell']/math.log(10):.3e}, tau {R['log sum tau']/math.log(10):.3e}, N*kappa {R['log sum N kappa']/math.log(10):.3e}; "
                  f"(P4) exponent {R['P4 max exponent']:.3f}; max log(1/alpha)/L {R['max log(1/alpha)/L']:.4f}; rho>=16^-nu alpha/(4K): {R['16^-nu']}")
            for e2 in (found * 1.3, found * 2):
                if e2 < 600:
                    R2 = E.run(e2, int(min(4000, (690 - e2) / LQ - 2)), case)
                    print(f"      log L_0={e2:.0f}: ok={R2['ok']}, (P1) exponent {R2['P1a']:.4f}, max log(1/alpha)/L {R2['max log(1/alpha)/L']:.4f}, "
                          f"at the last nu={R2['last']['nu']}: (P1) {R2['last']['P1a']:.4f}")
            sys.stdout.flush()
