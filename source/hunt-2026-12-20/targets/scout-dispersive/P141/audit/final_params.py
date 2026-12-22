# Conditions (P1)-(P3) of the FINAL P141 paper (Table 1 and Lemma "param"), written by the auditor from the text of the paper.
# The paper reports such a test, but the repository contains no script for its parameters; code/params_final.py uses the older ones.
# Uses only my own class Eq of indep_params.py (tables of log log Theta).  All numbers are absolute logarithms (mpmath), L_nu is an mpf.
#   L_nu = (6/5)^nu L_0,  log(2+R_nu) = (6 L_nu/c_V)^(1/gamma),  sigma_nu = sigma_* (nu+1)^(-gamma/2),  K_nu = 2 L_nu/sigma_nu,
#   alpha_nu = eta 16^(-nu-1) w/(1+#K_nu),  rho_nu = alpha_nu/(4 K_nu),
#   Gamma_nu = 32 N Lambda Theta(sigma_nu/2)^2/(alpha rho^2 sigma_{nu+1}^2 c),  kappa_nu = eps_nu Gamma_nu,  delta = exp(-3 L_0/4).
# nu = 0..1500 is dense; then 1500 values up to 40 log L_0/log(6/5).  The worst nu for log #K_nu/L_nu is about gamma/(gamma-2) * log L_0/log(6/5).
import math, sys
import numpy as np
from mpmath import mp, mpf, exp as mexp, log as mlog
from indep_params import Eq

mp.dps = 25
LQ = math.log(1.2)
NU_DENSE = 1500


class Eq2(Eq):
    """the same tables on a longer grid of log(theta), down to e^-140"""
    def __init__(self, *a):
        super().__init__(*a)
        self.lgrid = np.linspace(-140, 0, 7001)
        with np.errstate(over='ignore'):
            self.tab = np.array([self._loglogS(math.exp(x)) for x in self.lgrid])


def terms(E, ell0, nu):
    """exponents log(term)/L_nu for the two cases (they differ only in log(1/c))"""
    d, g, cV, eta = E.d, E.g, E.cV, E.eta
    L, L0 = mexp(mpf(ell0) + mpf(nu) * mlog(mpf(6) / 5)), mexp(mpf(ell0))
    tR = (6 * L / cV) ** (mpf(1) / g)
    lN = d * (tR + math.log(2))
    lLam = 2 * tR + math.log(E.Ca + 2)
    lwinv = E.m * tR
    lc2 = math.log(E.Sd / eta) + (d + 1) * tR
    lc1 = max(mpf(3) / 4 * L0, lc2)
    ls = math.log(E.sstar) - g / 2 * math.log(nu + 1)
    ls1 = math.log(E.sstar) - g / 2 * math.log(nu + 2)
    lK = math.log(2) + float(mlog(L)) - ls
    lTh = mexp(mpf(E.loglogS(ls - math.log(2))))                          # log Theta(sigma_nu/2)
    cnt = mexp(mpf(float(np.logaddexp(E.lgrid + lK, E.tab).min())))       # log #K_nu <= min(theta K + log Theta(theta))
    lainv = -math.log(eta) + (nu + 1) * math.log(16) + lwinv + cnt + math.log(2)
    lrinv = lainv + math.log(4) + lK
    lG = math.log(32) + lN + lLam + 2 * lTh + lainv + 2 * lrinv - 2 * ls1
    P1b = float((math.log(2 * E.CF * E.C6) - mpf(3) / 2 * L + mpf(6) / 5 * L) / L)
    out = {}
    for case, lc in (('I', lc1), ('II', lc2)):
        lGam = lG + lc
        out[case] = dict(P1=float((-2 * L + lGam + math.log(2) + mpf(6) / 5 * L) / L), P1b=P1b,
                         kap=float((-L + lGam) / L), al=float(lainv / L), cnt=float(cnt / L), Th=float(2 * lTh / L),
                         modes=float((lN + lLam + 3 * lwinv) / L))
    return out


def scan(E, ell0):
    nus = list(range(NU_DENSE + 1))
    top = 40 * ell0 / LQ
    if top > NU_DENSE + 2:
        nus += sorted(set(int(x) for x in np.geomspace(NU_DENSE + 1, top, 1500)))
    worst, where = {'I': {}, 'II': {}}, {'I': {}, 'II': {}}
    for nu in nus:
        o = terms(E, ell0, nu)
        for case in o:
            for k, v in o[case].items():
                if k not in worst[case] or v > worst[case][k]:
                    worst[case][k], where[case][k] = v, nu
    res = {}
    for case in worst:
        w = worst[case]
        kc = -w['kap']                                   # kappa_nu <= exp(-kc L_nu) for all nu of the scan
        # (P2): (6/5)^nu >= 1+nu/5, so sum kappa_nu <= e^(-kc L_0)/(1-e^(-kc L_0/5)) <= 2 e^(-kc L_0) if kc L_0 >= 5 log 2
        P2 = kc > 0 and math.log(kc) + ell0 >= math.log(max(5 * math.log(2), math.log(16 / E.eta)))
        # (P3): (1/alpha_nu) sum_{j>=nu} kappa_j <= 2 exp((al-kc) L_nu) -> 0
        P3 = w['al'] < kc
        # case I: |F_0| <= C delta^(3/2) <= eps_0, for a cubic term with coefficient 1: (2 sqrt2 Ev)^3 e^(-9L_0/8) <= e^(-L_0)
        Ev = (E.C7 - 1) / 3
        F0 = 3 * math.log(2 * math.sqrt(2) * Ev) <= mexp(mpf(ell0)) / 8
        res[case] = (w['P1'] < 0 and w['P1b'] < 0 and P2 and P3 and F0, w, where[case])
    return res


def show(v):
    return f"{v:+.4f}" if abs(v) < 1e4 else f"{v:+.0e}"


if __name__ == '__main__':
    sets = [(1, 3.0, 1.0, 0.1, 0.0), (1, 4.0, 1.0, 0.1, 100.0), (2, 4.0, 1.0, 0.01, 2.0), (3, 6.0, 0.5, 0.1, 0.0), (1, 2.5, 1.0, 0.1, 1.0)]
    grid = [10, 30, 100, 300, 1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6, 1e7, 1e8, 1e9, 1e10, 1e11, 1e12]
    for (d, g, cV, eta, m) in sets:
        E = Eq2(d, g, cV, eta, m)
        print(f"== d={d} gamma={g} c_V={cV} eta={eta} m={m}  (largest exponents log(term)/L_nu over nu; negative = satisfied)")
        for ell0 in grid:
            r = scan(E, ell0)
            for case in ('I', 'II'):
                ok, w, wh = r[case]
                print(f"  log L_0={ell0:.0e} case {case:2s} hold={str(ok):5s}  P1 {show(w['P1'])} (nu={wh['P1']})  kappa {show(w['kap'])} (nu={wh['kap']})  "
                      f"1/alpha {show(w['al'])} (nu={wh['al']})  log#K/L {show(w['cnt'])} (nu={wh['cnt']})  2logTheta/L {w['Th']:.0e}  modes/L {w['modes']:.0e}")
            sys.stdout.flush()
