# Auditor A, extension, test 6.  N = 3, no symmetry: slab (R/Z)^2 x (0,1), Dirichlet data g at z = 0, trace 1 at z = 1; numerical minimizers.
# g = f/|f|, f = cos(2 pi x) - cos(2 pi x0) + i sin(2 pi y): four singular points per cell, at (+-x0,0), (+-x0,1/2), degrees +-1; minimal connection L = 4 x0 (x0 <= 1/4), and it lies IN the boundary.
# Questions: int|Ju| >= pi L for every eps (Theorem 2 (c));  Q <= C(1+K0) for all Q of Theorem 1 and for int e/log(2+d/eps) (Theorem B), K0 = int|grad w|^2;  (1.2): energy in {d < A eps} -> 0;  (3.2).
# Method: energy by finite differences, preconditioned nonlinear conjugate gradients (FFT in x,y, sine transform in z), exact line search (quartic polynomial); several starting maps at the coarsest level, then continuation in eps.
import numpy as np, time, sys, os
from scipy import fft as sf
t0 = time.time(); LIMIT = float(os.environ.get('LIMIT', 1080))

def setup(n, x0):
    h = 1.0/n; x = np.arange(n)*h; X, Y = np.meshgrid(x+0.37*h, x+0.41*h, indexing='ij')     # shift: no singular point on a node
    f = np.cos(2*np.pi*X)-np.cos(2*np.pi*x0)+1j*np.sin(2*np.pi*Y); g = f/np.abs(f)
    lx = (2-2*np.cos(2*np.pi*np.arange(n)/n))/h**2; lz = (2-2*np.cos(np.pi*np.arange(1, n)/n))/h**2
    lam = lx[:, None, None]+lx[None, :, None]+lz[None, None, :]
    return h, g, lam

def solve_lin(rhs, lam):
    a = sf.dst(rhs.real, type=1, axis=2)+1j*sf.dst(rhs.imag, type=1, axis=2); a = sf.fft2(a, axes=(0, 1), overwrite_x=True); a /= lam
    a = sf.ifft2(a, axes=(0, 1), overwrite_x=True); return sf.idst(a.real, type=1, axis=2)+1j*sf.idst(a.imag, type=1, axis=2)

def lapl(v, h):     # -Laplace on interior nodes, v on all nodes
    c = v[:, :, 1:-1]
    return (6*c-np.roll(c, 1, 0)-np.roll(c, -1, 0)-np.roll(c, 1, 1)-np.roll(c, -1, 1)-v[:, :, 2:]-v[:, :, :-2])/h**2

def energy(v, h, eps):
    k = 0.5*((np.abs(np.roll(v, -1, 0)-v)**2+np.abs(np.roll(v, -1, 1)-v)**2)[:, :, 1:-1].sum()+(np.abs(v[:, :, 1:]-v[:, :, :-1])**2).sum())*h
    return k+((1-np.abs(v[:, :, 1:-1])**2)**2).sum()*h**3/(4*eps**2)

def harm(g, h, lam):
    v = np.zeros(g.shape+(g.shape[0]+1,), complex); v[:, :, 0] = g; v[:, :, -1] = 1
    v[:, :, 1:-1] = solve_lin(-lapl(v, h), lam); return v

def minimize(v, h, eps, lam, maxit, tol=2e-7):
    P = lam+1.0/eps**2; d = None; e = energy(v, h, eps); hist = [e]
    for it in range(maxit):
        c = v[:, :, 1:-1]; G = lapl(v, h)-c*(1-np.abs(c)**2)/eps**2; z = solve_lin(G, P); gz = (np.conj(G)*z).real.sum()
        if d is None: d = -z
        else:
            beta = max(0.0, (gz-(np.conj(Gold)*z).real.sum())/gzold); d = -z+beta*d
            if (np.conj(G)*d).real.sum() >= 0: d = -z
        Gold = G; gzold = gz
        dd = np.zeros_like(v); dd[:, :, 1:-1] = d; Ld = lapl(dd, h)
        s = 1-np.abs(c)**2; p = (np.conj(c)*d).real; q = np.abs(d)**2      # 1-|c+td|^2 = s - 2tp - t^2 q
        a1 = (np.conj(G)*d).real.sum(); a2 = 0.5*(np.conj(d)*Ld).real.sum()+((4*p*p-2*s*q)).sum()/(4*eps**2); a3 = (4*p*q).sum()/(4*eps**2); a4 = (q*q).sum()/(4*eps**2)
        r = np.roots([4*a4, 3*a3, 2*a2, a1]); r = r[np.abs(r.imag) < 1e-9*(1+np.abs(r))].real; val = a1*r+a2*r**2+a3*r**3+a4*r**4; t = r[np.argmin(val)]
        v[:, :, 1:-1] += t*d; e += val.min()*h**3; hist.append(e)
        if it > 30 and hist[-20]-hist[-1] < tol*abs(e)*20: break
        if time.time()-t0 > LIMIT: break
    return v, energy(v, h, eps), it+1

