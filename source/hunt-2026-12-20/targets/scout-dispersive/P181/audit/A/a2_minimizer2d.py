# Auditor A, test 2. Two-dimensional analogue: strip (x periodic, 0<z<1), Dirichlet data g(x) in S^1 at z=0, 1 at z=1.
# Numerical minimisers of E_eps (L-BFGS from several starting maps).  Checks:
#  (a) Step 1: T(h) = int_{z=h} (|u_x|^2 - |u_z|^2)/2 + V is constant in h (flat boundary) - equipartition of the two halves;
#  (b) size of int V, int e/log(2+d/eps) relative to K0 = int |grad w|^2 (w = harmonic extension) for many data g,
#      in particular data with many vortices at small height, dense dipoles and g = e^{iNx}.
import numpy as np, sys, time
from scipy.optimize import minimize
from scipy.fft import rfft
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
L, H, nz = 2.0, 1.0, 128
dx = H/nz; nx = int(round(L/dx)); x = np.arange(nx)*dx; z = np.arange(nz+1)*dx

def harm(gb, gt):
    """discrete harmonic extension (5-point), periodic in x"""
    kx = np.fft.fftfreq(nx)*2*np.pi
    lam = 2-2*np.cos(kx)
    q = np.arccosh(1+lam/2)
    G0 = np.fft.fft(gb); G1 = np.fft.fft(gt)
    W = np.zeros((nx, nz+1), complex)
    j = np.arange(nz+1)[None, :]
    qq = q[:, None]
    with np.errstate(divide='ignore', invalid='ignore', over='ignore'):
        a = np.where(qq > 1e-12, np.exp(-qq*j)*(1-np.exp(-2*qq*(nz-j)))/(1-np.exp(-2*qq*nz)), 1-j/nz)
        b = np.where(qq > 1e-12, np.exp(-qq*(nz-j))*(1-np.exp(-2*qq*j))/(1-np.exp(-2*qq*nz)), j/nz)
    return np.fft.ifft(G0[:, None]*a+G1[:, None]*b, axis=0)

