#!/usr/bin/env python3
"""Own check of (F0), (P1), (P2), (P3) for the parameters of Table 1 of the P141 paper (Case I, the harder one).

Written from the table; no number is taken from another program. Everything is a rigorous upper bound up to
rounding, except that nu runs over a finite grid (all nu <= 2000, then a logarithmic grid up to 1e4 log L_0).

Closed form for Theta, own derivation: log Theta(th) <= (4/th) sum_n exp(-th s_n) for 0 < th <= 1, and
exp(-th s_n) <= exp(M(th)) (2+|n|)^(-d-e),  e = 0.01,  M(th) = max_t [(d+e) t - th c_V t^gamma / 2]
           = (d+e)(1-1/gamma) t_*,  t_* = (2(d+e)/(th c_V gamma))^(1/(gamma-1)).
So log log Theta(th) <= log(4 S_d/th) + M(th), S_d = sum_n (2+|n|)^(-d-e).
Counting: log(1+#K_nu) <= log 2 + min_th [ th K_nu + log Theta(th) ].
All numbers are divided by L_nu; l = log L_nu is the variable.
"""
import numpy as np
from scipy.special import zeta


E = 0.01


def Sd(d):
    j = np.arange(1, 200001, dtype=float)
    a = ((2 * j + 1) ** d - (2 * j - 1) ** d) / (2 + j) ** (d + E)
    # tail: number of n with |n| = j is <= 2d (2j+1)^(d-1) <= d 2^d (j+2)^(d-1), so the tail is <= d 2^d sum (j+2)^(-1-E)
    return 2.0 ** (-d - E) + a.sum() + d * 2.0 ** d * 200000.0 ** (-E) / E


def loglogTheta(th, d, cV, g, S):
    t = (2 * (d + E) / (th * cV * g)) ** (1 / (g - 1))
    return np.log(4 * S / th) + (d + E) * (1 - 1 / g) * t


def sigma_star(g):
    return 1 / (6 * zeta(g / 2))


def run(d, g, cV, eta, m, Ca, l0):
    S = Sd(d)
    ss = sigma_star(g)
    nu = np.unique(np.concatenate([np.arange(0, 2001), np.round(np.logspace(3.3, max(5, 4 + np.log10(l0)), 6000))])).astype(float)
    l = l0 + nu * np.log(6 / 5)                       # log L_nu
    sg, sg1 = ss * (nu + 1) ** (-g / 2), ss * (nu + 2) ** (-g / 2)

    def over(logq):                                   # exp(logq)/L_nu
        return np.exp(np.minimum(logq - l, 700))
    # log(2+R_nu) = (6 L_nu/c_V)^(1/gamma)
    lr = (np.log(6 / cV) + l) / g
    tR = over(lr)
    e = np.exp(-np.minimum(l, 700))
    # sum_m <m>^(-d-1) for eta_n
    S1 = 1 + sum(((2 * j + 1) ** d - (2 * j - 1) ** d) * (1.0 + j) ** (-d - 1) for j in range(1, 100000)) + d * 2.0 ** d * 1e-5
    logN = d * np.log(2) * e + d * tR
    logLam = np.log(Ca + 2) * e + 2 * tR
    logw = np.log(Ca) * e + m * tR
    logcn = np.log(4 * S1 / eta) * e + (d + 1) * tR
    logK = np.log(2) + l - np.log(sg)                 # log K_nu
    cnt = np.full_like(l, np.inf)
    for f in np.concatenate([np.linspace(0.02, 0.9, 89), 1 - np.logspace(-1, -9, 60)]):
        # th from (d+E)(1-1/g) t_* = f l
        t = f * l / ((d + E) * (1 - 1 / g))
        th = 2 * (d + E) / (cV * g) * t ** (1 - g)
        th = np.minimum(th, 1.0)
        cnt = np.minimum(cnt, 2 * th / sg + over(loglogTheta(th, d, cV, g, S)))
    cnt = cnt + np.log(2) * e
    la = (np.log(1 / eta) + (nu + 1) * np.log(16)) * e + logw + cnt       # log(1/alpha)/L
    lrho = la + (np.log(4) + logK) * e                                    # log(1/rho)/L
    lth = over(loglogTheta(sg / 2, d, cV, g, S))
    c1 = np.maximum(0.75 * np.exp(l0 - l), logcn)
    G = np.log(32) * e + logN + logLam + 2 * lth + la + 2 * lrho + 2 * np.log(1 / sg1) * e + c1
    p1 = np.log(2) * e - 2 + G + 1.2                                       # P1, first part: <= 0
    kap = -1 + G                                                           # log(kappa_nu)/L_nu
    # P2, P3: it is enough that kap <= -1/5 and la <= 1/10 for all nu (then sum kappa <= sum exp(-L_nu/5))
    i = int(np.argmax(p1))
    return p1.max(), nu[i], cnt.max(), nu[int(np.argmax(cnt))], kap.max(), la.max(), lth.max()


if __name__ == "__main__":
    cases = [(1, 3.0, 1.0, 0.25, 0.0, 2.0), (1, 3.0, 1.0, 0.25, 100.0, 2.0), (3, 3.0, 1.0, 0.01, 4.0, 5.0),
             (1, 4.0, 1.0, 0.25, 2.0, 2.0), (2, 2.5, 1.0, 0.25, 2.0, 2.0), (1, 2.2, 1.0, 0.25, 2.0, 2.0)]
    print("max over nu of: P1 margin (<=0 wanted), log#K/L, log(kappa)/L (<=-1/5 wanted), log(1/alpha)/L, log Theta/L")
    for c in cases:
        for l0 in [30, 300, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6, 1e8, 1e10, 3e10, 1e11, 1e12, 1e15, 1e20, 1e26, 1e30]:
            a = run(*c, l0)
            ok = a[0] <= 0 and a[4] <= -0.2
            print("d=%d gamma=%.1f eta=%.2f m=%3g log L0=%.0e: P1 %+.3g at nu=%.1e, log#K/L %.3g at nu=%.1e, log kappa/L %+.3g, log(1/alpha)/L %.3g, logTheta/L %.1e %s"
                  % (c[0], c[1], c[3], c[4], l0, a[0], a[1], a[2], a[3], a[4], a[5], a[6], "OK" if ok else "fails"))