def refine(v, n2, g2):
    n = v.shape[0]; from scipy.ndimage import map_coordinates as mc
    w = np.concatenate([v, v[:1]], 0); w = np.concatenate([w, w[:, :1]], 1)
    X, Y, Z = np.meshgrid(((np.arange(n2)+0.37)/n2*n-0.37) % n, ((np.arange(n2)+0.41)/n2*n-0.41) % n, np.arange(n2+1)/n2*n, indexing='ij'); c = np.stack([X.ravel(), Y.ravel(), Z.ravel()])
    o = (mc(w.real, c, order=1)+1j*mc(w.imag, c, order=1)).reshape(X.shape); o[:, :, 0] = g2; o[:, :, -1] = 1; return o

def measure(v, h, eps):
    n = v.shape[0]; Q = dict(V=0., M=0., J=0., B=0.); W = np.zeros(4); S = np.zeros(4); L = np.zeros(3); E = 0.
    w = np.concatenate([v, v[:1]], 0); w = np.concatenate([w, w[:, :1]], 1); R2 = np.abs(w)**2; R = np.abs(w)
    def av(a, ax): return 0.5*(np.take(a, range(1, a.shape[ax]), ax)+np.take(a, range(a.shape[ax]-1), ax))
    def grad(a, k):
        s = a[:, :, k:k+2]; dx = av(av(np.diff(s, axis=0), 1), 2)/h; dy = av(av(np.diff(s, axis=1), 0), 2)/h; dz = av(av(np.diff(s, axis=2), 0), 1)/h; return dx, dy, dz
    for k in range(n):
        ux, uy, uz = grad(w, k); rx, ry, rz = grad(R, k); z = 1-av(av(av(R2[:, :, k:k+2], 0), 1), 2); z = np.maximum(z, 0)
        g2 = np.abs(ux)**2+np.abs(uy)**2+np.abs(uz)**2; j = lambda a, b: (np.conj(a)*b).imag
        Ju = np.sqrt(j(ux, uy)**2+j(uy, uz)**2+j(uz, ux)**2); zc = (k+0.5)*h; d = min(zc, 1-zc); A = h**3
        e = g2/2+z**2/(4*eps**2); E += e.sum()*A; Q['V'] += (z**2).sum()*A/(4*eps**2); Q['M'] += (rx**2+ry**2+rz**2).sum()*A; Q['J'] += Ju.sum()*A; Q['B'] += e.sum()*A/np.log(2+d/eps)
        W += [(z**al*g2).sum()*A for al in (0.1, 0.25, 0.5, 1.0)]
        if d > eps: S += [eps**(p-2)*(g2**(p/2)).sum()*A for p in (2.1, 2.5, 3.0, 4.0)]
        L += [e.sum()*A*(d < a*eps) for a in (1, 2, 4)]
    return E, Q, W, S, L

x0 = float(sys.argv[1]); levels = [(0.16, 24), (0.08, 40), (0.04, 80), (0.02, 144)]
v = None; Lc = 4*x0
for eps, n in levels:
    h, g, lam = setup(n, x0)
    w = harm(g, h, lam); K0 = 2*(energy(w, h, 1e9))
    if v is None:
        best = None; rng = np.random.default_rng(1); dist = np.minimum(np.arange(n+1), n-np.arange(n+1))*h
        for s in range(4):
            if s == 0: u = w.copy()
            else:
                a = 0.25*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random()); kap = np.minimum(1/8, eps/np.maximum(dist, 1e-9))[None, None, :]
                y = w-a; m = np.abs(y); e1 = y/np.maximum(m, 1e-12); b = (np.conj(a)*e1).real; t = -b+np.sqrt(b*b+1-abs(a)**2); u = np.minimum(1, m/kap)*(a+t*e1); u[:, :, 0] = g; u[:, :, -1] = 1
            u, e, it = minimize(u, h, eps, lam, 400)
            if best is None or e < best[1]: best = (u, e, it)
        v, e, it = best
    else:
        v = refine(v, n, g); v, e, it = minimize(v, h, eps, lam, 400)
    E, Q, W, S, L = measure(v, h, eps)
    print(f"x0 {x0} eps {eps:5.3f} n {n} it {it} K0 {K0:6.3f} E {e:7.3f} ({E:7.3f} by cells) | int|Ju|/(pi L) {Q['J']/(np.pi*Lc):6.4f} int V/(pi L/2) {Q['V']/(np.pi*Lc/2):6.4f} int|grad|u||^2/L {Q['M']/Lc:6.3f}"
          f" | divided by K0: V {Q['V']/K0:5.3f} M {Q['M']/K0:5.3f} J {Q['J']/K0:5.3f} TheoremB {Q['B']/K0:5.3f} zeta^al (.1,.25,.5,1) "+" ".join(f"{a/K0:5.3f}" for a in W)+" p (2.1,2.5,3,4) "+" ".join(f"{a/K0:5.3f}" for a in S)
          + f" | (3.2) {Q['M']/(1.5*W[3]):5.3f} {Q['J']/W[2]:5.3f} (<= 1) | energy in d < A eps, A = 1,2,4: "+" ".join(f"{a:6.3f}" for a in L)+f" t {time.time()-t0:5.0f}", flush=True)
    if time.time()-t0 > LIMIT: sys.exit("time limit")
