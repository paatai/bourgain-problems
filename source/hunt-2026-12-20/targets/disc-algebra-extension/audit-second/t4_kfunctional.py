# AI-generated (second audit of P027). The theorem as a statement on K-functionals, solved numerically with certificates.
#
# eps = n^(-1/2).  For F analytic put
#   K (F) = inf { ||F0||_inf + eps sum_k |F1^(k)| : F = F0+F1 }                 (all functions)
#   K+(F) = the same with F0, F1 ANALYTIC.
# Duality:  K+(F) = max |<rho,F>| over ||rho||_1<=1, |rho^(k)|<=eps for k>=0 (up to the choice of rho mod anti-analytic),
#           K (F) = max |<sig,F>| over ||sig||_1<=1, |sig^(k)|<=eps for ALL k.
# If every operator w: A -> X_n, ||w||<=1, w(f)=(rho*f)(s), had an extension of norm <= C (n-independent), then K+ <= C K.
# So K+(F)/K(F) is a lower bound for the extension constant of the pair (A, X_n).
# Here F = F_0 - eps sum_j z^(-4^j) with F_0 from the top singular pair of the lacunary Hankel matrix.
# Solved on the group Z_L (L = 16*4^n) by the primal-dual method; the printed intervals are certified by feasible points.
import numpy as np, sys, time
from math import sqrt
from t3_dual import top_singular

def proj_l1(x, r):
    """projection of x (complex vector) on the ball sum|x| <= r"""
    a = np.abs(x)
    if a.sum() <= r: return x
    s = np.sort(a)[::-1]; c = np.cumsum(s) - r
    k = np.nonzero(s > c / np.arange(1, len(s) + 1))[0][-1]
    th = c[k] / (k + 1)
    return x * np.maximum(1 - th / np.maximum(a, 1e-300), 0)

def solve(F, eps, mask, iters, tau):
    L = len(F); s = 1 / tau
    g = np.zeros(L, complex); gb = g.copy(); sig = np.zeros(L, complex)      # sig: density w.r.t. normalized counting measure
    best_u, best_l, bs = np.inf, 0, None
    for it in range(iters):
        # dual ascent: maximize Re<F-Tg,sig> on the ball mean|sig|<=1
        r = F - np.fft.ifft(gb) * L
        sig = proj_l1(sig + s * r, L)
        c = np.fft.fft(sig) / L                                              # coefficients of sig
        gn = g + tau * np.where(mask, c, 0)
        a = np.abs(gn); gn = gn * np.maximum(1 - tau * eps / np.maximum(a, 1e-300), 0)
        gb = 2 * gn - g; g = gn
        if it % 25 == 24 or it == iters - 1:
            u = np.max(np.abs(F - np.fft.ifft(g) * L)) + eps * np.sum(np.abs(g))
            sc = max(1, np.max(np.abs(c[mask])) / eps, np.mean(np.abs(sig)))
            l = abs(np.vdot(sig, F)) / L / sc
            if u < best_u: best_u = u
            if l > best_l: best_l, bs = l, c / sc
    return best_l, best_u, bs

if __name__ == "__main__":
    nmax = int(sys.argv[1]); iters = int(sys.argv[2])
    print("  n     L      K+(F) in [lower,upper]     K(F) in [lower,upper]    K+/K >=    kernel: |rho^(-4^j)| of the optimal rho, sum_j/sqrt(n)")
    for n in range(2, nmax + 1):
        t0 = time.time()
        L = 16 * 4 ** n; eps = n ** -0.5
        s, u, v, fal, it = top_singular(n, L)
        x = np.zeros(L); x[: 4 ** n] = u; up = np.fft.ifft(x) * L
        x = np.zeros(L); x[L - np.arange(1, 4 ** n + 1)] = v; vm = np.fft.ifft(x) * L
        bad = np.abs(up) < 1e-9 * np.max(np.abs(up))
        F0 = np.where(bad, 0, s * vm / np.where(bad, 1, up))
        c = np.fft.fft(F0) / L
        k = np.fft.fftfreq(L, 1 / L).astype(int); pos = k >= 0
        F = np.fft.ifft(np.where(pos, c, 0)) * L                             # exactly analytic on Z_L
        lp, upb, cp = solve(F, eps, pos, iters, 1.0)
        la, uab, ca = solve(F, eps, np.ones(L, bool), iters, 1.0)
        kap = np.array([abs(cp[L - 4 ** j]) for j in range(1, n + 1)])
        print(f" {n:2d} {L:7d}   [{lp:.4f}, {upb:.4f}]          [{la:.4f}, {uab:.4f}]        {lp/uab:.4f}     {np.array2string(kap, precision=2)}  {kap.sum()/sqrt(n):.3f}   ({time.time()-t0:.0f} s)", flush=True)
