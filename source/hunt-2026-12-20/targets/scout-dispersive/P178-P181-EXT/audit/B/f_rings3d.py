"""N = 3, axisymmetric maps u(r,z) (no angular dependence) on the solid cylinder {r<1, 0<z<1}: vortex rings.
Data 1 on top and bottom, exp(i phi(z)) on r = 1, phi rising by 2 pi m over the width dl around z = 1/2 (smooth data, so L_G(g) = 0,
T(g) = 0). For moderate eps minimizers have m rings, for eps -> 0 none. Tests: Theorem 1 uniformly in dl, m, eps; ratios of Theorem 2 (b); (d).
Global minimizer = the lower of the results from two starts (with and without rings)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, time
T0 = time.time()
def step(z, dl):
    x = np.clip((z-0.5)/dl+0.5, 0, 1); return x*x*x*(10-15*x+6*x*x)
class Cyl:
    def __init__(s, h):
        s.M = int(round(1/h)); s.h = h = 1/s.M; s.K = s.M
        M, K = s.M, s.K; s.r = (np.arange(M)+0.5)*h; s.z = (np.arange(K)+0.5)*h
        idx = np.arange(M*K).reshape(M, K); s.n = M*K; I = []; J = []; W = []
        rp = (np.arange(M-1)+1)*h
        I.append(idx[:-1].ravel()); J.append(idx[1:].ravel()); W.append(np.repeat(rp, K))
        I.append(idx[:, :-1].ravel()); J.append(idx[:, 1:].ravel()); W.append(np.repeat(s.r, K-1))
        I, J, W = map(np.concatenate, (I, J, W)); s.I, s.J, s.W = I, J, W*2*np.pi
        s.mass = np.repeat(s.r, K)*h*h*2*np.pi
        D = sp.csr_matrix((np.concatenate([np.ones(len(I)), -np.ones(len(I))]), (np.tile(np.arange(len(I)), 2), np.concatenate([I, J]))), shape=(len(I), s.n)); s.D = D
        s.bw = np.zeros((3, s.n)); s.bw[0, idx[-1]] = 2*1.0*2*np.pi; s.bw[1, idx[:, 0]] = 2*s.r*2*np.pi; s.bw[2, idx[:, -1]] = 2*s.r*2*np.pi
        s.A = (D.T @ sp.diags(s.W) @ D + sp.diags(s.bw.sum(0))).tocsc(); s.idx = idx
    def set(s, eps):
        s.eps = eps; s.lu = sla.splu((s.A+sp.diags(0.6/eps**2*s.mass)).tocsc())
    def bdry(s, phi): # boundary contribution vector for data exp(i phi(z)) on r=1 and 1 on z=0,1
        b = np.zeros(s.n, complex); b[s.idx[-1]] += s.bw[0, s.idx[-1]]*np.exp(1j*phi(s.z)); b[s.idx[:, 0]] += s.bw[1, s.idx[:, 0]]; b[s.idx[:, -1]] += s.bw[2, s.idx[:, -1]]*np.exp(1j*phi(np.array([1.0])))[0]
        return b
    def solve(s, R): return s.lu.solve(R.real)+1j*s.lu.solve(R.imag)
    def minimize(s, b, u, tol=1e-5, itmax=3000):
        ip = lambda a, c: np.sum(a.real*c.real+a.imag*c.imag); e2 = s.eps**2; Au = s.A@u-b; p = None; W = s.mass/(4*e2)
        for it in range(itmax):
            R = Au-s.mass*(1-np.abs(u)**2)*u/e2; z = s.solve(-R); rz = -ip(R, z)
            if rz < tol**2: break
            if p is None or it % 60 == 0: p = z
            else:
                p = z+max(0.0, (rz+ip(Ro, z))/rzo)*p
                if ip(R, p) > 0: p = z
            Ro, rzo = R, rz; Ap = s.A@p; a = 1-np.abs(u)**2; B = (u*np.conj(p)).real; c = np.abs(p)**2
            c1 = ip(Au, p)-4*np.sum(a*B*W); c2 = 0.5*ip(Ap, p)+np.sum((4*B*B-2*a*c)*W); c3 = 4*np.sum(B*c*W); c4 = np.sum(c*c*W)
            ro = np.roots([4*c4, 3*c3, 2*c2, c1]); ro = ro[np.abs(ro.imag) < 1e-9*(1+np.abs(ro.real))].real; pos = ro[ro > 0]; t = pos.min()
            u = u+t*p; Au = Au+t*Ap
        return u, it
    def quant(s, u, phi):
        M, K, h, eps = s.M, s.K, s.h, s.eps; U = u.reshape(M, K); g = np.exp(1j*phi(s.z))
        # extended node array: columns z = 0, z_j, 1 ; last row r = 1
        zz = np.concatenate([[0], s.z, [1]]); rr = np.concatenate([s.r, [1.0]])
        X = np.ones((M+1, K+2), complex); X[:M, 1:-1] = U; X[M, 1:-1] = g; X[:, -1] = np.exp(1j*phi(np.array([1.0])))[0]
        dr = np.diff(rr)[:, None]; dz = np.diff(zz)[None, :]; rc = 0.5*(rr[1:]+rr[:-1])[:, None]
        a1 = (X[1:, :-1]-X[:-1, :-1])/dr; a2 = (X[1:, 1:]-X[:-1, 1:])/dr; b1 = (X[:-1, 1:]-X[:-1, :-1])/dz; b2 = (X[1:, 1:]-X[1:, :-1])/dz
        g2 = 0.5*(np.abs(a1)**2+np.abs(a2)**2+np.abs(b1)**2+np.abs(b2)**2); ur = 0.5*(a1+a2); uz = 0.5*(b1+b2)
        m = np.abs(X); c1 = (m[1:, :-1]-m[:-1, :-1])/dr; c2 = (m[1:, 1:]-m[:-1, 1:])/dr; d1 = (m[:-1, 1:]-m[:-1, :-1])/dz; d2 = (m[1:, 1:]-m[1:, :-1])/dz
        gm = 0.5*(c1**2+c2**2+d1**2+d2**2); ze = np.clip(1-0.25*(m[1:, 1:]**2+m[1:, :-1]**2+m[:-1, 1:]**2+m[:-1, :-1]**2), 0, None)
        w = 2*np.pi*rc*dr*dz; V = ze**2/4/eps**2; e = 0.5*g2+V; zc = 0.5*(zz[1:]+zz[:-1])[None, :]; d = np.minimum(1-rc, np.minimum(zc, 1-zc))
        J = np.abs(ur.real*uz.imag-ur.imag*uz.real); q = dict(E=np.sum(e*w), V=np.sum(V*w), M=np.sum(gm*w), J=np.sum(J*w))
        for al in (0.25, 0.5, 1.0): q['z%g' % al] = np.sum(ze**al*g2*w)
        q['p3'] = eps*np.sum((g2**1.5*w)[np.broadcast_to(d > eps, g2.shape)]); q['B'] = np.sum(e*w/np.log(2+d/eps)); q['rho'] = m.min()
        for A in (1, 4): q['L%d' % A] = np.sum((e*w)[np.broadcast_to(d < A*eps, g2.shape)])
        return q
C = Cyl(1/200)
print("cylinder grid", C.M, "x", C.K, " columns: |g|^2, E, k, min|u|, then V M J z^.25 z^.5 z^1 p3 B each divided by (1+|g|^2); ratios V/M, z^.5/V; layer energies d<eps, d<4eps")
mx = {}
for m, dl in ((1, 0.6), (1, 0.4), (1, 0.25), (1, 0.12), (2, 0.6), (3, 0.6), (4, 0.8)):
    phi = lambda z: 2*np.pi*m*step(z, dl); b = C.bdry(phi); g = np.exp(1j*phi(C.z))
    lu0 = sla.splu(C.A); w0 = lu0.solve(b.real)+1j*lu0.solve(b.imag); E0 = 0
    # |g|^2 = int|grad w|^2 of the harmonic extension
    for eps in (0.08, 0.04, 0.02):
        if time.time()-T0 > 1000: break
        C.set(eps); q0 = C.quant(w0, phi); n2 = 2*(q0['E']-q0['V'])
        bp = np.zeros(C.n); bp[C.idx[-1]] += C.bw[0, C.idx[-1]]*phi(C.z); bp[C.idx[:, -1]] += C.bw[2, C.idx[:, -1]]*2*np.pi*m
        res = []
        ph = lu0.solve(bp); res.append(('no ring start', *C.minimize(b, np.exp(1j*ph))))
        rng = np.random.default_rng(3); a = 0.1*np.exp(0.7j); zt = w0-a; res.append(('harmonic start', *C.minimize(b, np.minimum(1, np.abs(zt)/0.3)*zt/np.abs(zt)+0.02*(rng.normal(size=C.n)+1j*rng.normal(size=C.n)))))
        qs = [(C.quant(u, phi), nm, it) for nm, u, it in res]; q, nm, it = min(qs, key=lambda t: t[0]['E']); R = 1+n2
        ks = ['V', 'M', 'J', 'z0.25', 'z0.5', 'z1', 'p3', 'B']
        print(f"m={m} dl={dl:4.2f} eps={eps:5.3f} {n2:7.2f} {q['E']:7.2f} {np.log(1/eps):5.2f} {q['rho']:5.3f} | "+" ".join(f"{q[x]/R:6.3f}" for x in ks)+f" | {q['V']/q['M']:6.3f} {q['z0.5']/q['V']:7.3f} | {q['L1']:6.3f} {q['L4']:6.3f} [{nm}, E of the two starts {qs[0][0]['E']:.2f} {qs[1][0]['E']:.2f}]", flush=True)
        for x in ks: mx[x] = max(mx.get(x, 0), q[x]/R)
print("maxima of Q/(1+|g|^2):", {k: round(v, 3) for k, v in mx.items()}, " time", round(time.time()-T0))
