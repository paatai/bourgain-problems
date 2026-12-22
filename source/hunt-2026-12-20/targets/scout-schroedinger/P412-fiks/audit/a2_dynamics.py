# AUDIT (independent code): time evolution of two almost Mathieu particles by a Chebyshev expansion.
# ORIGINAL form: (H psi)(n,m) = sum of the 4 neighbours + [2 lam cos 2pi(n om+th1) + 2 lam cos 2pi(m om+th2) + u 1_{n=m}] psi(n,m).
# The lattice is a strip {|n| <= L, |m-n| <= R}.  The cut in m-n (R >= 1) keeps the conservation law exact, the cut in n breaks it only
# at the two ends, which the wave packet does not reach (column "ends").  So the conserved sum tests the code, and the mass near the
# edge of the strip (column "edge") tests the truncation.
# phi_k = T_k(H/a) delta_(0,0) is real, and psi_t = sum_k c_k(t) phi_k with c_k = (2-delta_k0) (-i)^k J_k(a t).
# We store the diagonals phi_k(n,n) for all k; this gives psi_t(n,n) for all t <= T to machine precision.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, sys, time
from scipy.special import jv

def cheb_diag(lam, u, dth, L, R, Tmax, th1=0.1234, om=(np.sqrt(5)-1)/2, keep_t=()):
    n = np.arange(-L, L+1); r = np.arange(-R, R+1); Nn = len(n); Nr = len(r)
    th2 = th1 + dth
    V = 2*lam*np.cos(2*np.pi*(n[:, None]*om+th1)) + 2*lam*np.cos(2*np.pi*((n[:, None]+r[None, :])*om+th2))
    V[:, R] += u
    a = 4 + 4*abs(lam) + abs(u) + 0.01
    K = int(a*Tmax + 12*(a*Tmax)**(1/3) + 60)
    pad = lambda: np.zeros((Nn+2, Nr+2))
    def H(x, y):             # y[1:-1,1:-1] = H x, arrays are padded with zeros
        c = x[1:-1, 1:-1]
        y[1:-1, 1:-1] = V*c + x[2:, :-2] + x[:-2, 2:] + x[1:-1, 2:] + x[1:-1, :-2]
    p0 = pad(); p1 = pad(); p2 = pad()
    p0[1+L, 1+R] = 1.0
    H(p0, p1); p1 /= a
    D = np.zeros((K+1, Nn)); D[0] = p0[1:-1, 1+R]; D[1] = p1[1:-1, 1+R]
    ks = np.arange(K+1)
    keep = [np.zeros((Nn, Nr), complex) for _ in keep_t]
    ck = [((2-(ks == 0))*((-1j)**(ks % 4))*jv(ks, a*t)) for t in keep_t]
    for s in range(len(keep_t)):
        keep[s] += ck[s][0]*p0[1:-1, 1:-1] + ck[s][1]*p1[1:-1, 1:-1]
    for k in range(2, K+1):
        H(p1, p2); p2 *= 2/a; p2 -= p0
        D[k] = p2[1:-1, 1+R]
        for s in range(len(keep_t)):
            if abs(ck[s][k]) > 1e-17: keep[s] += ck[s][k]*p2[1:-1, 1:-1]
        p0, p1, p2 = p1, p2, p0
    return n, r, a, D, keep

def diag_at(D, a, ts):
    K = D.shape[0]-1; ks = np.arange(K+1)
    out = np.zeros((len(ts), D.shape[1]), complex)
    fac = (2-(ks == 0))*((-1j)**(ks % 4))
    for i, t in enumerate(ts):
        kk = min(K, int(a*t+12*(a*t+1)**(1/3)+60))
        c = fac[:kk+1]*jv(ks[:kk+1], a*t)
        out[i] = c.real@D[:kk+1] + 1j*(c.imag@D[:kk+1])
    return out

if __name__ == '__main__':
    lam, u, dth, L, R, Tmax = [float(x) for x in sys.argv[1:7]]
    L = int(L); R = int(R)
    t0 = time.time()
    n, r, a, D, keep = cheb_diag(lam, u, dth, L, R, Tmax, keep_t=(Tmax/8, Tmax/4, Tmax/2, Tmax))
    sg = (-1.0)**np.abs(n)
    print(f'lam={lam} u={u} theta2-theta1={dth} L={L} R={R} Tmax={Tmax}  [{time.time()-t0:.0f} s]')
    for t, P in zip((Tmax/8, Tmax/4, Tmax/2, Tmax), keep):
        w = np.abs(P)**2; m = n[:, None]+r[None, :]
        edge = w[:, :3].sum()+w[:, -3:].sum(); ends = w[:5].sum()+w[-5:].sum()
        d = P[:, R]
        print(f'   t={t:8.1f} norm={w.sum():.12f} e^(iut)ell={np.exp(1j*u*t)*(sg*d).sum():.10f} <n^2+m^2>={(w*(n[:,None]**2+m**2)).sum():10.3f}'
              f' diag: sum n^2|psi|^2={(np.abs(d)**2*n**2).sum():9.3f} sum|psi|={np.abs(d).sum():7.3f} edge={edge:.1e} ends={ends:.1e}')
    rng = np.random.default_rng(1)
    print('   time averages over [0,T] (400 random times):  T,  l1-mass of the diagonal at |n|>rho for rho=0,5,10,20,40,  l2-mass at |n|>rho, <n^2>_diag, <n^4>_diag^(1/2)')
    for T in (Tmax/16, Tmax/8, Tmax/4, Tmax/2, Tmax):
        ts = np.sort(rng.random(400))*T
        A = np.abs(diag_at(D, a, ts))
        l1 = [A[:, np.abs(n) > rho].sum(1).mean() for rho in (0, 5, 10, 20, 40)]
        l2 = [(A[:, np.abs(n) > rho]**2).sum(1).mean() for rho in (0, 5, 10, 20, 40)]
        print(f'   T={T:8.1f}  l1: '+' '.join(f'{x:7.4f}' for x in l1)+'   l2: '+' '.join(f'{x:.2e}' for x in l2)
              + f'   M2={(A**2*n**2).sum(1).mean():10.3f}  sqrt(M4)={np.sqrt((A**2*n**4.0).sum(1).mean()):10.2f}')
