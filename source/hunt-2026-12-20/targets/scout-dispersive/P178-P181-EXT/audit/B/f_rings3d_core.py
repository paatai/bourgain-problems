"""Class Cyl of f_rings3d.py with a height parameter H (used by i_rings_limit.py)."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
class Cyl:
    def __init__(s, h, H=1.0):
        s.M = int(round(1/h)); s.h = h = 1/s.M; s.K = int(round(H*s.M)); s.H = H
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
        b = np.zeros(s.n, complex); b[s.idx[-1]] += s.bw[0, s.idx[-1]]*np.exp(1j*phi(s.z)); b[s.idx[:, 0]] += s.bw[1, s.idx[:, 0]]; b[s.idx[:, -1]] += s.bw[2, s.idx[:, -1]]*np.exp(1j*phi(np.array([s.H])))[0]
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
        zz = np.concatenate([[0], s.z, [s.H]]); rr = np.concatenate([s.r, [1.0]])
        X = np.ones((M+1, K+2), complex); X[:M, 1:-1] = U; X[M, 1:-1] = g; X[:, -1] = np.exp(1j*phi(np.array([s.H])))[0]
        dr = np.diff(rr)[:, None]; dz = np.diff(zz)[None, :]; rc = 0.5*(rr[1:]+rr[:-1])[:, None]
        a1 = (X[1:, :-1]-X[:-1, :-1])/dr; a2 = (X[1:, 1:]-X[:-1, 1:])/dr; b1 = (X[:-1, 1:]-X[:-1, :-1])/dz; b2 = (X[1:, 1:]-X[1:, :-1])/dz
        g2 = 0.5*(np.abs(a1)**2+np.abs(a2)**2+np.abs(b1)**2+np.abs(b2)**2); ur = 0.5*(a1+a2); uz = 0.5*(b1+b2)
        m = np.abs(X); c1 = (m[1:, :-1]-m[:-1, :-1])/dr; c2 = (m[1:, 1:]-m[:-1, 1:])/dr; d1 = (m[:-1, 1:]-m[:-1, :-1])/dz; d2 = (m[1:, 1:]-m[1:, :-1])/dz
        gm = 0.5*(c1**2+c2**2+d1**2+d2**2); ze = np.clip(1-0.25*(m[1:, 1:]**2+m[1:, :-1]**2+m[:-1, 1:]**2+m[:-1, :-1]**2), 0, None)
        w = 2*np.pi*rc*dr*dz; V = ze**2/4/eps**2; e = 0.5*g2+V; zc = 0.5*(zz[1:]+zz[:-1])[None, :]; d = np.minimum(1-rc, np.minimum(zc, s.H-zc))
        J = np.abs(ur.real*uz.imag-ur.imag*uz.real); q = dict(E=np.sum(e*w), V=np.sum(V*w), M=np.sum(gm*w), J=np.sum(J*w))
        for al in (0.25, 0.5, 1.0): q['z%g' % al] = np.sum(ze**al*g2*w)
        q['p3'] = eps*np.sum((g2**1.5*w)[np.broadcast_to(d > eps, g2.shape)]); q['B'] = np.sum(e*w/np.log(2+d/eps)); q['rho'] = m.min()
        for A in (1, 4): q['L%d' % A] = np.sum((e*w)[np.broadcast_to(d < A*eps, g2.shape)])
        return q
