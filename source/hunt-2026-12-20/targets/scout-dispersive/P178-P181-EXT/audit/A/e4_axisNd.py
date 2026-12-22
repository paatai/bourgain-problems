# Auditor A, extension, test 4.  N = 4, 5, 6: G = {r < 1} x {rho < 1}, r = |(x,y)|, rho = |z|, z in R^{N-2}, g = (x+iy)/|x+iy| on the whole boundary.
# g is singular on the sphere {r = 0, rho = 1} of dimension N-3; the minimal connection is the (N-2)-ball {r = 0, rho < 1} with volume om = |B^{N-2}|.
# Critical point u = f(r,rho) e^{i th}, Newton's method as in test 3 (Neumann condition at rho = 0).
# Questions as in test 3, now for N >= 4: Theorem 1 (all quantities bounded), (3.2), (1.1), (1.2), int|Ju| >= pi om, 2 int V = d e_eps / d log(1/eps).
import numpy as np, time, scipy.sparse as sp, scipy.sparse.linalg as sla
t0 = time.time()

from math import gamma, pi
def vol(n): return pi**(n/2)/gamma(n/2+1)

def graded(L, h0, hmax, both):
    # nodes on [0,L], spacing h0 at 0 (and at L if both), growth 1.06, at most hmax
    half = L/2 if both else L
    x = [0.0]; h = h0
    while x[-1] < half: x.append(x[-1]+h); h = min(h*1.06, hmax)
    x = np.array(x)*half/x[-1]
    return np.concatenate([x, (L-x[:-1])[::-1]]) if both else x

