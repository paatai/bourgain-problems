"""Test of the pointwise inequality (4.8) of the paper and of |grad chi| <= 10 sqrt(S), harmonic model (s = 0).
At a point z with g != 0 the nodal line of Re(e^{i theta}(f-c)) through z can have every direction tau,
so (4.8) is tested for random z and random tau.  X = g/W = i|g|/(tau W), so arg X = pi/2 - arg(tau W).
Run: python3 check_paper_sec4.py
"""
import math
import numpy as np
rng = np.random.default_rng(2026)

def conf(kind, n):
    e = np.exp(2j*np.pi*rng.random(n))
    if kind == 0: return 2*np.sqrt(rng.random(n))*e
    if kind == 1: return .3*np.sqrt(rng.random(n))*e+.5
    if kind == 2: return 10**(-5*rng.random(n))*e
    if kind == 3: return np.repeat(1.5*np.sqrt(rng.random(max(1, n//4)))*np.exp(2j*np.pi*rng.random(max(1, n//4))), 4)[:n]
    if kind == 4: return np.linspace(-1.9, 1.9, n)+0j
    m = max(1, int(math.sqrt(n))); c = 1.5*np.sqrt(rng.random(m))*np.exp(2j*np.pi*rng.random(m))
    return c[rng.integers(m, size=n)]+10**(-4*rng.random(n))*e

def fields(z, zeta, h, hp, H, tau):
    """W, W', S, A, Q, d/dl arg F, chi, d chi/dl, theta(X), d theta(X)/dl (nan where W = 0)."""
    a = 1/(z[:, None]-zeta[None, :]); m = np.abs(a)
    A = m.sum(1)+H; S = (m**2).sum(1)+H
    D = np.abs(zeta[:, None]-zeta[None, :])
    T = np.einsum('ij,jk,ik->i', m**2, D, m**2)
    Q = (T+H*S)/A+H
    W = a.sum(1)+h; Wp = -(a**2).sum(1)+hp
    dF = (W*tau).imag
    dS = -2*(m**2*(a*tau[:, None]).real).sum(1)
    x = np.abs(W)**2/S
    dx = 2*(np.conj(W)*Wp*tau).real/S-np.abs(W)**2*dS/S**2
    chi = np.clip(4*x-1, 0, 1); dchi = np.where((x > .25) & (x < .5), 4*dx, 0)
    Yp = -Wp/W**2
    argX = np.pi/2-np.angle(W*tau)
    cX = np.cos(argX); sX = np.sin(argX)
    th = np.arctan2(sX, np.abs(cX))
    dargX = ((1+Yp)*W*tau).imag
    dth = np.sign(cX)*dargX
    return W, Wp, S, A, Q, dF, chi, dchi, th, dth, Yp

tot = 0; worst = -1e99; gradmax = 0; nb = 0; eqmax = 0; adv = -1e99
for trial in range(6000):
    n = int(rng.integers(1, 60)); zeta = conf(trial % 6, n); n = len(zeta)
    H = max(1., n)*(1 if rng.random() < .5 else 10**(2*rng.random()))
    M = 60
    z = 1.25*np.sqrt(rng.random(M))*np.exp(2j*np.pi*rng.random(M))
    k = M//2
    z[:k] = zeta[rng.integers(n, size=k)]+10**(-6*rng.random(k))*np.exp(2j*np.pi*rng.random(k))
    ok = (np.abs(z) < 1.5) & (np.abs(z[:, None]-zeta[None, :]).min(1) > 1e-10); z = z[ok]
    if len(z) == 0: continue
    h = .6*H*rng.random()*np.exp(2j*np.pi*rng.random()); hp = .4*H*rng.random()*np.exp(2j*np.pi*rng.random())
    if rng.random() < .3:            # zeros of W: choose h so that W is small at the first point
        a0 = (1/(z[0]-zeta)).sum()
        if abs(a0) < .6*H: h = -a0*(1+.3*rng.standard_normal())
    tau = np.exp(2j*np.pi*rng.random(len(z)))
    W, Wp, S, A, Q, dF, chi, dchi, th, dth, Yp = fields(z, zeta, h, hp, H, tau)
    rho = 1/(np.abs(W)+np.sqrt(S))
    bad = (Q >= .01*S) & (np.abs(W)**2 <= 2*S)
    dthchi = np.where(chi > 0, chi*dth, 0)+th*dchi
    lhs = .5*np.abs(dF); rhs = dthchi+np.where(bad, 16/rho, np.abs(W)*np.abs(Yp.imag))
    sc = (lhs-rhs)*rho                 # scale invariant, must be <= 0
    worst = max(worst, np.nanmax(sc)); tot += len(z); nb += int(bad.sum())
    # |grad chi| from two orthogonal directions
    d2 = fields(z, zeta, h, hp, H, 1j*tau)[7]
    gradmax = max(gradmax, np.nanmax(np.hypot(dchi, d2)/np.sqrt(S)))
    assert np.all(np.abs(W)[~bad]**2 >= .75*S[~bad]*(1-1e-9)) and np.all(1+Yp.real[~bad] >= .5-1e-9)
    assert np.all(S[bad] <= 100*Q[bad]*(1+1e-12))
    # finite difference check of the derivative of chi*theta along tau (h linear in z)
    if trial % 50 == 0:
        e = 1e-6*rho
        def val(zz):
            a = 1/(zz[:, None]-zeta[None, :]); WW = a.sum(1)+h+hp*(zz-z); SS = (np.abs(a)**2).sum(1)+H
            # theta(X) with X = g/W along the line: arg g changes by Im int W dz
            return WW, SS
        W1, S1 = val(z+e*tau); W0, S0 = val(z-e*tau)
        dg = (W*tau).imag*e+0.5*0
        g0 = np.angle(1j/tau)
        def thchi(WW, SS, ga):
            X = np.exp(1j*ga)/WW
            c = np.clip(4*np.abs(WW)**2/SS-1, 0, 1)
            return np.where(c > 0, c*np.arctan2(X.imag, np.abs(X.real)), 0)
        fd = (thchi(W1, S1, g0+dg)-thchi(W0, S0, g0-dg))/(2*e)
        x = np.abs(W)**2/S; smooth = (np.abs(x-.25) > 1e-3) & (np.abs(x-.5) > 1e-3) & (np.abs(np.cos(np.pi/2-np.angle(W*tau))) > 1e-3)
        if smooth.any(): eqmax = max(eqmax, np.max(np.abs(fd-dthchi)[smooth]*rho[smooth]))
print('points', tot, ' in the bad set', nb)
print('(4.8): max of rho*(left side - right side) =', worst, '(must be <= 0)')
print('max |grad chi|/sqrt(S) =', gradmax, '(paper: 10)')
print('finite differences against the formula for d(chi theta)/dl: max error (scaled)', eqmax)
