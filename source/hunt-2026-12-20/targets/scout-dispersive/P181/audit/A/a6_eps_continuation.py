# Auditor A, test 6. Continuation in eps: eps = 0.04, 0.02, 0.01, 0.005 on grids eps/3.2, each level started from the interpolated solution of
# the level before.  Data at small scale r = 0.1 (where the ratios of test 5 were still growing).  Question: do int V/K0 and B/K0 saturate?
import sys, time, numpy as np
src = open('a2_minimizer2d.py').read().split("t0 = time.time()")[0]
t0 = time.time()

def space(nz):
    ns = {}
    sys.argv = ['a6', '0']
    exec(src.replace("L, H, nz = 2.0, 1.0, 128", f"L, H, nz = 2.0, 1.0, {nz}"), ns)
    return ns

def refine(u):
    """bilinear interpolation to the grid with half the step (periodic in x)"""
    nx, m = u.shape
    a = np.empty((2*nx, m), complex); a[::2] = u; a[1::2] = 0.5*(u+np.roll(u, -1, 0))
    b = np.empty((2*nx, 2*m-1), complex); b[:, ::2] = a; b[:, 1::2] = 0.5*(a[:, 1:]+a[:, :-1])
    return b

def data(ns, name):
    x, wd = ns['x'], ns['winding']
    if name == 'g = exp(i 4 pi x)': return np.exp(4j*np.pi*x)
    if name == 'dipole r=.1 dist .5': return wd(0.75, 0.1)*np.conj(wd(1.25, 0.1))
    if name == 'one winding r=.1': return wd(1.0, 0.1)
    if name == '3 windings r=.1,.05,.2': return wd(0.4, 0.1)*wd(1.0, 0.05)*np.conj(wd(1.5, 0.2))

levels = [(0.04, 80), (0.02, 160), (0.01, 320), (0.005, 640)]
spaces = {}
for name in ('one winding r=.1', 'dipole r=.1 dist .5', 'g = exp(i 4 pi x)', '3 windings r=.1,.05,.2'):
    u = None
    for eps, nz in levels:
        if nz not in spaces: spaces[nz] = space(nz)
        ns = spaces[nz]; nx, dx, z, H = ns['nx'], ns['dx'], ns['z'], ns['H']
        gb = data(ns, name); gt = np.ones(nx, complex)
        w = ns['harm'](gb, gt)
        dxw = np.roll(w, -1, 0)-w; dzw = w[:, 1:]-w[:, :-1]
        K0 = (np.abs(dxw[:, 1:-1])**2).sum()+(np.abs(dzw)**2).sum()+0.5*(np.abs(dxw[:, 0])**2).sum()
        if u is None:
            starts = [w]
            d = np.minimum(z, H-z)[None, :]*np.ones((nx, 1)); rng = np.random.default_rng(3)
            for _ in range(3):
                a = 0.25*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
                kap = np.minimum(1/8, eps/np.maximum(d, 1e-9)); y = w-a; m = np.abs(y); e = y/np.maximum(m, 1e-12)
                b = (np.conj(a)*e).real; t = -b+np.sqrt(b*b+1-abs(a)**2)
                starts.append(np.minimum(1, m/kap)*(a+t*e))
        else:
            v = refine(u); v[:, 0] = gb; v[:, -1] = gt; starts = [v]
        E, u = ns['solve'](gb, gt, eps, starts, maxit=4000)
        V = (1-np.abs(u)**2)**2/(4*eps**2)
        ex = 0.5*np.abs(np.roll(u, -1, 0)-u)**2/dx**2; ez = 0.5*np.abs(u[:, 1:]-u[:, :-1])**2/dx**2
        row = 0.5*(ex[:, 1:]+ex[:, :-1]+V[:, 1:]+V[:, :-1])+ez
        zm = (np.arange(nz)+0.5)*dx; dm = np.minimum(zm, H-zm)
        B = (row/np.log(2+dm/eps)).sum()*dx*dx; pot = V[:, 1:-1].sum()*dx*dx
        rho = np.abs(u); M = ((np.roll(rho, -1, 0)-rho)**2).sum()+((rho[:, 1:]-rho[:, :-1])**2).sum()
        ph = np.angle(u); w1 = lambda t: (t+np.pi) % (2*np.pi)-np.pi
        dph = w1(np.roll(ph, -1, 0)-ph); dpz = w1(ph[:, 1:]-ph[:, :-1])
        vort = np.rint((dph[:, :-1]+np.roll(dpz, -1, 0)-dph[:, 1:]-dpz)/(2*np.pi)).astype(int)
        hts = np.sort(np.repeat(zm[None, :], nx, 0)[vort != 0]) if (vort != 0).any() else np.array([])
        print(f"{name:24s} eps {eps:6.4f} K0 {K0:7.3f} E {E:8.3f} int V/K0 {pot/K0:6.3f} int|grad|u||^2/K0 {M/K0:6.3f} B/K0 {B/K0:6.3f}"
              f" int V/(pi/2 #vort) {pot/(np.pi/2*max(1, len(hts))):6.3f} #vort {len(hts)} heights {np.round(hts[:4], 3)} t {time.time()-t0:6.0f}", flush=True)
        if time.time()-t0 > 1000: sys.exit("time limit")
