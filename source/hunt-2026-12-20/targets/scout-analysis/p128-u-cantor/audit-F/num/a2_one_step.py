"""Audit of THEOREM-F.md, Section 3: one large step on the circle, j=0, with all corrections (own code).
E_0=[-2,2] (L_0=4). f = t*iH[g], g in C_c^inf(gap 0), int g=0, f(+-2)=0, f(z_1)=t, |f|<=e^{-D} on E_0.
Steps 1..n-1 remove tiny gaps (relative length epsj), step n removes relative length e.
Computed: f~=f(1+Q), d_i, d_{l'}, f^, the zeros at the end points, F; then the maxima in (a),(b),(c)."""
import numpy as np, sys, time
from a1_cell import Cell
pi = np.pi
def bump(y):
    out = np.zeros_like(y); m = np.abs(y) < 1; out[m] = np.exp(-1/(1-y[m]**2)); return out
# ---------- phi and C_0, B ----------
xx = np.linspace(.5, 1.5, 4001); h = xx[1]-xx[0]
b0 = bump(2*(xx-1)); db = np.gradient(b0, h, edge_order=2)
K0 = pi/(np.sum(b0/xx**2)*h); phi = K0*db; phi -= 0
def v(w):   # Im w>0 or real w outside the support
    w = np.asarray(w, complex).ravel(); return np.array([np.sum(phi/(xx-z))*h for z in w])/pi
gx = np.concatenate([np.linspace(-3, 5, 1601)+1e-3j, np.linspace(-3, 5, 401)+.05j, np.linspace(-60, 60, 601)+.5j])
C0 = max(1, np.max(np.abs(v(gx))*(1+np.abs(gx)**2))); B = np.log(16*(C0+1))
print(f'phi=K*bump\': int phi={np.sum(phi)*h:.1e}, v(0)={v([0])[0].real:.6f}, C_0~{C0:.1f}, B=log(16(C_0+1))={B:.3f}')
# ---------- f ----------
L0 = 4.0; a1, a2 = 2.0, 2*pi-2.0
w1 = 1.0+0.7j
cen = np.linspace(2.25, 2*pi-2.25, 6); wid = 0.2
def gk(k, th): return bump((th-cen[k])/wid)
ng = 4096
def iH_g(coef, w):          # w complex or real, trapezoid with a half shift
    w = np.atleast_1d(np.asarray(w, complex)); out = np.zeros(len(w), complex); hh = 2*pi/ng
    for i, z in enumerate(w):
        th = (z.real+(np.arange(ng)+.5)*hh) % (2*pi)
        g = sum(c*gk(k, th) for k, c in enumerate(coef) if c != 0)
        out[i] = -np.sum(g/np.tan((z-th)/2))*hh/(2*pi)
        if z.imag == 0: out[i] += 1j*sum(c*gk(k, np.array([z.real % (2*pi)]))[0] for k, c in enumerate(coef))
    return out
rows = []
for k in range(6):
    e_ = np.zeros(6); e_[k] = 1
    va = iH_g(e_, [2.0, -2.0]); vz = iH_g(e_, [w1])[0]
    rows.append([1.0, va[0].real, va[1].real, vz.real, vz.imag])   # int g = const for equal bumps
A = np.array(rows).T; coef = np.linalg.lstsq(A, np.array([0, 0, 0, 1, 0.]), rcond=None)[0]
xE0 = np.linspace(-2, 2, 801); mE0 = np.abs(iH_g(coef, xE0)).max()
print('conditions of f:', np.abs(A@coef-np.array([0, 0, 0, 1, 0])).max(), ' max|iH[g]| on E_0:', mE0)
# interpolation table for f on E_0 (smooth there)
xt = np.linspace(-2, 2, 6001); ft = iH_g(coef, xt).real
from numpy.polynomial import chebyshev as Ch
cheb = Ch.Chebyshev.interpolate(lambda s: iH_g(coef, 2*s).real, 120)
print('chebyshev error of f on E_0:', np.abs(cheb(xt/2)-ft).max())
c_reg = lambda z: np.where(np.abs(z) < 1e-2, -z/12-z**3/720, .5/np.tan(z/2+1e-300)-1/(z+1e-300))
C2 = lambda y: np.where(np.abs(y) < 1e-3, -pi**2*y/3, pi/np.tan(pi*y+1e-300)-1/(y+1e-300))

