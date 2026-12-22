# AUDIT check 1: direct Monte Carlo for A = E_P |k + phi'| (random plane wave, level 0), written from scratch.
#
# None of the formulas (6.1)-(6.12) of the claim is used.  Only the definition of the field, of k and of phi.
#
# Exact jets: f(x) = M^{-1/2} sum_m ( a_m cos<x,xi_m> + b_m sin<x,xi_m> ), xi_m = (cos 2 pi m/M, sin 2 pi m/M), a_m, b_m iid N(0,1).
# The covariance of two derivatives of order <= 4 at 0 is a mean over the M directions of a trigonometric polynomial of degree <= 8.
# For M >= 9 the equally spaced mean is exact, so the 4-jet at 0 has EXACTLY the law of the 4-jet of the random plane wave.
# k + phi' at 0 depends only on the 4-jet at 0.  Conditioning on f(0) = 0: replace a_m by a_m - mean(a) (Gaussian regression, exact).
# Palm weight: |grad f(0)| (Kac-Rice).
#
# phi' is computed as a symmetric difference quotient of phi along the traced line {f = 0} (RK4 steps for the unit tangent,
# {f > 0} on the left); k is the difference quotient of the tangent angle.  So the derivative of the moving frame is not put in by hand.
#
# Usage: python3 a1_jets_mc.py [number of batches of 10^6] [seed]
import sys, time
import numpy as np
from numba import njit

M = 16
ANG = 2*np.pi*np.arange(M)/M
P, Q = np.cos(ANG), np.sin(ANG)

@njit(fastmath=False)
def grad(a, b, P, Q, x, y):
    fx = 0.0; fy = 0.0
    for m in range(len(P)):
        t = P[m]*x + Q[m]*y
        d = -a[m]*np.sin(t) + b[m]*np.cos(t)        # derivative of a cos t + b sin t
        fx += P[m]*d; fy += Q[m]*d
    return fx, fy

@njit(fastmath=False)
def tangent(a, b, P, Q, x, y):                       # nu = grad f/|grad f| = J tau, J = rotation by +90 degrees, so tau = (nu_2, -nu_1)
    fx, fy = grad(a, b, P, Q, x, y)
    g = np.hypot(fx, fy)
    return fy/g, -fx/g

@njit(fastmath=False)
def step(a, b, P, Q, x, y, h):
    u1, v1 = tangent(a, b, P, Q, x, y)
    u2, v2 = tangent(a, b, P, Q, x + h/2*u1, y + h/2*v1)
    u3, v3 = tangent(a, b, P, Q, x + h/2*u2, y + h/2*v2)
    u4, v4 = tangent(a, b, P, Q, x + h*u3, y + h*v3)
    return x + h/6*(u1 + 2*u2 + 2*u3 + u4), y + h/6*(v1 + 2*v2 + 2*v3 + v4)

@njit(fastmath=False)
def phi_and_angle(a, b, P, Q, x, y):                 # phi of formula (2.3), from the definition; and the angle of tau
    fx, fy = grad(a, b, P, Q, x, y)
    g = np.hypot(fx, fy); n1 = fx/g; n2 = fy/g; t1 = n2; t2 = -n1
    ftt = 0.0; fttt = 0.0
    for m in range(len(P)):
        t = P[m]*x + Q[m]*y; w = P[m]*t1 + Q[m]*t2   # directional frequency along tau
        c = np.cos(t); s = np.sin(t)
        ftt += -w*w*(a[m]*c + b[m]*s)
        fttt += -w*w*w*(-a[m]*s + b[m]*c)
    return -1.6*fttt/np.sqrt(g*g + 24*ftt*ftt + 16*fttt*fttt), np.arctan2(t2, t1)

@njit(fastmath=False)
def batch(n, P, Q, h, seed):
    np.random.seed(seed)
    M = len(P); a = np.empty(M); b = np.empty(M)
    s = np.zeros(7)                                  # sum w, w|k|, w|k+phi'|, w^2, (w|k|)^2, (w|k+phi'|)^2, w (k+phi')
    for i in range(n):
        for m in range(M):
            a[m] = np.random.normal(); b[m] = np.random.normal()
        a -= a.mean()
        fx, fy = grad(a, b, P, Q, 0.0, 0.0)
        w = np.hypot(fx, fy)/np.sqrt(M)
        xp, yp = step(a, b, P, Q, 0.0, 0.0, h); xm, ym = step(a, b, P, Q, 0.0, 0.0, -h)
        pp, tp = phi_and_angle(a, b, P, Q, xp, yp); pm, tm = phi_and_angle(a, b, P, Q, xm, ym)
        d = tp - tm
        if d > np.pi: d -= 2*np.pi
        if d < -np.pi: d += 2*np.pi
        k = d/(2*h); z = k + (pp - pm)/(2*h)
        s[0] += w; s[1] += w*abs(k); s[2] += w*abs(z); s[3] += w*w; s[4] += (w*k)**2; s[5] += (w*z)**2; s[6] += w*z
    return s

if __name__ == "__main__":
    nb = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    n = 10**6; t0 = time.time(); S = np.zeros(7); per = []
    for j in range(nb):
        s = batch(n, P, Q, 1e-4, seed*1000 + j); S += s; per.append(s[2]/s[0])
    N = nb*n; W = S[0]/N
    Lam = W/np.sqrt(2*np.pi)
    k1, A = S[1]/S[0], S[2]/S[0]
    print("samples %d, %.0f s" % (N, time.time() - t0))
    print("E|grad f| = %.6f   (exact sqrt(pi)/2 = %.6f);  Lambda = %.6f (exact 1/(2 sqrt2) = %.6f)" % (W, np.sqrt(np.pi)/2, Lam, 1/(2*np.sqrt(2))))
    se = np.std(per, ddof=1)/np.sqrt(nb) if nb > 1 else np.nan
    print("E_P|k|        = %.6f   (exact 1/pi = %.6f)" % (k1, 1/np.pi))
    print("A = E_P|k+phi'| = %.6f +- %.6f (standard error from batches)" % (A, se))
    print("E_P(k+phi')   = %.6f   (must be 0 by symmetry)" % (S[6]/S[0]))
    print("bound for 4 pi c_LS:  A/sqrt2 = %.6f +- %.6f     (phi = 0: %.6f, exact %.6f)" % (A/np.sqrt(2), se/np.sqrt(2), k1/np.sqrt(2), 1/(np.sqrt(2)*np.pi)))
