"""Minimizers of E_eps on the unit disc, polar grid, Dirichlet data g (complex array). Preconditioned nonlinear CG,
exact line search (the energy along a line is a quartic polynomial). Written for the audit, independent of the constructor's scripts."""
import numpy as np
class Disc:
    def __init__(s, eps, nper=4):
        s.eps = eps; s.M = int(np.ceil(nper/eps)); s.h = 1.0/s.M
        s.L = int(2**np.ceil(np.log2(2*np.pi*nper/eps*0.8))); s.dt = 2*np.pi/s.L
        s.r = (np.arange(s.M)+0.5)*s.h; s.th = np.arange(s.L)*s.dt
        s.rp = (np.arange(s.M)+1.0)*s.h           # r at k+1/2, last one = boundary
        s.w = s.r[:, None]*s.h*s.dt
        m = np.fft.fftfreq(s.L, 1.0/s.L); s.lam = (2-2*np.cos(m*s.dt))/s.dt**2
        # tridiagonal operator of -Lap_h + sig for each angular mode
        s.sig = 0.6/eps**2
        up = s.rp/s.h**2/s.r; lo = np.concatenate([[0.0], s.rp[:-1]])/s.h**2/s.r
        up2 = up.copy(); up2[-1] = 2*up[-1]       # half cell to the boundary
        s.up, s.lo, s.diag = up, lo, up2+lo
        d = s.diag[:, None] + s.lam[None, :]/s.r[:, None]**2 + s.sig
        s.cp = np.zeros((s.M, s.L)); s.den = np.zeros((s.M, s.L)); s.den[0] = d[0]
        for k in range(s.M):
            if k > 0: s.den[k] = d[k] - lo[k]*s.cp[k-1]
            s.cp[k] = up[k]/s.den[k]
    def solve(s, R):
        F = np.fft.fft(R, axis=1); y = np.empty_like(F); y[0] = F[0]/s.den[0]
        for k in range(1, s.M): y[k] = (F[k]+s.lo[k]*y[k-1])/s.den[k]
        for k in range(s.M-2, -1, -1): y[k] += s.cp[k]*y[k+1]
        return np.fft.ifft(y, axis=1)
    def mlap(s, u, g):      # -Lap_h u with boundary value g
        A = s.diag[:, None]*u
        A[1:] -= s.lo[1:, None]*u[:-1]; A[:-1] -= s.up[:-1, None]*u[1:]; A[-1] -= 2*s.up[-1]*g
        A += (2*u-np.roll(u, 1, 1)-np.roll(u, -1, 1))/(s.r[:, None]*s.dt)**2
        return A
    def kin(s, u, g):
        a = np.sum(np.abs(u[1:]-u[:-1])**2*s.rp[:-1, None])/s.h*s.dt + 2*np.sum(np.abs(g-u[-1])**2)/s.h*s.dt
        b = np.sum(np.abs(np.roll(u, -1, 1)-u)**2/s.r[:, None])*s.h/s.dt
        return 0.5*(a+b)
    def energy(s, u, g): return s.kin(u, g)+np.sum((1-np.abs(u)**2)**2*s.w)/(4*s.eps**2)
    def minimize(s, g, u, tol=1e-6, itmax=4000):
        ip = lambda a, b: np.sum((a.real*b.real+a.imag*b.imag)*s.w)
        A = s.mlap(u, g); p = None; e2 = s.eps**2; zero = np.zeros_like(g)
        for it in range(itmax):
            R = A-(1-np.abs(u)**2)*u/e2; z = s.solve(-R); rz = -ip(R, z)
            if rz < tol**2: break
            if p is None or it % 60 == 0: p = z
            else:
                be = max(0.0, (rz-(-ip(Rold, z)))/rzold); p = z+be*p
                if ip(R, p) > 0: p = z
            Rold, rzold = R, rz
            Ap = s.mlap(p, zero)
            K1 = ip(A, p); K2 = 0.5*ip(Ap, p)
            a = 1-np.abs(u)**2; b = (u*np.conj(p)).real; c = np.abs(p)**2; W = s.w/(4*e2)
            c1 = K1-4*np.sum(a*b*W); c2 = K2+np.sum((4*b*b-2*a*c)*W); c3 = 4*np.sum(b*c*W); c4 = np.sum(c*c*W)
            ro = np.roots([4*c4, 3*c3, 2*c2, c1]); ro = ro[np.abs(ro.imag) < 1e-9*(1+np.abs(ro.real))].real
            val = c1*ro+c2*ro**2+c3*ro**3+c4*ro**4
            pos = ro[(ro > 0)]; t = pos.min() if len(pos) else ro[np.argmin(val)]
            u = u+t*p; A = A+t*Ap
        return u, it, np.sqrt(max(rz, 0))
    def harmonic(s, g):
        G = np.fft.fft(g); m = np.abs(np.fft.fftfreq(s.L, 1.0/s.L))
        return np.fft.ifft(G[None, :]*s.r[:, None]**m[None, :], axis=1)
    def norm2(s, g):
        G = np.fft.fft(g)/s.L; m = np.abs(np.fft.fftfreq(s.L, 1.0/s.L)); return 2*np.pi*np.sum(m*np.abs(G)**2)
    def quantities(s, u, g, als=(0.25, 0.5, 1.0), ps=(2.5, 4.0), As=(1, 2, 4, 8)):
        eps = s.eps; U = np.vstack([u, g[None, :]]); rr = np.concatenate([s.r, [1.0]])
        dr = np.diff(rr); rc = 0.5*(rr[1:]+rr[:-1]); Un = np.roll(U, -1, 1)
        ur = 0.5*((U[1:]-U[:-1])+(Un[1:]-Un[:-1]))/dr[:, None]
        ut = 0.5*((Un[1:]-U[1:])+(Un[:-1]-U[:-1]))/s.dt/rc[:, None]
        # squares averaged over the two edges (consistent with the discrete energy)
        g2 = 0.5*(np.abs(U[1:]-U[:-1])**2+np.abs(Un[1:]-Un[:-1])**2)/dr[:, None]**2 + 0.5*(np.abs(Un[1:]-U[1:])**2/rr[1:, None]**2+np.abs(Un[:-1]-U[:-1])**2/rr[:-1, None]**2)/s.dt**2
        m = np.abs(U); mn = np.abs(Un)
        gm2 = 0.5*((m[1:]-m[:-1])**2+(mn[1:]-mn[:-1])**2)/dr[:, None]**2 + 0.5*((mn[1:]-m[1:])**2/rr[1:, None]**2+(mn[:-1]-m[:-1])**2/rr[:-1, None]**2)/s.dt**2
        ze = np.clip(1-0.25*(m[1:]**2+m[:-1]**2+mn[1:]**2+mn[:-1]**2), 0, None)
        w = (rc*dr*s.dt)[:, None]; Vv = ze**2/(4*eps**2); e = 0.5*g2+Vv; d = 1-rc
        J = np.abs(ur.real*ut.imag-ur.imag*ut.real)
        out = dict(E=np.sum(e*w), V=np.sum(Vv*w), M=np.sum(gm2*w), J=np.sum(J*w))
        for al in als: out['z%g' % al] = np.sum(ze**al*g2*w)
        for p in ps: out['p%g' % p] = eps**(p-2)*np.sum((g2**(p/2)*w)[d > eps])
        out['B'] = np.sum(e*w/np.log(2+d/eps)[:, None])
        for A in As: out['L%g' % A] = np.sum((e*w)[d < A*eps])
        out['E78'] = np.sum((e*w)[rc < 7/8]); out['n2'] = s.norm2(g)
        return out
    def best(s, g, tries=3, seed=0, tol=1e-6):
        rng = np.random.default_rng(seed); W = s.harmonic(g); best = None
        for k in range(tries):
            a = 0 if k == 0 else 0.25*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
            z = W-a; ph = z*(1-np.conj(a)*W); ph = ph/np.maximum(np.abs(ph), 1e-12)
            u0 = np.minimum(1, np.abs(z)/0.3)*ph
            u0 = u0+0.02*(rng.normal(size=u0.shape)+1j*rng.normal(size=u0.shape))*np.minimum(1, (1-s.r)[:, None]/s.eps)
            u, it, res = s.minimize(g, u0, tol)
            E = s.energy(u, g)
            if best is None or E < best[1]: best = (u, E, it, res)
        return best
if __name__ == "__main__":
    import time
    for eps in (0.1, 0.05):
        D = Disc(eps); t0 = time.time(); g = np.exp(1j*D.th); u, E, it, res = D.best(g, 2)
        q = D.quantities(u, g); print(eps, D.M, D.L, 'E', E, 'it', it, 'res', res, 'time', round(time.time()-t0, 1)); print({k: round(float(v), 4) for k, v in q.items()})
