"""AI-generated (second audit of P027). Small analogue on the true circle T (t4-t6 work on a discrete circle Z_L and prove nothing about T).

X_eps = C(T) with the norm max(||g||_inf, ||g||_2/eps);  w(f) = sum_{0<=k<=D} m_k f^(k) z^k.   (eps^2 = 1/n in the paper)
(1) ||w: A -> X_eps|| <= max(||p||_1, max|m_k|/eps) for every trigonometric polynomial p with p^(k) = m_k (0<=k<=D), p^(k) = 0 (k>D).
(2) every extension V has ||V|| >= |sum_{0<=k<=D} g^(k) m_k| / (||g||_inf + eps sum_{k<0}|g^(k)|) for every trigonometric polynomial g:
    F = g - sum_{k<0} g^(k) z^k is in A, w-average Phi(F) = sum_{0<=k<=D} g^(k) m_k, |Phi(g)| <= ||V|| ||g||_inf, |Phi(z^k)| <= eps ||V||.
Alternating maximization of (2)/(1); p has frequencies in [-d,D], g in [-d,d].  The final numbers use only (1), (2) and
  ||p||_1 <= mean|p|/(1-(pi d/M)^2),  ||g||_inf <= max|g|/cos(pi d/M)   on M equidistant points (as in audit/verify_small_analogue.py).
usage: t10_circle.py eps D0 levels seeds rounds iters
"""
import sys, time
import numpy as np
from t4_kfunctional import proj_l1

def fr(L): return np.fft.fftfreq(L, 1 / L).astype(int)
def f2(c): return np.fft.ifft(c) * len(c)

def stepA(F, eps, D, d, it):                      # F: coefficients (0..D) on Z_L; returns feasible p
    L = len(F); k = fr(L); mid = (k >= 0) & (k <= D); free = (k > D) | (k < -d); S = mid | free
    Ff = f2(F); h = np.zeros(L, complex); hb = h.copy(); sg = h.copy()
    for i in range(it):
        sg = proj_l1(sg + Ff - f2(hb), L); c = np.fft.fft(sg) / L
        hn = np.where(S, h + c, 0); a = np.abs(hn)
        hn = np.where(mid, hn * np.maximum(1 - eps / np.maximum(a, 1e-300), 0), hn); hb = 2 * hn - h; h = hn
    c = np.where(free, 0, c); return c / max(np.abs(f2(c)).mean(), np.abs(c[mid]).max() / eps)

def stepB(p, eps, D, d, cc, it, g):               # p feasible; returns g (coefficients in [-d,d])
    L = len(p); k = fr(L); neg = (k < 0) & (k >= -d); fix = (k >= 0) & (k <= d); base = np.where((k >= 0) & (k <= D), p, 0)
    G = f2(g); sc = base.copy(); sb = sc.copy(); best = (0, g)
    for i in range(it):
        G = G + f2(sb); G = G / np.maximum(1, np.abs(G)); cG = np.fft.fft(G) / L; n1 = sc - cG; a = np.abs(n1)
        n1 = np.where(fix, base, np.where(neg, n1 * np.minimum(1, cc / np.maximum(a, 1e-300)), n1)); sb = 2 * n1 - sc; sc = n1
        if i % 50 == 49:
            q = np.where(neg | fix, cG, 0); v = value(p, q, eps, D)
            if v > best[0]: best = (v, q)
    return best

def value(p, g, eps, D):
    k = fr(len(p)); m = (k >= 0) & (k <= D)
    return abs(np.vdot(p[m], g[m])) / (np.abs(f2(g)).max() + eps * np.abs(g[k < 0]).sum())

def verify(p, g, eps, D, d):                      # rigorous up to rounding
    k = fr(len(p)); M = 256 * d; s = (np.abs(k) <= d)
    def big(c):
        z = np.zeros(M, complex); z[k[s] % M] = c[s]; return z
    P, Gc = big(p), big(g); K = fr(M); m = (K >= 0) & (K <= D)
    assert np.abs(P[K > D]).max() == 0
    l1 = np.abs(f2(P)).mean() / (1 - (np.pi * d / M) ** 2); sup = np.abs(f2(Gc)).max() / np.cos(np.pi * d / M)
    up = max(l1, np.abs(P[m]).max() / eps); lo = abs(np.vdot(P[m], Gc[m])) / (sup + eps * np.abs(Gc[K < 0]).sum())
    return lo / up, up, lo

def dil(c, r):                                    # z -> z^r, grid r times finer
    L = len(c); k = fr(L); o = np.zeros(r * L, complex); o[(r * k) % (r * L)] = c; return o

def climb(g, eps, D, d, rounds, it):
    L = len(g); k = fr(L); best = (0, None, g); hist = []
    for r in range(rounds):
        F = np.where((k >= 0) & (k <= D), g, 0); p = stepA(F, eps, D, d, it); v = value(p, g, eps, D)
        if v > best[0]: best = (v, p, g)
        v, g2 = stepB(p, eps, D, d, eps * max(1, v), it, g)
        if v > best[0]: best = (v, p, g2)
        g = g2; hist.append(best[0])
        if r > 4 and hist[-1] - hist[-4] < 3e-4: break
    return best

if __name__ == "__main__":
    eps, D0, lev, seeds, rounds, it = float(sys.argv[1]), *map(int, sys.argv[2:7]); rng = np.random.default_rng(2)
    print(f"eps={eps} (1/eps^2 = {eps**-2:.2f})", flush=True); g = None; D = D0
    for l in range(lev):
        t0 = time.time(); d = 2 * D; L = 8 * d; k = fr(L); st = []
        if g is not None: st.append(dil(g, 2))
        for s in range(seeds if l == 0 else 2):
            z = np.zeros(L, complex); J = int(rng.integers(2, 9)); fz = rng.choice(np.arange(-D, D + 1), J)
            z[fz % L] = (rng.normal(size=J) + 1j * rng.normal(size=J)); z /= np.abs(f2(z)).max()
            st.append(z if g is None else dil(g, 2) + 0.2 * z)
        res = sorted((climb(x, eps, D, d, rounds, it) for x in st), key=lambda t: -t[0]); v, p, g = res[0]
        q = verify(p, g, eps, D, d)
        print(f"  D={D:4d} d={d:4d}: quotient on T >= {q[0]:.4f}  (||w|| <= {q[1]:.4f}, every extension >= {q[2]:.4f}); starts {[round(float(r[0]), 3) for r in res[:6]]}  {time.time()-t0:.0f} s", flush=True)
        np.savez_compressed(f"t10_eps{eps}_D{D}.npz", p=p, g=g); D *= 2
