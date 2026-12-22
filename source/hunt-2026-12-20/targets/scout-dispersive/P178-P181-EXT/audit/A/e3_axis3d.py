# Auditor A, extension, test 3.  N = 3, cylinder {r < 1, 0 < z < H}, g = (x+iy)/|x+iy| on the whole boundary (two singular points, degrees +1, -1),
# minimal connection L_G(g) = H (the axis).  Critical point u = f(r,z) e^{i th}, f real, by Newton's method for the discrete energy
#   E = 2 pi int int [ (f_r^2 + f_z^2 + f^2/r^2)/2 + (1-f^2)^2/(4 eps^2) ] r dr dz,   f = 0 on r = 0, f = 1 on the rest of the boundary.
# Questions: int|Ju| >= pi L_G(g) for every eps (Theorem 2 (c), constant pi);  sizes of int V, int|grad|u||^2, int zeta^al|grad u|^2, eps^{p-2} int_{d>eps}|grad u|^p;  (3.2);  2 int V = d e_eps / d log(1/eps);
# (1.1): int e/log(2+d/eps) against Lam(g) = pi H;  (1.2): the energy in {d < A eps} tends to 0.
import numpy as np, time, scipy.sparse as sp, scipy.sparse.linalg as sla
t0 = time.time()

def graded(L, h0, hmax, both):
    # nodes on [0,L], spacing h0 at 0 (and at L if both), growth 1.06, at most hmax
    half = L/2 if both else L
    x = [0.0]; h = h0
    while x[-1] < half: x.append(x[-1]+h); h = min(h*1.06, hmax)
    x = np.array(x)*half/x[-1]
    return np.concatenate([x, (L-x[:-1])[::-1]]) if both else x

def run(eps, H=2.0, m=8, f0=None):
    r = graded(1.0, eps/m, 0.02, False); z = graded(H, eps/m, 0.02, True)
    nr, nz = len(r), len(z); hr, hz = np.diff(r), np.diff(z)
    wr = np.zeros(nr); wr[:-1] += hr/2; wr[1:] += hr/2; wz = np.zeros(nz); wz[:-1] += hz/2; wz[1:] += hz/2
    rm = (r[1:]+r[:-1])/2
    # mass weights int r dr on the dual cells, and int dr / r on the dual cells
    edges = np.concatenate([[0], rm, [1.0]]); mr = (edges[1:]**2-edges[:-1]**2)/2; ir = np.zeros(nr); ir[1:] = np.log(edges[2:]/edges[1:-1])
    R, Z = np.meshgrid(r, z, indexing='ij')
    f = np.minimum(1, R/(1.7*eps)) if f0 is None else np.clip(f0(np.stack([R, Z], -1)), 0, 1)
    f[:, 0] = 1; f[:, -1] = 1; f[-1, :] = 1; f[0, :] = 0
    free = np.zeros((nr, nz), bool); free[1:-1, 1:-1] = True; idx = -np.ones((nr, nz), int); idx[free] = np.arange(free.sum())
    N = nr*nz; I = np.arange(N).reshape(nr, nz)
    def lap(a, b, c): return sp.coo_matrix((np.concatenate([c, c, -c, -c]), (np.concatenate([a, b, a, b]), np.concatenate([a, b, b, a]))), shape=(N, N))
    cr = (rm/hr)[:, None]*wz[None, :]; cz = mr[:, None]/hz[None, :]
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
    c = 0.25*(f[1:, 1:]+f[1:, :-1]+f[:-1, 1:]+f[:-1, :-1]); a = rm[:, None]*hr[:, None]*hz[None, :]*2*np.pi
    fr_ = 0.5*((f[1:, 1:]-f[:-1, 1:])+(f[1:, :-1]-f[:-1, :-1]))/hr[:, None]; fz_ = 0.5*((f[1:, 1:]-f[1:, :-1])+(f[:-1, 1:]-f[:-1, :-1]))/hz[None, :]
    g2 = fr_**2+fz_**2+c**2/rm[:, None]**2; ze = 1-c**2; m2 = fr_**2+fz_**2
    zm = (z[1:]+z[:-1])/2; dist = np.minimum(np.minimum(zm, H-zm)[None, :], 1-rm[:, None]); far = dist > eps
    V = (ze**2*a).sum()/(4*eps**2); Mo = (m2*a).sum(); J = (np.abs(c)*np.sqrt(m2)/rm[:, None]*a).sum()
    W = [(ze**al*g2*a).sum() for al in (0.1, 0.25, 0.5, 1.0)]; S = [eps**(p-2)*(g2**(p/2)*a*far).sum() for p in (2.1, 2.5, 3.0, 4.0)]
    dens = (g2/2+ze**2/(4*eps**2))*a; B = (dens/np.log(2+dist/eps)).sum(); lay = [(dens*(dist < A*eps)).sum() for A in (1, 4, 16)]
    from scipy.interpolate import RegularGridInterpolator
    return 2*np.pi*en(v), V, Mo, J, W, S, RegularGridInterpolator((r, z), f), (nr, nz, it), B, lay

H = 2.0; f0 = None; old = None
for eps in (0.16, 0.08, 0.04, 0.02, 0.01, 0.005, 0.0025):
    E, V, Mo, J, W, S, f0, info, B, lay = run(eps, H, f0=f0)
    slope = "" if old is None else f" (E(eps)-E(2 eps))/(2 log 2) / (pi H/2) = {(E-old)/(2*np.log(2))/(np.pi*H/2):6.4f}"
    print(f"eps {eps:6.4f} grid {info} E {E:8.3f} E/(pi H log 1/eps) {E/(np.pi*H*np.log(1/eps)):6.3f} | int V/(pi H/2) {V/(np.pi*H/2):6.4f}  int|Ju|/(pi H) {J/(np.pi*H):6.4f}  int|grad|u||^2/H {Mo/H:6.4f}"
          f" | int zeta^al|grad u|^2/H al=.1,.25,.5,1: "+" ".join(f"{x/H:7.3f}" for x in W)+" | eps^(p-2) int|grad u|^p/H p=2.1,2.5,3,4: "+" ".join(f"{x/H:7.3f}" for x in S)
          + f" | (3.2) ratios {Mo/(1.5*W[3]):5.3f} {J/W[2]:5.3f} (<= 1) | int e/log(2+d/eps) / (pi H) {B/(np.pi*H):6.3f}  energy in d < A eps, A=1,4,16: "+" ".join(f"{x:6.3f}" for x in lay)+slope+f" t {time.time()-t0:4.0f}", flush=True)
    old = E
