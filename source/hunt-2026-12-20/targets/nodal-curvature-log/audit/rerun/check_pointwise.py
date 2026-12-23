"""Numerical test of the pointwise lemma and of the integral bound for the functional Q (sanity check, not part of the proof).

W = sum 1/(z-c_j) + h,   a_j = 1/(z-c_j),   |h|, |h'| <= H,
A1 = sum|a_j| + H,  S0 = sum|a_j|^2,  S = S0 + H,
T  = sum_{j,k} |a_j-a_k||a_j||a_k|,   Q = (T + H S0)/A1 + H,
Phi = |Im(W' conj(W)/W)|,   Y' = -W'/W^2.

Tests:
 (a) sup Phi/Q                                    (proof: Phi <= 4 Q if Q < delta S0, and Phi <= (1/delta+1) Q otherwise)
 (b) if Q < delta S0 (delta = 0.01):  min |W|^2/S >= 3/4,  min Re Y' > 0,  min |W|/A1 >= 1/2
 (c) the integral of Q over |z|<3/2 divided by  H + n log(n+4H)
"""
import numpy as np
rng = np.random.default_rng(7)

def config(kind, n):
    if kind == "uniform":
        return 2*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
    if kind == "tight":          # one cluster at a random scale
        s = 10.0**(-8*rng.random())
        return 0.7*rng.random() + s*(rng.normal(size=n)+1j*rng.normal(size=n))
    if kind == "tree":           # hierarchical clusters, very different scales
        c = np.array([0j]); s = 0.7
        while len(c) < n:
            m = rng.integers(2, 5); ph = np.exp(2j*np.pi*rng.random((len(c), m)))
            c = (c[:, None] + s*ph*rng.random((len(c), m))).ravel(); s *= 10.0**(-3*rng.random())
        return c[:n]
    if kind == "geom":           # lacunary: c_j = 2^{-j} direction random
        return 1.4*(0.3+0.5*rng.random())**np.arange(n)*np.exp(2j*np.pi*rng.random(n))
    if kind == "multi":          # few points with high multiplicity plus singles
        k = max(1, n//6); p = 1.5*np.sqrt(rng.random(k))*np.exp(2j*np.pi*rng.random(k))
        return p[rng.integers(0, k, n)]
    if kind == "line":
        return np.linspace(-1, 1, n) + 1e-3j*rng.normal(size=n)

def quantities(z, c, h, hp, H):
    a = 1/(z[:, None]-c[None, :]); m = np.abs(a)
    W = a.sum(1)+h; W1 = -(a**2).sum(1)+hp
    A1 = m.sum(1)+H; S0 = (m**2).sum(1); S = S0+H
    T = np.zeros(len(z))
    for j in range(len(c)):
        T += (np.abs(a[:, [j]]-a)*m).sum(1)*m[:, j]
    Q = (T+H*S0)/A1+H
    Phi = np.abs(np.imag(W1*np.conj(W)/W))
    return W, W1, A1, S0, S, Q, Phi, -W1/W**2

delta = 0.01
worst = dict(PhiQ=0, W2S=9e9, ReY=9e9, WA=9e9); ngood = 0; ntot = 0; ratio = {}
for rep in range(600):
    kind = ["uniform", "tight", "tree", "geom", "multi", "line"][rep % 6]
    n = int(2**(1+7*rng.random())); c = config(kind, n)
    H = max(1.0, n*10**(rng.random()*1.5-0.0)) if rep % 2 else float(n)
    # sample points at log-uniform distances from random critical points
    M = 3000; j = rng.integers(0, n, M); r = 3.5*10.0**(-11*rng.random(M))
    z = c[j]+r*np.exp(2j*np.pi*rng.random(M))
    ok = np.abs(z) < 1.5; z = z[ok]
    if len(z) == 0: continue
    h = H*rng.random()*np.exp(2j*np.pi*rng.random(len(z))); hp = H*np.exp(2j*np.pi*rng.random(len(z)))
    d = np.abs(z[:, None]-c[None, :]).min(1); z = z[d > 1e-13]; h = h[d > 1e-13]; hp = hp[d > 1e-13]
    W, W1, A1, S0, S, Q, Phi, Y1 = quantities(z, c, h, hp, H)
    worst["PhiQ"] = max(worst["PhiQ"], np.max(Phi/Q))
    g = Q < delta*S0; ntot += len(z); ngood += g.sum()
    if g.any():
        worst["W2S"] = min(worst["W2S"], np.min((np.abs(W)**2/S)[g]))
        worst["ReY"] = min(worst["ReY"], np.min(Y1.real[g])); worst["WA"] = min(worst["WA"], np.min((np.abs(W)/A1)[g]))
    # integral of Q over |z|<1.5: importance sampling with density (1/n) sum_j 1/(2 pi L r_j^2) on 1e-14<r_j<3.5
    M = 6000; L = np.log(3.5/1e-14); j = rng.integers(0, n, M); r = 3.5*np.exp(-L*rng.random(M))
    z = c[j]+r*np.exp(2j*np.pi*rng.random(M)); R = np.abs(z[:, None]-c[None, :])
    keep = (np.abs(z) < 1.5) & (R.min(1) > 1e-13); z = z[keep]; R = R[keep]
    dens = (1/(2*np.pi*L*R**2)).mean(1)
    _, _, _, _, _, Q, _, _ = quantities(z, c, 0*z, 0*z, H)
    I = (Q/dens).sum()/M
    ratio.setdefault(kind, []).append(I/(H+n*np.log(n+4*H)))
print("points", ntot, "with Q<delta S0:", ngood)
print("sup Phi/Q                       ", worst["PhiQ"])
print("on {Q<delta S0}: min |W|^2/S    ", worst["W2S"], "  min Re Y'", worst["ReY"], "  min |W|/A1", worst["WA"])
for k, v in ratio.items(): print("int Q / (H + n log(n+4H))  %-8s max %.3f  mean %.3f" % (k, max(v), np.mean(v)))
