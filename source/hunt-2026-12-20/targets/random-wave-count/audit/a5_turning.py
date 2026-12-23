# AUDIT check 5: numerical test of Theorem 1 (random plane wave, level 0): K(T) is nonincreasing along T, 2T, 4T, ... and tends to 2 pi c_LS.
#
# Palm sampling: f = M^{-1/2} sum ( a_m cos<x,xi_m> + b_m sin<x,xi_m> ), M equally spaced directions; the covariance is J_0(|x-y|) up to
# 2 J_M(|x-y|) + ..., negligible for |x-y| < M - 20.  Conditioning on f(0) = 0: a_m -> a_m - mean(a).  Weight |grad f(0)|.
# The nodal line through 0 is traced with RK4 for the tangent and a Newton correction back to {f = 0}; the tangent angle is unwrapped.
# If the line returns to 0 (a loop of length L) the rest is continued periodically: theta_T = +-2 pi floor(T/L) + theta_{T mod L}.
#
# Output in the unit N/n:   2 K(T) = sqrt(1/2) E_P|theta_T|/T      (upper bound for 4 pi c_LS by Theorem 1)
#                           ell(T) = (4 pi/(2 sqrt2)) E_P[ 1/L ; L <= T ]   (lower bound: loops of length <= T only)
# Usage: python3 a5_turning.py samples seed [Tmax M]      (Tmax M: long windows up to Tmax with M directions; not used in the report)
import sys, time
import numpy as np
from numba import njit

TS = np.array([0.25, 0.5, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128.0])

@njit(fastmath=True)
def fg(a, b, P, Q, x, y):
    f = 0.0; fx = 0.0; fy = 0.0
    for m in range(len(P)):
        t = P[m]*x + Q[m]*y; c = np.cos(t); s = np.sin(t)
        f += a[m]*c + b[m]*s; d = b[m]*c - a[m]*s; fx += P[m]*d; fy += Q[m]*d
    return f, fx, fy

@njit(fastmath=True)
def trace(a, b, P, Q, h, nst, th):
    """th[i] = turning angle after arc length i h; returns the length of the loop or -1; also the turning over the loop"""
    x = 0.0; y = 0.0
    f, fx, fy = fg(a, b, P, Q, x, y); g = np.hypot(fx, fy); tx, ty = fy/g, -fx/g; t0x, t0y = tx, ty
    th[0] = 0.0; ang = 0.0
    for i in range(1, nst + 1):
        u1, v1 = tx, ty
        f, fx, fy = fg(a, b, P, Q, x + h/2*u1, y + h/2*v1); g = np.hypot(fx, fy); u2, v2 = fy/g, -fx/g
        f, fx, fy = fg(a, b, P, Q, x + h/2*u2, y + h/2*v2); g = np.hypot(fx, fy); u3, v3 = fy/g, -fx/g
        f, fx, fy = fg(a, b, P, Q, x + h*u3, y + h*v3); g = np.hypot(fx, fy); u4, v4 = fy/g, -fx/g
        xo, yo = x, y
        x += h/6*(u1 + 2*u2 + 2*u3 + u4); y += h/6*(v1 + 2*v2 + 2*v3 + v4)
        f, fx, fy = fg(a, b, P, Q, x, y); g2 = fx*fx + fy*fy
        x -= f*fx/g2; y -= f*fy/g2
        f, fx, fy = fg(a, b, P, Q, x, y); g = np.hypot(fx, fy); nx, ny = fy/g, -fx/g
        ang += np.arctan2(tx*ny - ty*nx, tx*nx + ty*ny); tx, ty = nx, ny
        th[i] = ang
        # closing test: 0 lies between the last two points and the tangent agrees with the first one
        if i > 10 and x*x + y*y < 4*h*h and tx*t0x + ty*t0y > 0.5:
            p0 = -(xo*t0x + yo*t0y); p1 = -(x*t0x + y*t0y); off = abs(-x*t0y + y*t0x)
            if p0 >= 0 and p1 < 0 and off < 0.5*h:
                return (i - 1)*h + h*p0/(p0 - p1), ang - np.arctan2(t0x*ty - t0y*tx, t0x*tx + t0y*ty)
    return -1.0, 0.0

@njit
def run(n, P, Q, h, TS, seed):
    np.random.seed(seed)
    M = len(P); nst = int(TS[-1]/h + 0.5); th = np.empty(nst + 1); a = np.empty(M); b = np.empty(M)
    nT = len(TS); W = np.empty(n); R = np.empty((n, nT)); Ls = np.empty(n); tl = np.empty(n)
    for i in range(n):
        for m in range(M):
            a[m] = np.random.normal(); b[m] = np.random.normal()
        a -= a.mean()
        f, fx, fy = fg(a, b, P, Q, 0.0, 0.0); W[i] = np.hypot(fx, fy)/np.sqrt(M)
        L, turn = trace(a, b, P, Q, h, nst, th); Ls[i] = L; tl[i] = turn
        for j in range(nT):
            T = TS[j]
            if L > 0:
                q = np.floor(T/L); r = (T - q*L)/h; base = q*turn
            else:
                r = T/h; base = 0.0
            k = int(r)
            if k >= nst: k = nst - 1
            R[i, j] = base + th[k] + (r - k)*(th[k + 1] - th[k]) if (L < 0 or (k + 1)*h <= L + h) else base + th[k]
    return W, R, Ls, tl

if __name__ == "__main__":
    n = int(sys.argv[1]); seed = int(sys.argv[2]); M = 300; h = 0.08
    if len(sys.argv) > 4: TS = np.array([16, 32, 64, 96, 128, 192, float(sys.argv[3])]); M = int(sys.argv[4])
    A = 2*np.pi*np.arange(M)/M; t0 = time.time()
    W, R, Ls, tl = run(n, np.cos(A), np.sin(A), h, TS, seed)
    w = W/W.sum()
    print("samples %d, M = %d, h = %.2f, %.0f s; E|grad f| = %.4f (exact 0.8862)" % (n, M, h, time.time() - t0, W.mean()))
    c = Ls > 0
    print("fraction of the nodal length on loops of length <= %g: %.4f;  max | |turning of a loop|/2 pi - 1 | = %.1e;  shortest loop %.3f (theory: L >= 2 pi j_0 = 15.110)"
          % (TS[-1], w[c].sum(), np.abs(np.abs(tl[c])/(2*np.pi) - 1).max() if c.any() else np.nan, Ls[c].min() if c.any() else np.nan))
    def se(v): return np.sqrt(np.sum((w*(v - np.sum(w*v)))**2))
    print("    T     2K(T)      +-        ell(T)     +-      (2K: upper bound, ell: lower bound for lim N/n; simulations in the literature 0.0589)")
    for j, T in enumerate(TS):
        v = np.abs(R[:, j])/T; e = np.where(c & (Ls <= T), 1/np.where(c, Ls, 1.0), 0.0); q = 4*np.pi/(2*np.sqrt(2))
        print("%7.2f  %.5f  %.5f    %.5f  %.5f" % (T, np.sum(w*v)/np.sqrt(2), se(v)/np.sqrt(2), q*np.sum(w*e), q*se(e)))
    np.savez_compressed("a5_turning_%d_%d.npz" % (n, seed), W=W, R=R, Ls=Ls, TS=TS)
