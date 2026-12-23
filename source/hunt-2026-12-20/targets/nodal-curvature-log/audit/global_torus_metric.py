"""K_phi / E on a real-analytic torus with metric rho |dx|^2 without symmetry (no a priori bound for K_phi is known there).
AI-generated (Grok Build).  Galerkin method with trigonometric polynomials (exact Toeplitz matrix of rho), all eigenvalues up to EMAX;
fields on a fine grid by FFT; nodal line by marching squares; geodesic curvature = sum | turning of the normal - d_n psi * length |."""
import numpy as np, scipy.linalg as sl, time, sys
NB = int(sys.argv[1]) if len(sys.argv) > 1 else 26; EMAX = float(sys.argv[2]) if len(sys.argv) > 2 else 200; M = 640
t0 = time.time()
# rho = 1 + .30 cos(2x+y) + .30 sin(x-3y) + .25 cos(y)  (mean 1, area (2 pi)^2, between .15 and 1.85)
modes = {(0, 0): 1.0, (2, 1): .15, (-2, -1): .15, (1, -3): -.15j, (-1, 3): .15j, (0, 1): .125, (0, -1): .125}
k = np.arange(-NB, NB+1); K1, K2 = np.meshgrid(k, k, indexing='ij'); K1 = K1.ravel(); K2 = K2.ravel(); n = len(K1); idx = {(a, b): i for i, (a, b) in enumerate(zip(K1, K2))}
R = np.zeros((n, n), complex)
for (a, b), v in modes.items():
    for i in range(n):
        j = idx.get((K1[i]-a, K2[i]-b))
        if j is not None: R[i, j] += v
D = (K1**2 + K2**2).astype(float)
# real basis: cos/sin combinations of +-k  -> real symmetric problem
half = [i for i in range(n) if (K1[i], K2[i]) > (0, 0)]; neg = [idx[(-K1[i], -K2[i])] for i in half]; z0 = idx[(0, 0)]; h = len(half)
T = np.zeros((n, n), complex); T[z0, 0] = 1; s = 1/np.sqrt(2)
for q, (i, j) in enumerate(zip(half, neg)):
    T[i, 1+q] = s; T[j, 1+q] = s; T[i, 1+h+q] = -1j*s; T[j, 1+h+q] = 1j*s
Rr = (T.conj().T @ R @ T); assert np.abs(Rr.imag).max() < 1e-12; Rr = Rr.real; Dr = np.concatenate([[0], D[half], D[half]])
w, U = sl.eigh(np.diag(Dr), Rr, subset_by_value=(0.5, EMAX), driver='gvx'); print("size %d, %d eigenvalues in (0.5, %g), %.0f s" % (n, len(w), EMAX, time.time()-t0), flush=True)
C = T @ U
g = 2*np.pi*np.arange(M)/M; X, Y = np.meshgrid(g, g, indexing='ij')
rho = 1 + .3*np.cos(2*X+Y) + .3*np.sin(X-3*Y) + .25*np.cos(Y)
px = (-.6*np.sin(2*X+Y) + .3*np.cos(X-3*Y))/(2*rho); py = (-.3*np.sin(2*X+Y) - .9*np.cos(X-3*Y) - .25*np.sin(Y))/(2*rho)
def field(c):
    F = np.zeros((M, M), complex); F[K1 % M, K2 % M] = c; return np.fft.ifft2(F).real*M*M
