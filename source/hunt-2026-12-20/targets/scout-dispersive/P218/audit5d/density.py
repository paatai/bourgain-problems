# What does statement (i) of Theorem D mean in numbers? d = 1, V uniform in [-1,1], fraction of sites that are good in the exact sense of Section 1:
#   |G_{B\j}(x,y;E)| <= |eps|^{-1/4} (1+|x-j|+|y-j|)^{8} e^{-8|x-y|} for all x,y in B(j,l)\j,  V_j = v_j(E).
# G is computed with relative accuracy from determinants of intervals (three-term recursions, scaled), 1 - density is compared with |eps|^{1/8}.
import numpy as np
rng = np.random.default_rng(8)

def side(V, E, eps):
    """V: samples x l (sites at distance 1..l from j on one side); log|G(x,y)| for all x <= y (distance from j), and sign-free; returns array samples x l x l"""
    N, l = V.shape; a = V - E[:, None]
    # f_n = det of sites 1..n divided by det of 1..n-1 (ratio), b_n = the same from the outer end
    f = np.empty((N, l)); f[:, 0] = a[:, 0]
    for n in range(1, l): f[:, n] = a[:, n] - eps**2 / f[:, n - 1]
    b = np.empty((N, l)); b[:, -1] = a[:, -1]
    for n in range(l - 2, -1, -1): b[:, n] = a[:, n] - eps**2 / b[:, n + 1]
    lf = np.cumsum(np.log(np.abs(f)), 1); lb = np.cumsum(np.log(np.abs(b[:, ::-1])), 1)[:, ::-1]   # log|det(1..n)|, log|det(n..l)|
    ldet = lf[:, -1]
    left = np.concatenate([np.zeros((N, 1)), lf[:, :-1]], 1); right = np.concatenate([lb[:, 1:], np.zeros((N, 1))], 1)
    G = np.full((N, l, l), -np.inf)
    for x in range(l):
        for y in range(x, l):
            G[:, x, y] = (y - x) * np.log(abs(eps)) + left[:, x] + right[:, y] - ldet
    return G, 1 / b[:, 0]      # G(1,1) = 1/b_1 (signed)

def good_fraction(eps, N, l):
    V = rng.uniform(-1, 1, (N, 2 * l)); Vj = rng.uniform(-1, 1, N); E = Vj.copy()
    for it in range(60):
        g1 = side(V[:, :l], E, eps)[1]; g2 = side(V[:, l:], E, eps)[1]
        E = Vj - eps**2 * (g1 + g2)
    conv = np.abs(E - (Vj - eps**2 * (g1 + g2))) < 1e-12
    n = np.arange(1, l + 1); lim = -0.25 * np.log(abs(eps)) + 8 * np.log(1 + n[:, None] + n[None, :]) - 8 * np.abs(n[:, None] - n[None, :])
    ok = conv.copy()
    for part in (V[:, :l], V[:, l:]):
        G = side(part, E, eps)[0]; ok &= np.all(G <= lim[None], axis=(1, 2))
    return ok.mean()

for eps in (1e-2, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 1e-6, 1e-7, 1e-8):
    with np.errstate(all='ignore'):
        r = [good_fraction(eps, 40000, l) for l in (6, 12, 24)]
    print("eps=%.0e: fraction of bad sites for l = 6, 12, 24: %s;  eps^(1/8) = %.3f" % (eps, ", ".join("%.5f" % (1 - x) for x in r), eps**0.125), flush=True)
