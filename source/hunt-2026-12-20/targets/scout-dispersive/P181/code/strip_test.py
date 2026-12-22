# Test of Steps 1, 3, 4 of P181/CONSTRUCTOR.md on two-dimensional minimizers in a periodic strip.
# Cross-section (R/LZ) x [0,1], walls z = 0 and z = 1 (flat, no side walls), u independent of the third variable (by slicing such a map
# minimizes in three dimensions, per unit length).  Data g_0(x) = exp(2 pi i N x/L) on z = 0 and 1 on z = 1: N vortex lines are forced,
# and they run near the wall z = 0.  v_0(x,z) := g_0(x), so U = u conj(v_0) has the trace 1 on z = 0 and Y(h) = (1/2)(2 pi N/L)^2 L h.
#   test 1: T(h) = int_{S_h} (|d_x u|^2/2 - |d_z u|^2/2 + V) is constant in h  (flux identity behind (1.1), flat wall)
#   test 2: X(h) <= average over a (density rho) of E(u~_a; G_h) for the competitor of 3.3, and this average against the main terms of (3.2)
#   test 3: Z(h_1) against X(h_1), the data terms and X(z_0)  (4.1)
import numpy as np, sys, time
from scipy.optimize import minimize

def data(L, n, N):
    hg = 1.0/n; nx = int(round(L*n)); x = hg*np.arange(nx); z = hg*np.arange(n+1)
    return hg, x, z, np.exp(2j*np.pi*N*x/L), np.ones(nx, complex)

def energy_grad(v, g0, g1, hg, eps, nz):
    nx = len(g0); m = nx*(nz-1)
    c = (v[:m]+1j*v[m:]).reshape(nx, nz-1); u = np.concatenate([g0[:, None], c, g1[:, None]], axis=1)
    dx = np.roll(c, -1, axis=0)-c; dz = np.diff(u, axis=1); q = 1-np.abs(c)**2
    E = .5*np.sum(np.abs(dx)**2)+.5*np.sum(np.abs(dz)**2)+np.sum(q**2)*hg**2/(4*eps**2)
    g = 4*c-np.roll(c, -1, axis=0)-np.roll(c, 1, axis=0)-u[:, 2:]-u[:, :-2]-(hg/eps)**2*q*c
    return E, np.concatenate([g.real.ravel(), g.imag.ravel()])

def solve(L, n, N, eps, seeds):
    hg, x, z, g0, g1 = data(L, n, N); best = None
    kx = 2*np.pi*N/L; X, Zz = np.meshgrid(x, z, indexing='ij')
    w0 = np.exp(1j*kx*X)*np.sinh(kx*(1-Zz))/np.sinh(kx)+Zz
    for sd in seeds:
        w = w0.copy()
        if sd is not None:
            rng = np.random.default_rng(sd)
            for _ in range(6):
                w = w+0.3*rng.normal()*np.sin(np.pi*Zz)*np.exp(1j*(2*np.pi*rng.integers(-3, 4)*X/L+rng.uniform(-6, 6)*Zz+rng.uniform(0, 6.3)))
        c = w[:, 1:-1]; m = c.size
        r = minimize(energy_grad, np.concatenate([c.real.ravel(), c.imag.ravel()]), args=(g0, g1, hg, eps, n), jac=True, method='L-BFGS-B',
                     options=dict(maxiter=8000, maxfun=10000, ftol=1e-14, gtol=1e-7, maxcor=20))
        if best is None or r.fun < best[0]-1e-10:
            best = (r.fun, np.concatenate([g0[:, None], (r.x[:m]+1j*r.x[m:]).reshape(c.shape), g1[:, None]], axis=1), np.abs(r.jac).max(), r.nit)
    return hg, x, z, g0, best

def vortices(u, x, z):
    p = np.angle(u); wr = lambda a: (a+np.pi) % (2*np.pi)-np.pi; pr = np.roll(p, -1, axis=0)
    c = wr(pr[:, :-1]-p[:, :-1])+wr(pr[:, 1:]-pr[:, :-1])+wr(p[:, 1:]-pr[:, 1:])+wr(p[:, :-1]-p[:, 1:])
    i, j = np.where(np.abs(c) > 1); h = z[1]
    return [(round(float(x[a]+h/2), 3), round(float(z[k]+h/2), 3), int(round(c[a, k]/(2*np.pi)))) for a, k in zip(i, j)]

