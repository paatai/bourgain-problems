"""Sanity check (NOT part of the proof) of the limit identity used in CONSTRUCTOR.md, Lemma 3:

  lim_{X->oo} X^{-(n+2)/4} ||K_v||_p = M^{-n} ||Phi||_p (sum_{l mod M} |S_M(l)|^p)^{1/p},
  v_k = phi(k/X) 1_{M|k},   K_v(x) = sum_m v(|m|^2) e(m.x),  p = 2n/(n-2).

The ratio  [||K_v||_p for modulus M] / [||K_v||_p for modulus 1]  must then converge to
  M^{-n} (sum_l |S_M(l)|^p)^{1/p}        (the constant ||Phi||_p cancels).
The same is done for K_v(0): ratio -> N_M/M^n.
n = 3 (p = 6) and n = 4 (p = 4): p is an even integer and K_v is real, so |K_v|^p is a trigonometric
polynomial of degree <= p*max|m_i| in each variable, and a grid with more points per axis integrates it exactly.
"""
import numpy as np

def phi(t):
    out = np.zeros_like(t, dtype=float)
    ok = (t > 1) & (t < 2)
    out[ok] = np.exp(-1.0/((t[ok]-1)*(2-t[ok])))
    return out

def norms(n, X, M, L):
    fr = np.fft.fftfreq(L, 1.0/L).round().astype(int)
    grids = np.meshgrid(*([fr]*n), indexing='ij', sparse=True)
    Q = sum(g.astype(np.int64)**2 for g in grids)
    w = phi(Q/float(X))
    if M > 1:
        w = w*(Q % M == 0)
    K = np.fft.fftn(w).real
    p = 2*n//(n-2)
    return (np.mean(np.abs(K)**p))**(1.0/p), w.sum()

def local(n, M):
    g = np.indices((M,)*n).reshape(n, -1)
    ind = ((g**2).sum(0) % M == 0).astype(float).reshape((M,)*n)
    S = np.fft.fftn(ind)
    p = 2*n/(n-2)
    return (np.sum(np.abs(S)**p))**(1/p)/M**n, ind.sum()/M**n

for n, cases, Xs in [(3, [3, 9, 5], [100, 400, 1000]), (4, [3, 5], [30, 60, 100])]:
    p = 2*n//(n-2)
    for X in Xs:
        mmax = int(np.floor(np.sqrt(2*X)))
        L = p*mmax + 1
        L += L % 2
        base = norms(n, X, 1, L)
        for M in cases:
            a = norms(n, X, M, L)
            loc = local(n, M)
            print(f"n={n} p={p} X={X} grid={L}^{n} M={M}: ||K||_p ratio {a[0]/base[0]:.5f} (limit {loc[0]:.5f});"
                  f"  K(0) ratio {a[1]/base[1]:.5f} (limit {loc[1]:.5f})", flush=True)
