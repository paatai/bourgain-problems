# Auditor A, extension, test 2.  N = 2, strip (R/2Z) x (0,1), numerical minimizers (solver of P181/audit/A/a2_minimizer2d.py, continuation in eps).
# Question: are all quantities of Theorem 1 bounded as eps -> 0, also for small alpha and p near 2, and do (3.2) and int|Ju| >= pi |number of vortices| hold?
# Data on z = 0 (trace 1 on z = 1): one winding, three windings of different sign and scale, two equal windings, and a pure phase (no vortex).
import sys, time, os, numpy as np
P = '/agent/repos/bourgain-problems/source/hunt-2026-12-20/targets/scout-dispersive/P181/audit/A/a2_minimizer2d.py'
src = open(P).read().split("t0 = time.time()")[0]
t0 = time.time(); LIMIT = float(os.environ.get('LIMIT', 1100))

def space(nz):
    ns = {}
    sys.argv = ['e2', '0']
    exec(src.replace("L, H, nz = 2.0, 1.0, 128", f"L, H, nz = 2.0, 1.0, {nz}"), ns)
    return ns

def refine(u):
    nx, m = u.shape
    a = np.empty((2*nx, m), complex); a[::2] = u; a[1::2] = 0.5*(u+np.roll(u, -1, 0))
    b = np.empty((2*nx, 2*m-1), complex); b[:, ::2] = a; b[:, 1::2] = 0.5*(a[:, 1:]+a[:, :-1])
    return b

def data(ns, name):
    x, wd = ns['x'], ns['winding']
    if name == 'one winding r=.1': return wd(1.0, 0.1)
    if name == 'three windings +,+,-': return wd(0.4, 0.1)*wd(1.0, 0.05)*np.conj(wd(1.5, 0.2))
    if name == 'two equal windings r=.3': return wd(0.7, 0.3)*wd(1.3, 0.3)
    if name == 'phase 2.5 sin(2 pi x)': return np.exp(2.5j*np.sin(2*np.pi*x))

levels = [(0.04, 80), (0.02, 160), (0.01, 320)]
ALPHA = (0.1, 0.25, 0.5, 1.0); PP = (2.1, 2.5, 3.0, 4.0)
spaces = {}
for name in ('one winding r=.1', 'two equal windings r=.3', 'three windings +,+,-', 'phase 2.5 sin(2 pi x)'):
    u = None
    for eps, nz in levels:
        if nz not in spaces: spaces[nz] = space(nz)
        ns = spaces[nz]; nx, dx, z, H = ns['nx'], ns['dx'], ns['z'], ns['H']
        gb = data(ns, name); gt = np.ones(nx, complex); w = ns['harm'](gb, gt)
        if u is None:
            starts = [w]; d = np.minimum(z, H-z)[None, :]*np.ones((nx, 1)); rng = np.random.default_rng(3)
            for _ in range(3):
                a = 0.25*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
                kap = np.minimum(1/8, eps/np.maximum(d, 1e-9)); y = w-a; m = np.abs(y); e = y/np.maximum(m, 1e-12)
                b = (np.conj(a)*e).real; t = -b+np.sqrt(b*b+1-abs(a)**2)
                starts.append(np.minimum(1, m/kap)*(a+t*e))
        else:
            v = refine(u); v[:, 0] = gb; v[:, -1] = gt; starts = [v]
        E, u = ns['solve'](gb, gt, eps, starts, maxit=4000)
        U = np.concatenate([u, u[:1]], 0)
        c = 0.25*(U[1:, 1:]+U[1:, :-1]+U[:-1, 1:]+U[:-1, :-1])
        def grad(f): return (f[1:, 1:]+f[1:, :-1]-f[:-1, 1:]-f[:-1, :-1])/(2*dx), (f[1:, 1:]-f[1:, :-1]+f[:-1, 1:]-f[:-1, :-1])/(2*dx)
        ux, uz = grad(U); rx, rz = grad(np.abs(U))
        R = np.abs(U); zeta = np.maximum(0, 1-0.25*(R[1:, 1:]**2+R[1:, :-1]**2+R[:-1, 1:]**2+R[:-1, :-1]**2))
        g2 = np.abs(ux)**2+np.abs(uz)**2; J = (np.conj(ux)*uz).imag; A = dx*dx
        zm = (np.arange(nz)+0.5)*dx; dm = np.minimum(zm, H-zm)[None, :]; far = (dm > eps)
        V = (zeta**2).sum()*A/(4*eps**2); M = (rx**2+rz**2).sum()*A; Jac = np.abs(J).sum()*A
        W = [(zeta**al*g2).sum()*A for al in ALPHA]; S = [eps**(p-2)*((g2**(p/2))*far).sum()*A for p in PP]
        ph = np.angle(u); w1 = lambda t: (t+np.pi) % (2*np.pi)-np.pi
        dph = w1(np.roll(ph, -1, 0)-ph); dpz = w1(ph[:, 1:]-ph[:, :-1])
        vort = np.rint((dph[:, :-1]+np.roll(dpz, -1, 0)-dph[:, 1:]-dpz)/(2*np.pi)).astype(int)
        nv = int(np.abs(vort).sum())
        print(f"{name:24s} eps {eps:5.3f} E {E:7.3f} #v {nv} intV {V:6.3f} int|grad|u||^2 {M:6.3f} int|Ju| {Jac:6.3f} (pi#v {np.pi*nv:6.3f})"
              f" | zeta^al|grad u|^2, al={ALPHA}: "+" ".join(f"{s:7.3f}" for s in W)+f" | eps^(p-2)|grad u|^p, p={PP}: "+" ".join(f"{s:7.3f}" for s in S)
              + f" | (3.2): {M/(1.5*W[3]) if W[3] > 0 else 0:5.3f} {Jac/W[2] if W[2] > 0 else 0:5.3f} (<= 1) t {time.time()-t0:5.0f}", flush=True)
        if time.time()-t0 > LIMIT: sys.exit("time limit")
