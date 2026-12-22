# Second part of the independent parameter check: L_0 beyond the double range (L_nu is an mpf, all logarithms are absolute).
# Uses the class Eq of indep_params.py (own tables of log log S), not code/params*.py.
# nu runs through 0..NU_DENSE with the exact recursion of r_nu, rho_nu, then through a sparse set up to 40*log L_0/log q with
# rho_nu >= 16^{-nu} alpha_nu/(4K_nu) (this lower bound is the one of Lemma 3; it is asserted on the dense part).
import math, sys
import numpy as np
from mpmath import mp, mpf, exp as mexp, log as mlog
from indep_params import Eq, LQ, q

mp.dps = 25
NU_DENSE = 1500


def logcount_log(E, lK):
    """log of min_theta [theta K + log S(theta)] from log K (a double)."""
    return float(np.logaddexp(E.lgrid + lK, E.tab).min())


def terms(E, ell0, nu, case, lr):
    d, g, cV, eta = E.d, E.g, E.cV, E.eta
    lL = ell0 + nu * LQ
    L, L0 = mexp(mpf(lL)), mexp(mpf(ell0))
    tR = (10 * L / cV) ** (mpf(1) / g)
    lN = d * (tR + math.log(2))
    lLam = 2 * tR + math.log(E.Ca + 2)
    lcinv = math.log(E.Sd / eta) + (d + 1) * tR
    if case == 'a':
        lcinv = max(mpf(2) / 3 * (L0 + math.log(E.CF * E.C7 ** 3)), lcinv)
    ls = math.log(E.sstar) - E.a * math.log(nu + 1)
    ls1 = math.log(E.sstar) - E.a * math.log(nu + 2)
    lK = math.log(2) + lL - ls
    lS = mexp(mpf(E.loglogS(ls)))
    lS2 = mexp(mpf(E.loglogS(ls - math.log(2))))
    cnt = mexp(mpf(logcount_log(E, lK)))
    lainv = -math.log(eta) + (nu + 4) * math.log(2) + E.m * tR + cnt
    direct = -lainv - math.log(4) - lK
    low = -nu * math.log(16) + direct
    if lr is None:
        lrho = low
        lr = lrho + math.log(4)          # r_nu >= 4 rho_nu, used only as a lower bound for r_nu
    else:
        lrho = min(lr - math.log(4), direct)
        assert lrho >= low - mpf(10) ** -15 * abs(low)
    eps = -L
    lM = math.log(2) + eps + lS + lainv
    lkap = math.log(2) + lLam + lM - lrho - ls + lcinv
    lell = math.log(16) + lLam + eps - 2 * lr + lcinv
    ltau = math.log(8) + lkap - lrho - ls1
    lQ = math.log(17) + lN + lLam + 2 * lS2 + lainv - lrho - ls + lcinv
    out = dict(P1=float((2 * eps + lQ + math.log(2) + q * L) / L),
               P1b=float((math.log(2 * E.CF * E.C6) - 2.5 * L + q * L) / L),
               Nell=float((lN + lell) / L), tau=float(ltau / L), Nkap=float((lN + lkap - math.log(eta / 8)) / L),
               P4=float((lainv + lell) / L), cnt=float(cnt / L), modes=float((3 * tR) / L), ainv=float(lainv / L))
    return out, lrho - math.log(4)


def scan(E, ell0, case):
    lr = mpf(math.log(0.5))
    worst = {}
    where = {}
    for nu in range(NU_DENSE + 1):
        o, lr = terms(E, ell0, nu, case, lr)
        for k, v in o.items():
            if k not in worst or v > worst[k]:
                worst[k], where[k] = v, nu
    numax = 40 * ell0 / LQ
    for nu in np.unique(np.geomspace(NU_DENSE + 1, max(numax, NU_DENSE + 2), 1500).astype(int)):
        o, _ = terms(E, ell0, int(nu), case, None)
        for k, v in o.items():
            if v > worst[k]:
                worst[k], where[k] = v, int(nu)
    ok = all(worst[k] < 0 for k in ('P1', 'P1b', 'Nell', 'tau', 'Nkap', 'P4'))
    return ok, worst, where


if __name__ == '__main__':
    sets = [(1, 3.0, 1.0, 0.1, 0.0, [1e3, 3e3, 1e4, 3e4, 1e5, 1e6]),
            (1, 4.0, 1.0, 0.1, 100.0, [56, 100, 1e3, 1e4]),
            (2, 4.0, 1.0, 0.01, 2.0, [450, 1e3, 1e4]),
            (3, 6.0, 0.5, 0.1, 0.0, [300, 600, 1e3, 1e4]),
            (1, 6.0, 0.05, 0.1, 3.0, [300, 600, 1e3, 1e4]),
            (1, 2.5, 1.0, 0.1, 1.0, [1e5, 1e7, 1e9, 1e11])]
    for (d, g, cV, eta, m, ells) in sets:
        E = Eq(d, g, cV, eta, m)
        print(f"== d={d} gamma={g} c_V={cV} eta={eta} m={m}  (exponents: log(term)/L_nu, largest over nu; negative = small)")
        for ell0 in ells:
            for case in 'ab':
                ok, w, wh = scan(E, ell0, case)
                print(f"  log L_0={ell0:.0f} ({case}) ok={ok}: P1 {w['P1']:.4f}@{wh['P1']}  P1b {w['P1b']:.3f}  N*ell {w['Nell']:.3f}@{wh['Nell']}  "
                      f"tau {w['tau']:.3f}@{wh['tau']}  N*kappa {w['Nkap']:.3f}@{wh['Nkap']}  P4 {w['P4']:.3f}@{wh['P4']}  "
                      f"count/L {w['cnt']:.4f}@{wh['cnt']}  modes/L {w['modes']:.1e}")
            sys.stdout.flush()
