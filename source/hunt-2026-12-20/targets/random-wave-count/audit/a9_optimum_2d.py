# AUDIT check 9: the numerical remark in Section 7 of the claim, "the infimum of A/sqrt2 over all phi(alpha,gamma) is about 0.1915".
# A[phi] from (6.9) in the variables X = x G, Y = y G, G = (1+x^2+y^2)^{-1/2}; A is convex in phi.  phi = sum of c_{ijk} X^{2i} Y^{2j+1} G^k (k = 0,1),
# odd in Y and even in X (this loses nothing, because A is convex and invariant under the two reflections with phi -> -phi, phi -> phi).
# phi_x = G[(1-X^2) phi_X - X Y phi_Y],  phi_y = G[-X Y phi_X + (1-Y^2) phi_Y].  Minimised with L-BFGS; Gauss quadrature in polar coordinates.
# This gives upper bounds for the infimum (up to quadrature error) that decrease with the degree; no lower bound.
import numpy as np
from scipy.optimize import minimize

def grid(n):
    x, w = np.polynomial.legendre.leggauss(n); t = np.pi/4*(x + 1); wt = np.pi/4*w
    u = np.pi/4*(x + 1); r = np.sin(u); wr = np.pi/4*w*np.cos(u)*r                # r = sin u resolves G = cos u
    Rr, T = np.meshgrid(r, t, indexing='ij'); W = np.outer(wr, wt)
    return (Rr*np.cos(T)).ravel(), (Rr*np.sin(T)).ravel(), W.ravel()

def setup(deg, n):
    X, Y, W = grid(n); G = np.sqrt(1 - X*X - Y*Y); M = []; S1 = []; S2 = []; lab = []
    for k in (0, 1):
        for i in range(deg + 1):
            for j in range(deg + 1 - i):
                p = X**(2*i)*Y**(2*j + 1); pX = 2*i*X**max(2*i - 1, 0)*Y**(2*j + 1) if i else 0*X; pY = (2*j + 1)*X**(2*i)*Y**(2*j)
                if k: pX, pY = G*pX - X/G*p, G*pY - Y/G*p
                gx = (1 - X*X)*pX - X*Y*pY; gy = -X*Y*pX + (1 - Y*Y)*pY                      # phi_x/G, phi_y/G
                M.append(X*G*gy - Y*G*gx)                                                  # m^ = X + X phi_y - Y phi_x
                S1.append(3*X*gx + Y*gy); S2.append(np.sqrt(9*X*X + G*G)*gy); lab.append((i, j, k))     # t^ = hypot(S1, S2)
    return X, W, np.array(M), np.array(S1), np.array(S2), lab

def J(m, t):                                      # 4J = Psi and its partial derivatives in |m|, t (J_m = 1/4 Psi_m ...)
    am = np.abs(m); r2 = am*am + t*t; at = np.arctan2(am, t)
    P = t*(2*t*t + 3*am*am)/r2 + 3*am*at
    Pt = (6*t*t + 3*am*am)/r2 - 2*t*t*(2*t*t + 3*am*am)/r2**2 - 3*am*am/r2
    Pm = 6*am*t/r2 - 2*am*t*(2*t*t + 3*am*am)/r2**2 + 3*at + 3*am*t/r2
    return P, Pm*np.sign(m), Pt

def run(deg, n, c0=None):
    X, W, M, S1, S2, lab = setup(deg, n)
    def F(c):
        m = X + c@M; s1 = c@S1; s2 = c@S2; t = np.sqrt(s1*s1 + s2*s2 + 1e-24)
        P, Pm, Pt = J(m, t); q = W*Pt/t
        return 2/np.pi**2*np.sum(W*P), 2/np.pi**2*(M@(W*Pm) + S1@(q*s1) + S2@(q*s2))
    c = np.zeros(len(lab)) if c0 is None else c0
    r = minimize(F, c, jac=True, method='L-BFGS-B', options=dict(maxiter=4000, maxfun=6000, ftol=1e-14, gtol=1e-9))
    return r.fun, r.x, lab, F(np.zeros(len(lab)))[0]

for deg in (0, 1, 2, 3, 4, 5):
    A, c, lab, A0 = run(deg, 60)
    print("degree %2d (%2d terms): A = %.6f   A/sqrt2 = %.6f     (phi = 0: %.6f, exact 1/pi = %.6f)" % (2*deg + 1, len(lab), A, A/np.sqrt(2), A0, 1/np.pi), flush=True)
A, c, lab, A0 = run(5, 90); print("degree 11, finer quadrature: A/sqrt2 = %.6f" % (A/np.sqrt(2)))