def run(n, D, s, e, ep, epsj, K=600):
    M = (D-s-B)/(1-ep); assert M >= 0
    cell = Cell(ep, M, K)
    t = np.exp(-D)/mE0; f = lambda x: t*cheb(x/2)
    # geometry
    arcs = np.array([[-2.0, 2.0]]); small = []
    for _ in range(n-1):
        l = arcs[:, 1]-arcs[:, 0]; m = arcs.mean(1)
        small.append(np.c_[m-epsj*l/2, m+epsj*l/2])
        arcs = np.sort(np.r_[np.c_[arcs[:, 0], m-epsj*l/2], np.c_[m+epsj*l/2, arcs[:, 1]]], axis=0)
        arcs = arcs[np.argsort(arcs[:, 0])]
    small = np.concatenate(small)
    th = arcs.mean(1); Lm = arcs[0, 1]-arcs[0, 0]; lam = 2.0**(-(n-1))*L0; N = len(th)
    assert e*Lm > ep*lam, 'slit not inside the gap'
    big = np.c_[th-e*Lm/2, th+e*Lm/2]
    tl, Wl = cell.t, cell.W
    def Q(x):                       # real x
        x = np.atleast_1d(x); out = np.zeros(len(x), complex)
        for a in range(0, len(x), 200):
            xa = x[a:a+200]; d = (xa[:, None]-th[None, :]+pi) % (2*pi)-pi
            i0 = np.abs(d).argmin(1); y = d[np.arange(len(xa)), i0]/lam; loc = np.abs(y) <= .5
            val = np.zeros(len(xa), complex)
            S = np.zeros((len(xa), K))
            for i in range(N):
                vv = d[:, i][:, None]-lam*tl[None, :]
                same = (i0 == i) & loc
                S += np.where(same[:, None], lam*c_reg(vv)-C2(y[:, None]-tl[None, :]), lam*.5/np.tan(vv/2+1e-300))
            val = -(S@Wl)/pi+0j
            val[loc] += cell.p_real(y[loc])-1
            out[a:a+200] = val
        return out
    def Qc(w):                      # complex w
        return np.array([-np.sum(Wl[None, :]*lam/np.tan((z-th[:, None]-lam*tl[None, :])/2))/(2*pi) for z in np.atleast_1d(w)])
    # Step 3: integrals
    d_i = lam*(f(th[:, None]+lam*tl[None, :])@Wl)
    tg = np.linspace(a1, a2, 6001); hg = tg[1]-tg[0]
    g0 = t*sum(c*gk(k, tg) for k, c in enumerate(coef)); Qg = Q(tg)
    d0 = np.sum(Qg.real*g0)*hg
    # bumps b_i and b_0
    yb = np.linspace(-.5, .5, 801); bb = bump(2*yb); bb /= bb.sum()*(yb[1]-yb[0])
    def iHb(x, c0, width):          # iH of the normalized bump with centre c0, support of length width
        z = (np.atleast_1d(x)-c0+pi) % (2*pi)-pi
        hh = 1/2000; nod = (np.arange(-3000, 3000)+.5)*hh        # half shift, principal value
        out = np.zeros(len(z), complex); Y = z/width; near = np.abs(Y) < 1
        if near.any():
            u = Y[near][:, None]-nod[None, :]*1.0
            bu = bump(2*u)/(np.sum(bump(2*yb))*(yb[1]-yb[0]))
            out[near] = -np.sum(bu*(.5/np.tan(width*nod/2)), 1)*hh/pi + 1j*bump(2*Y[near])/(np.sum(bump(2*yb))*(yb[1]-yb[0]))/width
        far = ~near
        if far.any():
            out[far] = -(.5/np.tan((z[far][:, None]-width*yb[None, :])/2))@bb*(yb[1]-yb[0])/pi
        return out
    def fhat_minus_ftilde(x):
        r = -d0*iHb(x, pi, 1.8)
        for i in range(N): r = r-d_i[i]*iHb(x, th[i], ep*lam)
        return r
    # sample points
    off = np.sort(np.concatenate([small, big]), axis=0); off = off[np.argsort(off[:, 0])]
    left = np.r_[-2.0, off[:, 1]]; right = np.r_[off[:, 0], 2.0]
    fr = (1-np.cos(np.linspace(0, pi, 13)))/2
    xE = (left[:, None]+(right-left)[:, None]*fr[None, :]).ravel()
    fs = np.linspace(-.5, .5, 41)
    xS = (th[:, None]+ep*lam*fs[None, :]*.9999999).ravel()                     # slits
    xR = np.concatenate([(big[:, :1]+(big[:, 1:]-big[:, :1])*np.linspace(0, 1, 9)[None, :]).ravel(), (small[:, :1]+(small[:, 1:]-small[:, :1])*np.linspace(0, 1, 5)[None, :]).ravel()])
    xG = np.linspace(a1, a2, 801)
    fE, fS, fR = f(xE), f(xS), f(xR); fG = t*iH_g(coef, xG)
    QE, QS, QR, QG = Q(xE), Q(xS), Q(xR), Q(xG)
    dE, dS, dR, dG = map(fhat_minus_ftilde, (xE, xS, xR, xG))
    hE, hS, hR, hG = fE*(1+QE)+dE, fS*(1+QS)+dS, fR*(1+QR)+dR, fG*(1+QG)+dG
    # Step 4: end points of all gaps; c_a = fhat(a) up to O(eta^2); near a: F = fhat - c_a v(y)
    Aset = np.unique(np.r_[-2.0, 2.0, off.ravel()]); hA = f(Aset)*(1+Q(Aset))+fhat_minus_ftilde(Aset)
    yv = np.concatenate([np.linspace(-6, .45, 200), np.linspace(1.55, 8, 100)]); vy = v(yv); sup_v = np.abs(v(gx)).max()
    FE = max(np.abs(hE).max(), np.abs(hA).max()*np.abs(1-vy).max())
    corr = np.abs(hA).max()*sup_v
    m = np.exp(-D-ep*M); Dp = (D-ep*s-B)/(1-ep)
    maxd = max(np.abs(hE-fE).max(), np.abs(hS-fS).max(), np.abs(hR-fR).max(), np.abs(hG-fG).max())
    z1 = abs(t*(1+0j)*Qc(w1)[0]) + abs(d0)*1.0 + np.abs(d_i).sum()/ (2*pi)/np.tanh(.35)
    print(f'n={n:2d} lam={lam:.4f} M={M:.2f} | on E_n: max|f~|/m={np.abs(fE*(1+QE)).max()/m:.3f} (<=4+), max|f^|/m={np.abs(hE).max()/m:.3f} (<=5), |Im f^| {np.abs(hE.imag).max()/m:.0e}'
          f' | on E_0: max|f~|e^(D-(1-e\')M)={max(np.abs(fS*(1+QS)).max(),np.abs(fR*(1+QR)).max())*np.exp(D-(1-ep)*M):.3f} (<=4+)'
          f' | off E_0: |f~-f|/m={np.abs(fG*QG).max()/m:.2e}, |d_0|/m={abs(d0)/m:.1e}, sum|d_i|/m={np.abs(d_i).sum()/m:.1e}, max|f^-f~|/m={max(np.abs(q).max() for q in (dE,dS,dR,dG))/m:.2e}'
          f' | z_1: |f~-f|/m={abs(t*Qc(w1)[0])/m:.1e}'
          f'\n      result: -log max|F| on E_n = {-np.log(FE):.3f}  >= D+ = {Dp:.3f} ?  {-np.log(FE)>=Dp};   -log max|F-f| = {-np.log(maxd+corr):.3f} >= s = {s} ? {-np.log(maxd+corr)>=s};   D={D}')
    # independent test of the integrals over the big gaps: int over gap of Im f^ by quadrature
    ii = [0, N//2, N-1]; r = []
    for i in ii:
        yy = np.sin(np.linspace(-pi/2, pi/2, 4001)); x = th[i]+ep*lam/2*yy
        im = f(x)*Q(x).imag; r.append((np.trapezoid(im, x)-d_i[i])/abs(d_i).max())
    print('      int over the slit of Im f~ minus d_i, relative:', ' '.join(f'{q:.1e}' for q in r), f' max|d_i|/lam^1.5={np.abs(d_i).max()/lam**1.5:.2e}')
t0 = time.time()
for args in [(5, 16, 3, .4, .36, 1e-5), (7, 16, 3, .4, .36, 1e-6), (9, 16, 3, .4, .36, 1e-7), (8, 20, 4, .2, .18, 1e-7), (8, 13, 2, .5, .45, 1e-6)]:
    run(*args); print(f'      [{time.time()-t0:.0f} s]', flush=True)
