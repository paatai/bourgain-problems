#!/usr/bin/env python3
"""(S5): log cal L_m / Theta_m for the two families of scales of Section 11 (v03).

The logarithm of the expression in (S5) is a sum over the labels; for a label n of S^{(q)}
the exact maximum over j=|k_n| of  p(p+2) log(1+j^2 R_q^{d+1}) - sigma j  is bounded by the
maximum over real j>=1 with log(1+x)<=log 2+log x.  Number of labels: (3 R_q)^d.
Everything is kept in logarithms (logs of logs in case (i)), so m can be astronomically large.
We also show what happens with the OLD strips b_j ~ j^{-2} in case (i) with 2<kappa'<3.
"""
from mpmath import mp, mpf, log, exp, floor
mp.dps = 420


def consts(p):
    b1 = (p + 1) * (p + 2); b2 = b1 + 4; b3 = 100 * p * p * b1; J = 5 * b3
    return b1, b2, b3, J, 10**4 * p * (2 * J * b2 + 2)


def Nstar(p, A1):
    N = 0
    x = mpf(1)
    while x < 10 * A1:
        x *= mpf(6) / 5
        N += 1
    return N + 2 * consts(p)[3] + 1


def loglogL_i(p, d, k1, a, loglogL, m, eb, bc, Nst):
    """returns (log of upper bound of log cal L_m, or None if no label contributes), log Theta_m"""
    c1 = p * (p + 2)
    best = None
    q = 1
    while q <= m:
        lx = q * log(mpf(a)) + loglogL          # log log R_q
        if lx > 2000:                           # log R_q > e^2000: far beyond the threshold
            break
        x = exp(lx)                              # log R_q
        lsig = log(bc) - log(8 * Nst) - eb * log(mpf(m - q + 1)) + k1 * lx - log(10)
        sig = exp(lsig)
        jj = max(mpf(1), 2 * c1 / sig)
        t = c1 * (log(2) + 2 * log(jj) + (d + 1) * x) - sig * jj
        if t > 0:
            val = d * (x + log(3)) + log(t)
            best = val if best is None else max(best, val) + log(2)
        elif q > 1 and x > 10**6:
            break
        q += 1
    return best, k1 * (m * log(mpf(a)) + loglogL)


def case_i():
    print('case (i): max over m of log(log cal L_m) - log(Theta_m)   (must be -> -infinity)')
    for p, d, kappa in ((1, 1, 2.2), (1, 3, 2.2), (2, 2, 2.6), (1, 1, 3), (1, 1, 5)):
        k1 = (mpf(2) + mpf(str(kappa))) / 2
        A0 = consts(p)[4]
        a = int(floor(mpf(A0) ** (1 / k1))) + 1
        A1 = mpf(a) ** k1
        Nst = Nstar(p, A1)
        delta = min(mpf(1), (k1 - 2) / 2)
        for strips, eb, bc in (('new b_j', 1 + delta, delta), ('old b_j=1/(8N*j^2)', mpf(2), mpf(1))):
            row = []
            for e in (20, 60, 120, 240):
                lll = mpf(e) * log(mpf(10))       # log log L
                worst = None
                for me in range(0, 130):
                    m = floor(mpf(10) ** (mpf(me) * 3)) if me else mpf(1)
                    b, lt = loglogL_i(p, d, k1, a, lll, m, eb, bc, Nst)
                    if b is not None:
                        # compare log log cal L with log Theta
                        w = b / lt
                        worst = w if worst is None else max(worst, w)
                row.append('logL=1e%d: %s' % (e, 'none' if worst is None else mp.nstr(worst, 4)))
            print('p=%d d=%d kappa=%s kappa\'=%s a=%d N*=%d  %-20s ratio loglogcalL/logTheta: %s' % (
                p, d, kappa, mp.nstr(k1, 4), a, Nst, strips, '; '.join(row)))


def case_ii():
    print('case (ii): max over m of log cal L_m / Theta_m')
    for p, d in ((1, 1), (1, 3), (2, 2)):
        A0 = consts(p)[4]
        nu = mpf('0.01'); eta = mpf(1) / 20 / 4**d; c0 = nu * eta / mpf(A0) ** 2
        Nst = Nstar(p, mpf(A0)); c1 = p * (p + 2)
        for L10 in (20, 30, 40, 60):
            L = mpf(10) ** L10
            worst = mpf(0)
            for me in range(0, 60):
                m = int(floor(mpf(10) ** (mpf(me) / 10)))
                Thm_log = log(c0) + m * log(mpf(A0)) + log(L)
                tot = mpf(0)
                for q in range(1, m + 1):
                    lR = q * log(mpf(A0)) + log(L)
                    if lR > 300:
                        break
                    sig = c0 * exp(lR) / (80 * Nst * mpf(m - q + 1) ** 2)
                    jj = max(mpf(1), 2 * c1 / sig)
                    t = c1 * (log(2) + 2 * log(jj) + (d + 1) * lR) - sig * jj
                    if t > 0:
                        tot += exp(d * (lR + log(3))) * t
                if tot > 0:
                    worst = max(worst, exp(log(tot) - Thm_log))
            print('p=%d d=%d L=1e%d  max_m log cal L_m/Theta_m = %s' % (p, d, L10, mp.nstr(worst, 5)))


if __name__ == '__main__':
    case_ii()
    case_i()