def energy_grad(v, gb, gt, eps):
    u = np.empty((nx, nz+1), complex)
    u[:, 0] = gb; u[:, -1] = gt
    u[:, 1:-1] = (v[:v.size//2]+1j*v[v.size//2:]).reshape(nx, nz-1)
    dxu = np.roll(u, -1, 0)-u
    dzu = u[:, 1:]-u[:, :-1]
    p = 1-np.abs(u)**2
    E = 0.5*(np.abs(dxu[:, 1:-1])**2).sum()+0.5*(np.abs(dzu)**2).sum()+dx*dx*(p[:, 1:-1]**2).sum()/(4*eps**2)
    g = (np.roll(dxu, 1, 0)-dxu)[:, 1:-1]+dzu[:, :-1]-dzu[:, 1:]-dx*dx*(p*u)[:, 1:-1]/eps**2
    return E, np.concatenate([g.real.ravel(), g.imag.ravel()])

def solve(gb, gt, eps, starts, maxit=1500):
    best = None
    for u0 in starts:
        v0 = u0[:, 1:-1]
        r = minimize(energy_grad, np.concatenate([v0.real.ravel(), v0.imag.ravel()]), args=(gb, gt, eps), jac=True,
                     method='L-BFGS-B', options=dict(maxiter=maxit, maxcor=20, ftol=1e-13, gtol=1e-6))
        if best is None or r.fun < best[0]:
            u = np.empty((nx, nz+1), complex); u[:, 0] = gb; u[:, -1] = gt
            u[:, 1:-1] = (r.x[:r.x.size//2]+1j*r.x[r.x.size//2:]).reshape(nx, nz-1)
            best = (r.fun, u)
    return best

def winding(x0, r):
    """phase 0 -> 2 pi concentrated near x0 on scale r (periodic, smooth): 2*atan-type"""
    t = np.pi*(x-x0)/L
    s = np.pi*r/L
    # e^{i psi} = (sin t + i s cos t)/(sin t - i s cos t) up to a constant: degree one rational map of the circle
    return (np.sin(t)+1j*s*np.cos(t))/(np.sin(t)-1j*s*np.cos(t))

def report(name, gb, eps):
    gt = np.ones(nx, complex)
    w = harm(gb, gt)
    dxw = np.roll(w, -1, 0)-w; dzw = w[:, 1:]-w[:, :-1]
    K0 = (np.abs(dxw[:, 1:-1])**2).sum()+(np.abs(dzw)**2).sum()+0.5*(np.abs(dxw[:, 0])**2).sum()
    d = np.minimum(z, H-z)[None, :]*np.ones((nx, 1))
    starts = [w]
    for _ in range(3):
        a = 0.25*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        kap = np.minimum(1/8, eps/np.maximum(d, 1e-9))
        y = w-a; m = np.abs(y); e = y/np.maximum(m, 1e-12)
        # exit point of the ray from a in direction e
        b = (np.conj(a)*e).real; t = -b+np.sqrt(b*b+1-abs(a)**2)
        starts.append(np.minimum(1, m/kap)*(a+t*e))
    E, u = solve(gb, gt, eps, starts)
    dxu = (np.roll(u, -1, 0)-u)/dx; dzu = (u[:, 1:]-u[:, :-1])/dx
    ex = 0.5*np.abs(dxu)**2                                     # at (i+1/2,j)
    ez = 0.5*np.abs(dzu)**2                                     # at (i,j+1/2)
    V = (1-np.abs(u)**2)**2/(4*eps**2)
    # stress on lines z = (j+1/2) dx: average ex and V of the two neighbouring rows
    T = ((0.5*(ex[:, 1:]+ex[:, :-1])+0.5*(V[:, 1:]+V[:, :-1])-ez).sum(0))*dx
    Tabs = ((0.5*(ex[:, 1:]+ex[:, :-1])+0.5*(V[:, 1:]+V[:, :-1])+ez).sum(0))*dx     # X'(h)
    row = 0.5*(ex[:, 1:]+ex[:, :-1]+V[:, 1:]+V[:, :-1])+ez
    zm = (np.arange(nz)+0.5)*dx; dm = np.minimum(zm, H-zm)
    Bw = (row/np.log(2+dm/eps)).sum()*dx*dx
    pot = V[:, 1:-1].sum()*dx*dx
    # vortices: winding on plaquettes
    ph = np.angle(u); w1 = lambda t: (t+np.pi) % (2*np.pi)-np.pi
    dph = w1(np.roll(ph, -1, 0)-ph); dpz = w1(ph[:, 1:]-ph[:, :-1])
    vort = np.rint((dph[:, :-1]+np.roll(dpz, -1, 0)-dph[:, 1:]-dpz)/(2*np.pi)).astype(int)
    hts = np.sort(np.concatenate([np.repeat(zm[None, :], nx, 0)[vort != 0]])) if (vort != 0).any() else np.array([])
    q = nz//10
    print(f"{name:34s} eps {eps:6.4f} K0 {K0:8.3f} E {E:9.3f} intV {pot:8.3f} V/K0 {pot/K0:6.3f} B/K0 {Bw/K0:6.3f} #vort {len(hts):3d}"
          f" heights/eps {np.round(hts[:4]/eps,1)}  T(h): min {T[q:-q].min():8.3f} max {T[q:-q].max():8.3f}  X'(h): {Tabs[q:-q].min():8.3f} {Tabs[q:-q].max():8.3f}", flush=True)
    return pot/K0, Bw/K0

t0 = time.time()
res = []
eps = 0.03
report("one winding r=0.1", winding(1.0, 0.1), eps)
report("one winding r=0.03", winding(1.0, 0.03), eps)
report("dipole of windings r=.1, dist .5", winding(0.75, 0.1)*np.conj(winding(1.25, 0.1)), eps)
for N in (4, 8, 16):
    res.append(report(f"g = exp(i {N} pi x)", np.exp(1j*N*np.pi*x), eps))
for N in (4, 8, 12):
    pos = (np.arange(N)+0.5)*L/N
    g = np.prod([winding(p, 0.06) for p in pos], axis=0); res.append(report(f"{N} windings r=.06, same sign", g, eps))
    g = np.prod([winding(p, 0.06) if i % 2 else np.conj(winding(p, 0.06)) for i, p in enumerate(pos)], axis=0)
    res.append(report(f"{N} windings r=.06, alternating", g, eps))
for k in range(14):
    M = rng.integers(2, 14)
    g = np.ones(nx, complex)
    for _ in range(M):
        r = np.exp(rng.uniform(np.log(0.02), np.log(0.4)))
        f = winding(rng.uniform(0, L), r)
        g = g*(f if rng.random() < 0.5 else np.conj(f))
    res.append(report(f"random {k}, {M} windings", g, eps))
    if time.time()-t0 > 900: break
res = np.array(res)
print("max V/K0", res[:, 0].max(), " max B/K0", res[:, 1].max(), " time", time.time()-t0)
