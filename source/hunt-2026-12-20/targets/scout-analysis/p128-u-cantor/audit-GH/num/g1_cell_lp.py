"""Lemma 1 of THEOREM-G. sup Re p(i oo) over P(e,m), computed in two independent ways:
 (A) linear programming for P(s)=sum b_{2k}s^{2k}, b real, |P|<=1 on |s|=1, |P|<=m on [-1,1], maximise P(i sigma), sigma=tan(pi e/4)
 (B) the conjectural extremal function m*cd(u,k), k=m^2 on the strip: value m*nd(e K'/2,k')
 and compared with the bounds m e^{4x^2} (x<=1/2), m e^{x-c_1 min(x,1)}, x=e log(1/m)."""
import numpy as np
from scipy.optimize import linprog
from scipy.special import ellipj, ellipk
def exact(e, m):
    k2 = m**4                      # parameter k^2, k=m^2
    Kp = ellipk(1-k2)              # K'(k)=K(k')
    sn, cn, dn, ph = ellipj(e*Kp/2, 1-k2)
    return m/dn
def lp(e, m, n=45, nphi=260, npsi=48, nt=500):
    sig = np.tan(np.pi*e/4); k = np.arange(n+1)
    c = -((-1.0)**k)*sig**(2*k)
    phi = np.linspace(0, np.pi/2, nphi); E = np.exp(1j*np.outer(phi, 2*k))
    A = [np.real(np.exp(1j*p)*E) for p in np.arange(npsi)*2*np.pi/npsi]
    th = np.linspace(0, np.pi/2, nt); t = np.sin(th); T = t[:, None]**(2*k)
    A = np.vstack(A+[T, -T]); b = np.concatenate([np.ones(npsi*nphi), m*np.ones(2*nt)])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(None, None)]*(n+1), method='highs')
    return -r.fun if r.status == 0 else np.nan
# c_0 of the proof: density of harmonic measure of the half disc {|z|<4/3, Im>0} at i on [-1,1]
R = 4/3
def dens(xi):   # Green function by reflection: poles i,-i(neg), and images R^2/i.. ; derivative of G/(2 pi)
    h = 1e-6
    def G(z):
        g = -np.log(abs(z-1j))+np.log(abs(z+1j)); zs = R*R/np.conj(z)
        g2 = -np.log(abs(zs-1j))+np.log(abs(zs+1j))
        return g-g2
    return (G(xi+1j*h)-G(xi))/h/(2*np.pi)
c = min(dens(x) for x in np.linspace(-1, 1, 401)); c0 = c/2*(1-4*np.sin(.25))
print(f'density of harmonic measure on [-1,1] >= c={c:.4f}, so c_0=(c/2)(1-4 sin(1/4))={c0:.3e}; total mass on the segment {np.trapezoid([dens(x) for x in np.linspace(-R+1e-9,R-1e-9,4001)],np.linspace(-R+1e-9,R-1e-9,4001)):.4f}')
c1 = min(c0, .5)
print('   e      m       x     LP value/m   exact/m   e^{4x^2}   e^{x-c1 min(x,1)}  e^x     loss x-log(exact/m)')
bad = 0
for e in (.05, .1, .2, .3, .5, .75):
    for A_ in (1, 1.5, 2.5, 4, 7):
        m = np.exp(-A_); x = e*A_; ex = exact(e, m)/m; L = lp(e, m)/m if A_ <= 4 else np.nan
        G = min(4*x*x, x-c1*min(x, 1)); ok = ex <= np.exp(G)*(1+1e-12); bad += (not ok)
        print(f'{e:5.2f} {m:8.4f} {x:7.3f} {L:10.4f} {ex:10.4f} {np.exp(min(4*x*x,50)):10.4g} {np.exp(x-c1*min(x,1)):12.4f} {np.exp(x):10.4f} {x-np.log(ex):9.4f} {"" if ok else "  VIOLATION"}')
print('violations of |Re p(i oo)| <= m exp(G(x)) :', bad)
g = [(x-np.log(exact(e, np.exp(-x/e))/np.exp(-x/e)))/min(x, 1) for e in np.linspace(.01, .75, 75) for x in np.exp(np.linspace(np.log(.01), np.log(30), 200)) if x/e >= 1 and x/e < 170]
print(f'smallest true loss / min(x,1) over 0<e<=3/4, log(1/m)>=1: {min(g):.4f} (the lemma needs a positive number)')
q = [np.log(exact(e, np.exp(-x/e))/np.exp(-x/e))/x**2 for e in np.linspace(.01, .5, 50) for x in np.exp(np.linspace(np.log(.01), np.log(.5), 100)) if x/e >= 1 and x/e < 170]
print(f'largest log(value/m)/x^2 for x<=1/2: {max(q):.4f} (the lemma has 4)')
