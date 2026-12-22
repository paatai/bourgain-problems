"""Audit 5B, test 4: is ONE choice of L enough for all stages m?

All inequalities of Section 4 that are justified by "L >= L_0" are written with logarithms and explicit (generous)
constants; every inequality is tested for m = 1..M, for Theorem A (b_m = m) and Theorem B (b_m = min(m,b)).
ell = log L, log R_m = 2^m ell.  The smallest ell (on a grid) such that everything holds for ALL m is printed,
together with the inequality that decides.  Then the ratio (left/right) is shown to improve with m.
"""
import mpmath as mp

mp.mp.dps = 40
M = 40


def checks(ell, d, kap0, kap1, kap, C, lam, p, eps, D0=1.0, I=4.0, bmax=None):
    b = lambda m: m if bmax is None else min(m, bmax)
    lR = lambda m: mp.mpf(2) ** m * ell
    R = lambda m: mp.e ** lR(m)
    le = lambda m: -kap * b(m) * lR(m)                    # log e_m
    lsig = lambda m: -(m + 6) * mp.log(2)
    lQ = lambda m: kap1 * lR(m)
    n = {}
    bad = []

    def need(name, m, lhs, rhs):
        if not lhs <= rhs:
            bad.append((name, m, mp.nstr(lhs / rhs if rhs else lhs, 5)))

    lr = 2 * le(1)
    for m in range(1, M + 1):
        # number of KAM steps, radii, (4.1)
        nu = 0
        while mp.mpf(5) / 4 ** 1 and (mp.mpf(5) / 4) ** nu * le(m) > 2 * le(m + 1):
            nu += 1
        n[m] = nu
        need("n_m<=10", m, nu, 10)
        need("n_m>=1", m, 1, nu)
        need("(4.1) upper", m, lr, mp.mpf("1.8") * le(m))
        need("(4.1) lower", m, 6 * le(m), lr)
        lefin = (mp.mpf(5) / 4) ** nu * le(m)
        need("e_{m,n}>e_{m+1}^2.5", m, mp.mpf("2.5") * le(m + 1), lefin)
        lK = -lsig(m) + mp.log(-(mp.mpf(5) / 4) ** (nu - 1) * le(m))      # log K, last step
        lLam = d * (lR(m) + mp.log(3))                                    # log |Lam_m^+|, crude
        # choice of Q_m, smallness for Proposition 6
        need("Q_m large", m, mp.log(1 + b(m) + 2 * mp.e ** lLam + (1 + D0 * I) * mp.e ** (2.5 * lLam) * R(m) ** 2 + I), lQ(m))
        need("e_m<=(sig/Q)^kap0", m, le(m), kap0 * (lsig(m) - lQ(m)))
        need("s: n sig<=s_{m-1}-s_m", m, nu, 16)
        # (N1),(N2): the m-th term of the sum is at most 2^{-m}/1000
        need("sum 10 Q e", m, mp.log(10) + lQ(m) + le(m), -m * mp.log(2) - mp.log(1000))
        # Lemma 7
        need("T_m", m, C * lR(m) - lr / 3 - 5 * R(m - 1), le(m) - mp.log(8))
        need("Y_m", m, mp.log(C * abs(lam)) + mp.mpf("1.8") * le(m), le(m) - mp.log(8))
        need("outer g", m, mp.log(C * abs(lam)) + 2 * p * lr, le(m) - mp.log(8))
        need("r^2<=rho^{3/2}<=rho/2", m, mp.mpf(2) / 3 * lr + mp.log(2) / 2, -mp.log(2))
        # Lemma 8
        need("vth", m, 1, 2 ** (-mp.mpf(m) - 4) * R(m))
        need("K Lam^2 p", m, mp.log(C) + lK + 2 * lLam, kap0 / mp.mpf(100) * lQ(m))
        need("bd", m, mp.log(10) + 10 * mp.log(4) - 14 * le(m + 1), 2 ** (-mp.mpf(m) - 3) * R(m))
        # Proposition 9
        need("2K+1<=R_m", m, mp.log(2 * mp.e ** lK + 1), lR(m))
        need("measure*sets", m, mp.log(840) + 2 * lLam + b(m) * lR(m) + b(m) * mp.log(2 * D0 * I) + le(m) / 100 + lR(m), -lR(m))
        need("2^{-N_i}", m, -mp.floor(R(m - 1) / 40) * mp.log(2), -ell - m * mp.log(2))
        # Section 5
        need("sum m dd_m", m, mp.log(C * m * 2) + mp.mpf("0.9") * le(m), -mp.log(100) - m * mp.log(2))
        need("sum 10 e_m <= eps/2", m, mp.log(10) + le(m), mp.log(abs(eps) / 2) - m * mp.log(2))
        need("k.omega", m, mp.log(40) + lK + le(m), le(m) / 100)
        lr = lr + mp.mpf("1.2") * (lefin - le(m))
    return bad, n


for d in (1, 2, 3):
    for bmax in (None, 1, 3):
        C = 1000
        kap0 = 1000
        kap1 = mp.mpf(5) * d / 2 + 3
        kap = max(kap0 * (kap1 + 1), 100 * (2 * d + 10))
        found = None
        for ell10 in range(5, 400):
            ell = ell10 / mp.mpf(10) * mp.log(10)
            bad, n = checks(ell, d, kap0, kap1, kap, C, lam=1e3, p=3, eps=1e-9, bmax=bmax)
            if not bad:
                found = ell10
                break
            last = bad
        print(f"d={d} b={'inf' if bmax is None else bmax}: kap={mp.nstr(kap,6)}, all inequalities hold for all m<= {M} from L = 10^{found/10};"
              f" last failure just below: {last[:3]}; n_m = {sorted(set(n.values()))}")
        # monotone: also for larger L
        ok = all(not checks(ell10 / mp.mpf(10) * mp.log(10), d, kap0, kap1, kap, C, 1e3, 3, 1e-9, bmax=bmax)[0] for ell10 in range(found, found + 60, 7))
        print("     holds also for the larger L tested:", ok)
