# Audit B, script 3: numerical minimizers in the two-dimensional analogue (= translation invariant lines parallel to the wall).
# G = {(x,z): x in R/Z, 0<z<H}, u = g0 on z=0, u = g1 on z=H, |g0|=|g1|=1.  E = int |grad u|^2/2 + (1-|u|^2)^2/(4 eps^2).
# Printed for each datum and eps: K0 = int|grad w|^2 (w harmonic extension), E, V = int V_eps, M = int |grad|u||^2,
# WB = int e_eps/log(2+d/eps), ratios V/(1+K0), WB/(1+K0), M/(1+K0); number of vortices; check of (1.1): T(h) constant.
import numpy as np, sys, time
from scipy.optimize import minimize
pi = np.pi
def blaschke(x, x0, r):      # degree one loop in x of period 1, concentrated at x0 on the scale r
    s = np.sin(pi*(x-x0-1j*r)); t = np.sin(pi*(x-x0+1j*r)); f = s/t
    return f/np.abs(f)
def K0(g0, g1, H):
    n = len(g0); a = np.fft.fft(g0)/n; b = np.fft.fft(g1)/n; k = np.abs(2*pi*np.fft.fftfreq(n, 1/n)); out = 0.
    nz = k > 0; kk = np.minimum(k[nz]*H, 300)
    out += np.sum(k[nz]*((np.abs(a[nz])**2+np.abs(b[nz])**2)/np.tanh(kk)-2*np.real(a[nz]*np.conj(b[nz]))/np.sinh(kk)))
    return out+np.abs(a[0]-b[0])**2/H
def harm(g0, g1, H, z):
    n = len(g0); a = np.fft.fft(g0); b = np.fft.fft(g1); k = np.abs(2*pi*np.fft.fftfreq(n, 1/n)); W = np.zeros((len(z), n), complex)
    for i, zz in enumerate(z):
        kk = np.maximum(k, 1e-9)
        A = np.exp(-kk*zz)*(1-np.exp(-2*kk*(H-zz)))/(1-np.exp(-2*kk*H)); B = np.exp(-kk*(H-zz))*(1-np.exp(-2*kk*zz))/(1-np.exp(-2*kk*H))
        W[i] = np.fft.ifft(a*A+b*B)
    return W
