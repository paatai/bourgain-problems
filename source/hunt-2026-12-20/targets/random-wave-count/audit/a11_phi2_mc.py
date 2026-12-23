# AUDIT check 11 (the number 0.1743): direct Monte Carlo for E_P|k + phi_2'|, from the definitions only.
# Same method as a1_jets_mc.py (exact 4-jets of the random plane wave, conditioning on f(0) = 0, Palm weight |grad f(0)|).
# k and phi_2' are difference quotients along the traced line {f = 0}.  No chain rule and no formula for the moving frame is put in by hand.
# Usage: python3 a11_phi2_mc.py [number of batches of 10^6] [seed]
import sys, time
import numpy as np
from numba import njit
from a1_jets_mc import grad, step, P, Q

@njit(fastmath=False)
def phi2_and_angle(a, b, P, Q, x, y):
    fx, fy = grad(a, b, P, Q, x, y)
    g = np.hypot(fx, fy); n1 = fx/g; n2 = fy/g; t1 = n2; t2 = -n1
    A = 0.0; B = 0.0; C = 0.0; D = 0.0                    # f_tt, f_tn, f_ttt, f_ttn from the directional frequencies
    for m in range(len(P)):
        t = P[m]*x + Q[m]*y; w = P[m]*t1 + Q[m]*t2; v = P[m]*n1 + Q[m]*n2
        c = np.cos(t); s = np.sin(t); u2 = -(a[m]*c + b[m]*s); u3 = a[m]*s - b[m]*c
        A += w*w*u2; B += w*v*u2; C += w*w*w*u3; D += w*w*v*u3
    q = 3*(g + 2*D)**2 + 3*D*D + 36*A*A + 4*B*B + 48*C*C
    return 2*(5*(A*B + C*D) - C*np.sqrt(q))/q, np.arctan2(t2, t1)

@njit(fastmath=False)
def batch(n, P, Q, h, seed):
    np.random.seed(seed)
    M = len(P); a = np.empty(M); b = np.empty(M); s = np.zeros(5)    # sums of w, w|k|, w|k+phi'|, w(k+phi'); max |phi|
    for i in range(n):
        for m in range(M):
            a[m] = np.random.normal(); b[m] = np.random.normal()
        a -= a.mean()
        fx, fy = grad(a, b, P, Q, 0.0, 0.0); w = np.hypot(fx, fy)/np.sqrt(M)
        xp, yp = step(a, b, P, Q, 0.0, 0.0, h); xm, ym = step(a, b, P, Q, 0.0, 0.0, -h)
        pp, tp = phi2_and_angle(a, b, P, Q, xp, yp); pm, tm = phi2_and_angle(a, b, P, Q, xm, ym)
        d = tp - tm
        if d > np.pi: d -= 2*np.pi
        if d < -np.pi: d += 2*np.pi
        k = d/(2*h); z = k + (pp - pm)/(2*h)
        s[0] += w; s[1] += w*abs(k); s[2] += w*abs(z); s[3] += w*z; s[4] = max(s[4], abs(pp))
    return s

if __name__ == "__main__":
    nb = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    n = 10**6; t0 = time.time(); S = np.zeros(5); per = []
    for j in range(nb):
        s = batch(n, P, Q, 1e-4, seed*1000 + j); S[:4] += s[:4]; S[4] = max(S[4], s[4]); per.append((s[1]/s[0], s[2]/s[0]))
    se = np.std(per, axis=0, ddof=1)/np.sqrt(nb)
    print("samples %d, %.0f s;  E|grad f| = %.6f (exact sqrt(pi)/2 = %.6f);  largest |phi_2| seen %.3f (bound 5/12 + 1/(2 sqrt3) = %.3f)" % (nb*n, time.time() - t0, S[0]/(nb*n), np.sqrt(np.pi)/2, S[4], 5/12 + 1/(2*np.sqrt(3))))
    print("E_P(k + phi_2') = %.6f   (must be 0 by symmetry)" % (S[3]/S[0]))
    print("phi = 0  :  N/n <= %.6f +- %.6f   (exact %.6f)" % (S[1]/S[0]/np.sqrt(2), se[0]/np.sqrt(2), 1/(np.sqrt(2)*np.pi)))
    print("phi = phi_2:  N/n <= %.6f +- %.6f   (quadrature a10: 0.173497)" % (S[2]/S[0]/np.sqrt(2), se[1]/np.sqrt(2)))
