# AUDIT check 6 (novelty): value of the upper bound in L. Eriksson, "Two-sided bounds for the random plane wave nodal count and a sharp
# circle criterion", AIRR.SCIENCE ARR-2026-5EYKERMBNP98WVZJ v1 (15 December 2026), Section 4, formulas (7)-(9).
# His correction term is a polynomial in U = f_ttt and V = f_ttn + g/4:   P = U(6/5 - 4V/3 + V^2/3 - 7U^2/6).
# Only the UPPER bound is looked at here, and only its value (no rigour; no check of his rational certificate, nothing about his lower bound).
#
# (a) symbolic: his (6) and (8) from the moving-frame rules verified in a2_symbolic.py;
# (b) quadrature of E sqrt(Q)/(pi sqrt2);
# (c) direct Monte Carlo with exact jets, derivative of P by difference quotients along the traced line (functions of a1_jets_mc.py).
import numpy as np, sympy as sp
from numba import njit
import a1_jets_mc as mc

# (a) ------------------------------------------------------------------
G, H, K, U, V, Z, W, A, B = sp.symbols('G H K U V Z W A B')
k = -H/G; d = V - G/4; e = Z - H; f_tttn = W - K/2; f_tnn = -U            # f_tnn = -f_ttt because Delta f = -f and f_t = 0
Up = e + 3*k*d; Vp = f_tttn + 2*k*f_tnn - k*U + K/4                         # U' = c', V' = (f_ttn)' + g'/4
print("(a) G U' = G Z - (G/4+3V) H :", sp.simplify(G*Up - (G*Z - (G/4 + 3*V)*H)) == 0,
      "   G V' = G W - G K/4 + 3 H U :", sp.simplify(G*Vp - (G*W - G*K/4 + 3*H*U)) == 0)
E = sp.expand(G*(H/G + A*Up + B*Vp))
var = E.coeff(H, 1)**2/8 + E.coeff(K, 1)**2/8 + E.coeff(Z, 1)**2/128 + E.coeff(W, 1)**2/128
Q = (1 - (G/4 + 3*V)*A + 3*U*B)**2 + (G/4)**2*(A**2 + 2*B**2)
print("(a) variance = Q/8 :", sp.simplify(var - Q/8) == 0)

# (b) ------------------------------------------------------------------
def value(n):
    x, w = np.polynomial.legendre.leggauss(n); g = 3*(x + 1); wg = 3*w*2*g*np.exp(-g*g)
    h, wh = np.polynomial.hermite.hermgauss(n); u = h/4; wu = wh/np.sqrt(np.pi)      # N(0,1/32) = h/4
    tot = 0.0
    UU, VV = np.meshgrid(u, u, indexing='ij'); WW = np.outer(wu, wu)
    a = 6/5 - 4*VV/3 + VV**2/3 - 7*UU**2/2; b = UU*(-4/3 + 2*VV/3)
    for gi, wi in zip(g, wg):
        q = (1 - (gi/4 + 3*VV)*a + 3*UU*b)**2 + (gi/4)**2*(a*a + 2*b*b)
        tot += wi*np.sum(WW*np.sqrt(q))
    return tot/(np.pi*np.sqrt(2))
for n in (40, 80, 160): print("(b) E sqrt(Q)/(pi sqrt2) = %.8f   (n = %d)" % (value(n), n))

# (c) ------------------------------------------------------------------
@njit
def P_at(a, b, P, Q, x, y):
    fx, fy = mc.grad(a, b, P, Q, x, y); g = np.hypot(fx, fy); n1 = fx/g; n2 = fy/g; t1 = n2; t2 = -n1
    s = 1/np.sqrt(len(P)); u = 0.0; v = g/4
    for m in range(len(P)):
        t = P[m]*x + Q[m]*y; w = P[m]*t1 + Q[m]*t2; z = P[m]*n1 + Q[m]*n2; r = -a[m]*np.sin(t) + b[m]*np.cos(t)
        u += -w**3*r; v += -w*w*z*r
    u *= s; v *= s
    return u*(6/5 - 4*v/3 + v*v/3 - 7*u*u/6), np.arctan2(t2, t1)

@njit
def batch(n, P, Q, h, seed):
    np.random.seed(seed); M = len(P); a = np.empty(M); b = np.empty(M); s0 = 0.0; s1 = 0.0; s2 = 0.0
    for i in range(n):
        for m in range(M): a[m] = np.random.normal(); b[m] = np.random.normal()
        a -= a.mean(); fx, fy = mc.grad(a, b, P, Q, 0.0, 0.0); w = np.hypot(fx, fy)
        xp, yp = mc.step(a, b, P, Q, 0.0, 0.0, h); xm, ym = mc.step(a, b, P, Q, 0.0, 0.0, -h)
        pp, tp = P_at(a, b, P, Q, xp, yp); pm, tm = P_at(a, b, P, Q, xm, ym); d = tp - tm
        if d > np.pi: d -= 2*np.pi
        if d < -np.pi: d += 2*np.pi
        z = w*abs(-d + pp - pm)/(2*h)                       # H/G = -k
        s0 += w; s1 += z; s2 += z*z
    return s0, s1, s2
n = 4*10**6; s0, s1, s2 = batch(n, mc.P, mc.Q, 1e-4, 5)
r = s1/s0/np.sqrt(2)
print("(c) Monte Carlo, %d exact jets: E_P|k - P'|/sqrt2 = %.5f +- %.5f" % (n, r, np.sqrt(s2/n - (s1/n)**2)/np.sqrt(n)/(s0/n)/np.sqrt(2)))