def solve(g0f, g1f, H, eps, starts, ppe=3.0, maxit=4000):
    nx = int(np.ceil(ppe/eps/8)*8); dx = 1/nx; nz = int(round(H/dx)); dz = H/nz
    x = np.arange(nx)*dx; z = np.arange(nz+1)*dz
    g0 = g0f(x); g1 = g1f(x); d = np.minimum(z, H-z)[:, None]
    def full(v):
        U = np.empty((nz+1, nx), complex); U[0] = g0; U[-1] = g1
        U[1:-1] = (v[:v.size//2]+1j*v[v.size//2:]).reshape(nz-1, nx); return U
    def fg(v):
        U = full(v); ux = (np.roll(U, -1, 1)-U)/dx; uz = (U[1:]-U[:-1])/dz; q = 1-np.abs(U)**2
        E = 0.5*(np.sum(np.abs(ux[1:-1])**2)+np.sum(np.abs(uz)**2))*dx*dz+np.sum(q[1:-1]**2)*dx*dz/(4*eps**2)
        G = -(ux-np.roll(ux, 1, 1))[1:-1]/dx-(uz[1:]-uz[:-1])/dz-U[1:-1]*q[1:-1]/eps**2
        G = G*dx*dz
        return E, np.concatenate([G.real.ravel(), G.imag.ravel()])
    w = harm(g0, g1, H, z); best = None
    for a in starts:
        kap = np.minimum(1/8, eps/np.maximum(d, 1e-12)); f = w-a; r = np.abs(f)
        e = f/np.maximum(r, 1e-14); b = np.real(e*np.conj(a)); t = -b+np.sqrt(np.maximum(b*b+1-abs(a)**2, 0)); P = a+t*e
        U = np.minimum(1, r/kap)*P
        v = np.concatenate([U[1:-1].real.ravel(), U[1:-1].imag.ravel()])
        s = minimize(fg, v, jac=True, method='L-BFGS-B', options=dict(maxiter=maxit, maxfun=2*maxit, maxcor=12, ftol=1e-11, gtol=1e-8*dx))
        if best is None or s.fun < best[0]: best = (s.fun, s.x, s.nit, fg(v)[0])
    U = full(best[1]); ux = (np.roll(U, -1, 1)-U)/dx; uz = (U[1:]-U[:-1])/dz; q = 1-np.abs(U)**2; m = np.abs(U)
    V = np.sum(q**2)*dx*dz/(4*eps**2)
    M = (np.sum(((np.roll(m, -1, 1)-m)/dx)**2)+np.sum(((m[1:]-m[:-1])/dz)**2))*dx*dz
    ed = 0.5*np.abs(ux)**2; ed = 0.5*(ed+np.roll(ed, 1, 1))+q**2/(4*eps**2); ez = 0.5*np.abs(uz)**2
    zm = (z[1:]+z[:-1])/2; dm = np.minimum(zm, H-zm)[:, None]
    WB = np.sum(ed[1:-1]/np.log(2+d[1:-1]/eps))*dx*dz+np.sum(ez/np.log(2+dm/eps))*dx*dz
    # flux T(h) at half levels
    Th = (0.5*np.sum(np.abs(ux)**2, 1)+np.sum(q**2, 1)/(4*eps**2))*dx; Th = 0.5*(Th[1:]+Th[:-1])-np.sum(np.abs(uz)**2, 1)*dx/2
    # vortices: winding around plaquettes
    ang = np.angle(U); wr = lambda t: (t+pi) % (2*pi)-pi
    W = wr(np.roll(ang, -1, 1)-ang)[:-1]+wr(np.roll(ang[1:], -1, 1)-np.roll(ang[:-1], -1, 1))-wr(np.roll(ang, -1, 1)-ang)[1:]-wr(ang[1:]-ang[:-1])
    W = np.rint(W/(2*pi)).astype(int); I, J = np.nonzero(W)
    return dict(E=best[0], V=V, M=M, WB=WB, T=(Th[2:-2].min(), Th[2:-2].max()), n=(int((W > 0).sum()), int((W < 0).sum())), pos=[(round(x[j], 3), round(min(zm[i], H-zm[i])/eps, 1)) for i, j in zip(I, J)][:12], it=best[2], E0=best[3], K=K0(g0, g1, H), X=None)
def report(name, g0f, g1f, H, epss, starts):
    print("--", name, flush=True)
    for eps in epss:
        t = time.time(); r = solve(g0f, g1f, H, eps, starts)
        print("  1/eps %5.0f K0 %7.3f E %8.3f (start %8.3f) V %7.3f M %6.3f WB %7.3f | V/(1+K0) %.3f WB/(1+K0) %.3f M/(1+K0) %.3f | vort +%d -%d T in [%.3f,%.3f] it %d %.0fs pos(x,d/eps) %s"
              % (1/eps, r['K'], r['E'], r['E0'], r['V'], r['M'], r['WB'], r['V']/(1+r['K']), r['WB']/(1+r['K']), r['M']/(1+r['K']), r['n'][0], r['n'][1], r['T'][0], r['T'][1], r['it'], time.time()-t, r['pos']), flush=True)
one = lambda x: np.ones_like(x)+0j
if __name__ == "__main__":
    which = sys.argv[1]
    st = [0.0, 0.15*np.exp(1j), 0.2*np.exp(3j)]
    if which == "single":
        for j in (2, 4, 6):
            report("one loop of scale r = 2^-%d, g1 = 1" % j, lambda x, j=j: blaschke(x, 0.5, 2.0**-j), one, 0.5, [1/32, 1/64, 1/128, 1/256], st[:2])
    if which == "dipole":
        for (r, s) in ((0.05, 0.2), (0.02, 0.1), (0.01, 0.03)):
            report("dipole, loops +1,-1 of scale %g at distance %g" % (r, s), lambda x, r=r, s=s: blaschke(x, 0.5-s/2, r)*np.conj(blaschke(x, 0.5+s/2, r)), one, 0.5, [1/32, 1/64, 1/128, 1/256], st[:2])
    if which == "nested":
        for D in (3, 5, 7):
            report("nested loops r_j = 2^-j/4, j = 0..%d, same centre" % (D-1), lambda x, D=D: np.prod([blaschke(x, 0.5, 2.0**-j/4) for j in range(D)], axis=0), one, 0.5, [1/32, 1/64, 1/128, 1/256], st[:2])
    if which == "random":
        rng = np.random.default_rng(3)
        for N in (6, 12, 24):
            xs = rng.random(N); rs = np.exp(rng.uniform(np.log(0.004), np.log(0.08), N)); sg = rng.choice([-1, 1], N)
            g = lambda x, xs=xs, rs=rs, sg=sg: np.prod([blaschke(x, a, b) if s > 0 else np.conj(blaschke(x, a, b)) for a, b, s in zip(xs, rs, sg)], axis=0)
            report("%d random loops, scales in (0.004,0.08), total degree %d" % (N, sg.sum()), g, one, 0.5, [1/32, 1/64, 1/128, 1/256], st[:2])