def run(eps, N_, m=8, f0=None):
    n = N_-2; sph = n*vol(n); H = 1.0
    r = graded(1.0, eps/m, 0.02, False); z = 1-graded(1.0, eps/m, 0.02, False)[::-1]
    nr, nz = len(r), len(z); hr, hz = np.diff(r), np.diff(z)
    wr = np.zeros(nr); wr[:-1] += hr/2; wr[1:] += hr/2; ez = np.concatenate([[0], (z[1:]+z[:-1])/2, [1.0]]); wz = sph*(ez[1:]**n-ez[:-1]**n)/n; cw = sph*((z[1:]**n-z[:-1]**n)/n)/hz
    rm = (r[1:]+r[:-1])/2
    # mass weights int r dr on the dual cells, and int dr / r on the dual cells
    edges = np.concatenate([[0], rm, [1.0]]); mr = (edges[1:]**2-edges[:-1]**2)/2; ir = np.zeros(nr); ir[1:] = np.log(edges[2:]/edges[1:-1])
    R, Z = np.meshgrid(r, z, indexing='ij')
    f = np.minimum(1, R/(1.7*eps)) if f0 is None else np.clip(f0(np.stack([R, Z], -1)), 0, 1)
    f[:, -1] = 1; f[-1, :] = 1; f[0, :] = 0
    free = np.zeros((nr, nz), bool); free[1:-1, :-1] = True; idx = -np.ones((nr, nz), int); idx[free] = np.arange(free.sum())
    N = nr*nz; I = np.arange(N).reshape(nr, nz)
    def lap(a, b, c): return sp.coo_matrix((np.concatenate([c, c, -c, -c]), (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), shape=(N, N))
    cr = (rm/hr)[:, None]*wz[None, :]; cz = mr[:, None]*(cw/hz)[None, :]
    K = (lap(I[:-1].ravel(), I[1:].ravel(), cr.ravel())+lap(I[:, :-1].ravel(), I[:, 1:].ravel(), cz.ravel())+sp.diags((ir[:, None]*wz[None, :]).ravel())).tocsr()
    M = (mr[:, None]*wz[None, :]).ravel(); fr = np.flatnonzero(free.ravel()); Kf = K[fr][:, fr]
    v = f.ravel().copy()
    en = lambda v: 0.5*v@(K@v)+(M*(1-v**2)**2).sum()/(4*eps**2)
    for it in range(60):
        G = (K@v-M*v*(1-v**2)/eps**2)[fr]
        A = (Kf+sp.diags(M[fr]*np.maximum(3*v[fr]**2-1, 0.0 if it < 5 else -9)/eps**2)).tocsc()
        d = sla.spsolve(A, -G); s = 1.0; e0 = en(v)
        while s > 1e-6:
            w = v.copy(); w[fr] += s*d
            if en(w) <= e0+1e-13*abs(e0): break
            s /= 2
        v = w
        if np.abs(s*d).max() < 1e-9: break
    f = v.reshape(nr, nz)
    c = 0.25*(f[1:, 1:]+f[1:, :-1]+f[:-1, 1:]+f[:-1, :-1]); a = rm[:, None]*hr[:, None]*(cw*hz)[None, :]*2*np.pi
    fr_ = 0.5*((f[1:, 1:]-f[:-1, 1:])+(f[1:, :-1]-f[:-1, :-1]))/hr[:, None]; fz_ = 0.5*((f[1:, 1:]-f[1:, :-1])+(f[:-1, 1:]-f[:-1, :-1]))/hz[None, :]
    g2 = fr_**2+fz_**2+c**2/rm[:, None]**2; ze = 1-c**2; m2 = fr_**2+fz_**2
    zm = (z[1:]+z[:-1])/2; dist = np.minimum((1-zm)[None, :], 1-rm[:, None]); far = dist > eps
    V = (ze**2*a).sum()/(4*eps**2); Mo = (m2*a).sum(); J = (np.abs(c)*np.sqrt(m2)/rm[:, None]*a).sum()
    W = [(ze**al*g2*a).sum() for al in (0.1, 0.25, 0.5, 1.0)]; S = [eps**(p-2)*(g2**(p/2)*a*far).sum() for p in (2.1, 2.5, 3.0, 4.0)]
    dens = (g2/2+ze**2/(4*eps**2))*a; B = (dens/np.log(2+dist/eps)).sum(); lay = [(dens*(dist < A*eps)).sum() for A in (1, 4, 16)]
    from scipy.interpolate import RegularGridInterpolator
    return 2*np.pi*en(v), V, Mo, J, W, S, RegularGridInterpolator((r, z), f), (nr, nz, it), B, lay


for N_ in (3, 4, 5, 6):
    om = vol(N_-2); f0 = None; old = None
    for eps in (0.16, 0.08, 0.04, 0.02, 0.01, 0.005, 0.0025):
        E, V, Mo, J, W, S, f0, info, B, lay = run(eps, N_, f0=f0)
        slope = "" if old is None else f" (E(eps)-E(2 eps))/(2 log 2) / (pi om/2) = {(E-old)/(2*np.log(2))/(np.pi*om/2):6.4f}"
        print(f"N {N_} eps {eps:6.4f} grid {info} E/(pi om log 1/eps) {E/(np.pi*om*np.log(1/eps)):6.3f} | int V/(pi om/2) {V/(np.pi*om/2):6.4f}  int|Ju|/(pi om) {J/(np.pi*om):6.4f}  int|grad|u||^2/om {Mo/om:6.4f}"
              f" | int zeta^al|grad u|^2/om al=.1,.25,.5,1: "+" ".join(f"{x/om:7.3f}" for x in W)+" | eps^(p-2) int|grad u|^p/om p=2.1,2.5,3,4: "+" ".join(f"{x/om:7.3f}" for x in S)
              + f" | (3.2) ratios {Mo/(1.5*W[3]):5.3f} {J/W[2]:5.3f} (<= 1) | int e/log(2+d/eps) / (pi om) {B/(np.pi*om):6.3f}  energy/om in d < A eps, A=1,4,16: "+" ".join(f"{x/om:6.3f}" for x in lay)+slope+f" t {time.time()-t0:4.0f}", flush=True)
        old = E