def curv(c):
    f = field(c); fx = field(1j*K1*c); fy = field(1j*K2*c); h = 2*np.pi/M
    ro = lambda A, i, j: np.roll(np.roll(A, -i, 0), -j, 1)
    pts = []                                              # crossings on edges: (value arrays) for edges: bottom (x-dir), left (y-dir)
    def edge(di, dj):
        f1 = ro(f, di, dj); s = (f > 0) != (f1 > 0); t = np.where(s, f/np.where(s, f-f1, 1), 0)
        # one secant correction with the exact derivative along the edge (cubic Hermite)
        d0 = (fx*di + fy*dj)*h; d1 = ro(fx*di + fy*dj, di, dj)*h
        for _ in range(3):
            H = f*(1+2*t)*(1-t)**2 + d0*t*(1-t)**2 + f1*t*t*(3-2*t) + d1*t*t*(t-1); dH = 6*t*(t-1)*(f-f1) + d0*(1-t)*(1-3*t) + d1*t*(3*t-2)
            t = np.where(s & (np.abs(dH) > 1e-300), np.clip(t - H/np.where(np.abs(dH) > 1e-300, dH, 1), 0, 1), t)
        it = lambda A: A*(1-t) + ro(A, di, dj)*t
        gx, gy = it(fx), it(fy); return s, t, np.arctan2(gy, gx), it(px), it(py)
    A = edge(1, 0); B = edge(0, 1)
    # the four edges of cell (i,j): bottom A(i,j), top A(i,j+1), left B(i,j), right B(i+1,j)
    sA2 = tuple(ro(q, 0, 1) for q in A); sB2 = tuple(ro(q, 1, 0) for q in B)
    E4 = [(A, lambda t: (t, 0*t)), (sB2, lambda t: (1+0*t, t)), (sA2, lambda t: (t, 1+0*t)), (B, lambda t: (0*t, t))]
    S = np.stack([e[0][0] for e in E4]); cnt = S.sum(0); Kt = 0.0; Lt = 0.0; Kflat = 0.0
    def seg(mask, a, b):
        nonlocal Kt, Lt, Kflat
        ea, pa = E4[a]; eb, pb = E4[b]; xa, ya = pa(ea[1][mask]); xb, yb = pb(eb[1][mask])
        dx, dy = (xb-xa)*h, (yb-ya)*h; L = np.hypot(dx, dy); d = np.angle(np.exp(1j*(eb[2][mask]-ea[2][mask])))
        th = ea[2][mask] + d/2; nx, ny = np.cos(th), np.sin(th)       # unit normal grad phi/|grad phi|; tangent t = rotate by -90: (ny,-nx)
        sgn = np.sign(dx*ny - dy*nx); sgn[sgn == 0] = 1                # +1 if the segment runs along t
        dn = (ea[3][mask]+eb[3][mask])/2*nx + (ea[4][mask]+eb[4][mask])/2*ny
        # t = (ny,-nx): turning of t along the segment = d ;  k_0 with respect to the normal n:  dt/ds = -k n ... signed:  t' = d/ds (sin th, -cos th) = th' (cos th, sin th) = th' n
        k0L = d*sgn                                                    # int k_0 dl w.r.t. n, for the run along t
        Kt += np.abs(k0L - dn*L).sum(); Kflat += np.abs(d).sum(); Lt += (L*np.sqrt(ea[5][mask]*1.0) if len(ea) > 5 else L).sum()
    for a in range(4):
        for b in range(a+1, 4): seg((cnt == 2) & S[a] & S[b], a, b)
    m4 = cnt == 4
    if m4.any():                                                       # saddle cell: decide by the sign at the centre
        fc = (f + ro(f, 1, 0) + ro(f, 0, 1) + ro(f, 1, 1))/4; same = (fc > 0) == (f > 0)
        seg(m4 & same, 0, 1); seg(m4 & same, 2, 3); seg(m4 & ~same, 0, 3); seg(m4 & ~same, 1, 2)
    return Kt, Kflat, Lt, int(m4.sum())
res = []
for q in range(len(w)):
    r = curv(C[:, q]); res.append((w[q],) + r)
res = np.array(res); np.save("/tmp/aud257/torus_metric.npy", res)
E = res[:, 0]; print("eigenfunctions: %d, time %.0f s" % (len(E), time.time()-t0)); edges = [0, 10, 25, 50, 75, 100, 130, 160, 200, 250, 300, 400]
print("   E range      number   K_g/E mean   max    K_g/E^{3/2} max   L_flat/sqrt(E) mean   mean curvature K_g/(L sqrt E)")
for a, b in zip(edges[:-1], edges[1:]):
    s = (E > a) & (E <= b)
    if s.any(): print("  %4d - %4d   %5d     %.3f     %.3f      %.3f            %.3f            %.3f" % (a, b, s.sum(), (res[s, 1]/E[s]).mean(), (res[s, 1]/E[s]).max(), (res[s, 1]/E[s]**1.5).max(), (res[s, 3]/np.sqrt(E[s])).mean(), (res[s, 1]/res[s, 3]/np.sqrt(E[s])).mean()))
