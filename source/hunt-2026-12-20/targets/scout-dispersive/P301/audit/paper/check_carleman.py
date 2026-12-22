# Lemma 13 of the paper: the identities behind the Carleman estimate (5.3), tested with explicit functions in d = 1, 2, 3.
# v = f(r) * (combination of 1 and x_i/r), f(r) = ((r-a)(b-r))^6 on a < r < b; psi = 1/r, g = 1/r^3.
# Derivatives by sympy; integrals by Gauss-Legendre in r and product rules on the sphere.
import numpy as np, sympy as sp
a, b = 0.6, 3.5                     # inside {rho/2 < |x| < 4 rho} with rho = 1
gl_x, gl_w = np.polynomial.legendre.leggauss(120)
R = 0.5*(b-a)*gl_x + 0.5*(a+b); WR = 0.5*(b-a)*gl_w

def sphere(d):
    if d == 1: return np.array([[1.0]]), np.array([1.0])   # functions on x > 0
    th = 2*np.pi*np.arange(24)/24
    if d == 2: return np.stack([np.cos(th), np.sin(th)], 1), np.full(24, 2*np.pi/24)
    z, wz = np.polynomial.legendre.leggauss(16)
    P = np.array([[np.sqrt(1-t*t)*np.cos(p), np.sqrt(1-t*t)*np.sin(p), t] for t in z for p in th])
    return P, np.array([w*2*np.pi/24 for w in wz for p in th])

for d in (1, 2, 3):
    X = sp.symbols('x0:%d' % d, real=True) if d > 1 else (sp.Symbol('x0', positive=True),); r = sp.sqrt(sum(x*x for x in X))
    f = ((r-sp.Rational(3, 5))*(sp.Rational(7, 2)-r))**6
    v = f*(1 + sp.Rational(7, 10)*sp.I*X[0]/r + sp.Rational(2, 5)*X[-1]/r*(1 if d > 1 else sp.I)) * (1 + sp.I*r/3)
    psi, g = 1/r, r**-3
    D = lambda F: [sp.diff(F, x) for x in X]
    L = lambda F: sum(sp.diff(F, x, 2) for x in X)
    hess = [[sp.diff(psi, x, y) for y in X] for x in X]
    fn = lambda F: sp.lambdify(X, F, 'numpy')
    S2, WS = sphere(d)
    P = (R[:, None, None]*S2[None, :, :]).reshape(-1, d)
    W = (WR[:, None]*R[:, None]**(d-1)*WS[None, :]).reshape(-1)
    ev = lambda F: np.broadcast_to(np.asarray(fn(F)(*P.T), dtype=complex), (len(P),))
    V, dV, LV = ev(v), [ev(q) for q in D(v)], ev(L(v))
    dpsi, Lpsi, LLpsi = [ev(q) for q in D(psi)], ev(L(psi)), ev(L(sp.simplify(L(psi))))
    Hs = [[ev(q) for q in row] for row in hess]; G, LG = ev(g), ev(L(g))
    RR = np.sqrt((P**2).sum(1)); I = lambda F: (W*F).sum()
    # pointwise facts about psi
    e1 = abs(sum(Hs[i][j]*dpsi[i]*dpsi[j] for i in range(d) for j in range(d)) - 2*RR**-7).max()
    e2 = abs(sum(q*q for q in dpsi) - RR**-4).max()
    mineig = min(np.linalg.eigvalsh(np.array([[Hs[i][j][m].real for j in range(d)] for i in range(d)]))[0]*RR[m]**3 for m in range(0, len(P), 37))
    print(f"d={d}: psi_ij psi_i psi_j - 2 r^-7: {e1:.1e}; |grad psi|^2 - r^-4: {e2:.1e}; smallest eigenvalue of r^3 (psi_ij): {mineig:.6f} (>= -1)")
    for tau in (1.0, 5.0, 20.0):
        Sv = LV + tau**2*RR**-4*V
        Av = -2*tau*sum(dpsi[i]*dV[i] for i in range(d)) - tau*Lpsi*V
        lhs = I(abs(Sv+Av)**2).real - I(abs(Sv)**2).real - I(abs(Av)**2).real
        rhs = (4*tau*I(sum(Hs[i][j]*dV[j]*dV[i].conj() for i in range(d) for j in range(d))) - tau*I(LLpsi*abs(V)**2)
               + 8*tau**3*I(RR**-7*abs(V)**2)).real
        grad = I(G*sum(abs(q)**2 for q in dV)).real
        ibp = (-I(Sv*(G*V).conj()) + 0.5*I(LG*abs(V)**2) + tau**2*I(RR**-7*abs(V)**2)).real
        # e^{tau psi} Delta w = Sv + Av for w = e^{-tau psi} v
        w = sp.exp(-sp.Float(tau)*psi)*v
        e3 = abs(ev(L(w))*np.exp(tau/RR) - Sv - Av).max()/abs(Sv+Av).max()
        full = I(abs(Sv+Av)**2).real; low = 4*tau**3*I(RR**-7*abs(V)**2).real
        print(f"   tau={tau:4.0f}: conjugation {e3:.1e}; commutator identity, relative error {abs(lhs-rhs)/abs(rhs):.1e}; "
              f"formula for int g|grad v|^2, relative error {abs(grad-ibp)/grad:.1e}; "
              f"(int|e^(tau psi) Delta w|^2 - 4 tau^3 int r^-7|v|^2)/(tau^2 |v|^2) = {(full-low)/(tau**2*I(abs(V)**2).real):.2f}")
