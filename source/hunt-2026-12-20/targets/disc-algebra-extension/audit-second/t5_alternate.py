# AI-generated (second audit of P027). Alternating maximization of the ratio  K+(F)/K(F)  (see t4_kfunctional.py):
# a certified lower bound for  sup { inf ||extension|| : ||w: A -> X|| <= 1 },  X = L^inf(G) with sup norm and eps^(-1) L^2 norm.
#  step A: F given -> best kernel rho (||rho||_1<=1, |rho^(k)|<=eps for k>=0), value K+(F)
#  step B: rho given -> best F = P_+ F0 : maximize |<rho,F>| / ( ||F0||_inf + eps sum_{k<0}|F0^(k)| )
# Every printed ratio is certified by the feasible pair (rho, F0): it uses only  <rho, P_+F0>  and the two norms.
import numpy as np, sys, time
from math import sqrt
from t3_dual import top_singular
from t4_kfunctional import proj_l1, solve

def stepB(rc, eps, neg, c, iters, F0):
    """min ||sig||_1 s.t. sig^ = rc on k>=0, |sig^(k)|<=c for k<0; returns the best F0 (||F0||_inf<=1) for the certified ratio"""
    L = len(rc); tau = 1.0; s = 1.0
    sc = np.where(neg, 0, rc); sb = sc.copy(); best = 0; bF = F0
    base = np.where(neg, 0, rc)
    for it in range(iters):
        F0 = F0 + s * np.fft.ifft(sb) * L
        F0 = F0 / np.maximum(1, np.abs(F0))
        cF = np.fft.fft(F0) / L
        n1 = sc - tau * cF
        a = np.abs(n1); n1 = np.where(neg, n1 * np.minimum(1, c / np.maximum(a, 1e-300)), base)
        sb = 2 * n1 - sc; sc = n1
        if it % 20 == 19:
            val = abs(np.vdot(base, np.where(neg, 0, cF)))
            r = val / (np.max(np.abs(F0)) + eps * np.sum(np.abs(cF[neg])))
            if r > best: best, bF = r, F0.copy()
    l1 = np.mean(np.abs(np.fft.ifft(sc) * L))
    return best, bF, l1

if __name__ == "__main__":
    ns = [int(t) for t in sys.argv[1].split(",")]; rounds = int(sys.argv[2]); iters = int(sys.argv[3]); cc = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
    print("eps = cc/sqrt(n), cc =", cc)
    for n in ns:
        t0 = time.time(); L = 8 * 4 ** n; eps = cc * n ** -0.5
        k = np.fft.fftfreq(L, 1 / L).astype(int); pos = k >= 0; neg = ~pos
        s, u, v, fal, it = top_singular(n, L)
        x = np.zeros(L); x[: 4 ** n] = u; up = np.fft.ifft(x) * L
        x = np.zeros(L); x[L - np.arange(1, 4 ** n + 1)] = v; vm = np.fft.ifft(x) * L
        bad = np.abs(up) < 1e-9 * np.max(np.abs(up))
        F0 = np.where(bad, 0, s * vm / np.where(bad, 1, up)); F0 /= np.max(np.abs(F0))
        out = []
        for r in range(rounds):
            cF = np.fft.fft(F0) / L
            F = np.fft.ifft(np.where(pos, cF, 0)) * L
            den = np.max(np.abs(F0)) + eps * np.sum(np.abs(cF[neg]))
            lp, upb, cr = solve(F, eps, pos, iters, 1.0)
            ra = lp / den
            t = max(1.0, ra)
            rb, F0n, l1 = stepB(cr, eps, neg, eps * t, iters, F0.copy())
            out.append((float(round(ra, 3)), float(round(rb, 3))))
            if rb > ra: F0 = F0n
        kap = np.array([abs(cr[L - 4 ** j]) for j in range(1, n + 1)])
        own = max(1, np.max(np.abs(cr[neg])) / eps)
        print(f" n={n} L={L} ratios (A,B) per round: {out}\n     last kernel: |rho^(-4^j)|/eps = {np.array2string(kap/eps, precision=2)}; norm of the extension rho* itself {own:.3f}; ({time.time()-t0:.0f} s)", flush=True)