# density rho with parameters eta, th
ETA, TH = 0.5, 0.2
al = np.sqrt(np.pi/(2*(np.pi-ETA)**3/3))
F = lambda p: al*np.maximum(np.minimum(p, 2*np.pi-p)-ETA, 0)

def I12(zeta):
    # exact I_1, I_2 for sig = uniform on (1-2th,1-th)
    phi = 2*np.angle(-1j*(zeta-1)) % (2*np.pi)            # zeta = 1+s'(e^{i phi}-1): arg(zeta-1) = phi/2+pi/2
    s1 = np.abs(zeta-1)/(2*np.maximum(np.sin(phi/2), 1e-12))
    t = np.clip(s1, 1-2*TH, 1-TH); F2 = F(phi)**2
    A = np.log(t/(1-2*TH))/TH; B = (t**2-(1-2*TH)**2)/(2*TH)
    return s1*2*F2/np.pi*A, F2*B/(np.pi*np.maximum(1-np.cos(phi), 1e-12)*np.maximum(s1, 1e-9)**3)

def sample_a(M):
    # stratified sample of rho: phi with density F^2/pi, s uniform on (1-2th,1-th)
    q = (np.arange(M)+.5)/M; g = np.linspace(0, 2*np.pi, 20001); cdf = np.cumsum(F(g)**2); cdf /= cdf[-1]
    phi = np.interp(q, cdf, g); s = 1-2*TH+TH*((np.arange(M)*0.6180339887) % 1.0)
    return 1+s*(np.exp(1j*phi)-1)

def competitor_average(U, u, g0, kx, hg, eps, j, M=96, sub=2):
    # average over a of the energy of u~_a in 0<z<h, h = z_j; finite differences on a grid with spacing hg/sub in both variables
    h = j*hg; nx = len(g0); Uh = U[:, j]; uh = u[:, j]
    xi = np.fft.fftfreq(nx, 1.0/nx)
    def fine(f):                                                                        # trigonometric interpolation in x
        fh = np.fft.fft(f); G = np.zeros(nx*sub, complex); k = nx//2; G[:k] = fh[:k]; G[-k:] = fh[-k:]; return np.fft.ifft(G)*sub
    Uf = fine(Uh); uf = fine(uh); xf = hg/sub*np.arange(nx*sub); g0f = np.exp(1j*kx*xf)
    d = hg/sub; zf = d*np.arange(j*sub+1); kap = eps/h; lam = np.clip((zf-(h-eps))/eps, 0, 1)
    W = 1+np.minimum(zf/(h-eps), 1)[None, :]*(Uf[:, None]-1); tot = []; vals = []
    for a in sample_a(M):
        P = lambda q: np.minimum(1, np.abs(q-a)/kap)*(lambda y: y/np.maximum(np.abs(y), 1e-14))((q-a)*(1-np.conj(a)*q))
        PW = P(W); t = ((1-lam)[None, :]*PW+lam[None, :]*Uf[:, None])*g0f[:, None]+lam[None, :]*(uf-Uf*g0f)[:, None]
        dx = np.roll(t, -1, axis=0)-t; dz = np.diff(t, axis=1); wz = np.ones(len(zf)); wz[0] = wz[-1] = .5
        E = .5*np.sum(np.abs(dx)**2*wz)+.5*np.sum(np.abs(dz)**2)+np.sum((1-np.abs(t)**2)**2*wz)*d**2/(4*eps**2)
        vals.append(E)
    return np.mean(vals), np.min(vals)

def run(L, N, eps, n, seeds, M=96, sub=2):
    t0 = time.time(); hg, x, z, g0, (E, u, gm, nit) = solve(L, n, N, eps, seeds); kx = 2*np.pi*N/L; nz = n
    U = u*np.conj(g0)[:, None]
    ux = (np.roll(u, -1, axis=0)-np.roll(u, 1, axis=0))/(2*hg); uz = np.gradient(u, hg, axis=1, edge_order=2); V = (1-np.abs(u)**2)**2/(4*eps**2)
    Ux = (np.roll(U, -1, axis=0)-np.roll(U, 1, axis=0))/(2*hg); S = lambda a: hg*a.sum(axis=0)
    tau, nor, pot = S(np.abs(ux)**2), S(np.abs(uz)**2), S(V); Xp = .5*(tau+nor)+pot; T = .5*tau-.5*nor+pot
    X = np.concatenate([[0], np.cumsum(.5*hg*(Xp[1:]+Xp[:-1]))]); Y = .5*kx**2*L*z
    vs = vortices(u, x, z)
    print(f"\n### L={L} N={N} eps={eps} grid 1/{n}: E={E:.4f} |grad|max={gm:.1e} it={nit} time {time.time()-t0:.0f}s   vortices {vs}")
    in_ = (z > .02) & (z < .98)
    print("  test 1: T(h): min %.4f max %.4f (mean %.4f); max over h of X'(h) = %.2f" % (T[in_].min(), T[in_].max(), T[in_].mean(), Xp.max()))
    print("  test 2:   h     h/eps    X(h)   avg E(u~_a)  min_a   k_h*Main(h)   m/h+hD   Y(h)   layer   C=(avg-k Main)/(m/h+hD+Y+layer)")
    hv = np.mean([v[1] for v in vs]); rows = []
    for h in sorted(set([round(f*hv/hg)*hg for f in (.7, .85, 1.0, 1.15, 1.4, 1.8, 2.4)])):
        j = int(round(h/hg))
        if h > .95 or eps/h > .13: continue
        I1, I2 = I12(U[:, j]); k = np.log(h/eps); D = S(np.abs(Ux)**2)[j]; m = S(np.abs(U-1)**2)[j]
        main = k*np.pi/2*(hg*I1.sum()/h+h*hg*np.sum(I2*np.abs(Ux[:, j])**2)); lay = eps*(Xp[j]+.5*kx**2*L); low = m/h+h*D
        avg, mn = competitor_average(U, u, g0, kx, hg, eps, j, M, sub)
        print("         %6.3f %7.1f %8.3f %10.3f %9.3f %11.3f %9.3f %8.3f %7.3f %8.3f   %s" % (h, h/eps, X[j], avg, mn, main, low, Y[j], lay, (avg-main)/(low+Y[j]+lay), 'X<=min_a' if X[j] <= mn+1e-6 else 'VIOLATION'))
    Cs = 5; sel = np.arange(nz+1)[(z >= Cs*eps-1e-12) & (z <= .96)]; k = np.log(z[sel]/eps); f = X[sel]/(k*z[sel]); fy = Y[sel]/(k*z[sel])
    Zf = np.concatenate([[0], np.cumsum(.5*hg*(f[1:]+f[:-1]))]); Zy = np.concatenate([[0], np.cumsum(.5*hg*(fy[1:]+fy[:-1]))])
    print("  test 3 (C_*=5):  h_1    X(h_1)   Z(h_1)   Z/X    X(z_0)   Y+int Y/(k h)   |T|h_1    (Z-0.99X)/(X(z_0)+Y+int Y/(kh)+|T|h_1)")
    for h in (.1, .15, .2, .3, .4, .5, .7, .95):
        i = np.searchsorted(z[sel], h)
        if i <= 0 or i >= len(sel): continue
        d = X[sel[0]]+Y[sel[i]]+Zy[i]+abs(T.mean())*z[sel[i]]
        print("                 %6.3f %8.3f %8.3f %6.3f %8.3f %10.3f %10.3f %10.3f" % (z[sel[i]], X[sel[i]], Zf[i], Zf[i]/X[sel[i]], X[sel[0]], Y[sel[i]]+Zy[i], abs(T.mean())*z[sel[i]], (Zf[i]-.99*X[sel[i]])/d))
    print("  int V = %.4f = %.4f * (pi/2) N;  weighted energy int e/log(2+d/eps) = %.4f" % (hg*np.sum(pot[1:-1])+.5*hg*(pot[0]+pot[-1]), hg*np.sum(pot)/(np.pi/2*N), hg*np.sum(Xp/np.log(2+np.minimum(z, 1-z)/eps))))
    sys.stdout.flush(); return u

if __name__ == '__main__':
    print("mass check of the sample: |a|max =", np.abs(sample_a(400)).max(), " dist(supp rho, S^1) =", 1-np.abs(sample_a(4000)).max())
    for args in [(2.0, 1, .02, 200, [None, 1]), (2.0, 1, .01, 400, [None]), (2.0, 3, .01, 400, [None]), (1.0, 1, .01, 400, [None])]:
        run(*args)
