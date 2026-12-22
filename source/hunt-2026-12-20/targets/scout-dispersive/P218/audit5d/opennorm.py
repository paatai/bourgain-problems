# Audit of Lemma 16: the norms of Y_m and T_m computed with majorants from the true matrices Phi, U of Lemma 14 (one ring, true random V), p = 1, lam = 1.
# Norm: s_j = Z = (1/100) log(1/r), radii r^2 (y), r/w(x) (z_x), rho_j = r^{4/3}. Test: log|.|/log r for r -> 0 against the exponents 1.2933, 0.6267, 0.97, 1.3133,
# for w = 1 and w = w_m, and the size of T_m against r^{-2} e^{-ell'}.
import numpy as np
from lemma14 import ring, goodset, opening
rng = np.random.default_rng(2)

def one(d, a, R, ellin, ell, eps, p0, kap, seed):
    rng = np.random.default_rng(seed)
    X, D = ring(d, a, R - 1); n = len(X); rad = np.abs(X).sum(1)
    cand = np.where((rad > a + ellin) & (rad < R - ell))[0]
    V = rng.uniform(-1, 1, n)
    S, _ = goodset(V, D, eps, 1.0, p0, kap, cand)
    o = opening(V, D, eps, S); S = o['S']; Rr = o['R']
    Phi = np.abs(o['Phi']); U = np.abs(o['U']); UmI = o['U'].copy(); UmI[Rr, np.arange(len(Rr))] -= 1; UmI = np.abs(UmI)
    core = rad < R - ell
    w = np.array([1.0 if core[x] else np.exp(D[x, core].min()) for x in range(n)])
    distS = D[:, S].min(1)
    print("d=%d ring %d..%d, %d sites, |S'|=%d, eps=%.0e, max w = %.1e, min_x dist(edge,S') = %d; w(x) <= exp(dist(x,S')): %s"
          % (d, a, R - 1, n, len(S), eps, w.max(), min(distS[(rad == R - 1) | (rad == a)]), bool(np.all(w <= np.exp(distS) * (1 + 1e-12)))))
    prev = None
    for r in (1e-10, 1e-20, 1e-40, 1e-80, 1e-120):
        out = []
        for ww in (np.ones(n), w):
            Zf = r**-0.01; rho = r**(4 / 3); ze = np.sqrt(rho + r * r) * Zf; dze = 0.5 / np.sqrt(rho - r * r) * Zf
            A = Phi.sum(1) * ze + U @ (r / ww[Rr])
            dy = max(2 * (A**3)[:, None] * Phi * dze * 2 for _ in (0,)).sum(0).max()
            dth = (2 * 2 * (A**3)[:, None] * Phi * ze).sum(0).max() / r**2
            dz = ((2 * (A**3)[:, None] * U).sum(0) * ww[Rr]).max() / r
            dzz = ((U.T * (4 * A**2)[None, :]) @ U * np.outer(ww[Rr], ww[Rr])).max()
            # T: x at the two edges, x' the neighbour outside; w(x') = e w(x) at the outer edge, 1 at the inner edge
            Tm = 0
            for x in np.where((rad == R - 1) | (rad == a))[0]:
                wx = ww[x] * (np.e if (rad[x] == R - 1 and ww.max() > 1) else 1.0); zp = r / wx
                sj = Phi[x] * ze; sy = UmI[x] / ww[Rr] * r
                Tm = max(Tm, 2 * eps * max((Phi[x] * dze).max() * zp, (sj * zp).max() / r**2, (sj.sum() + sy.sum()) * wx / r, (UmI[x] * ww[Rr] * wx).max()))
            out.append((dy, dth, dz, dzz, Tm))
        L = np.log(np.array(out)) / np.log(r)
        print("   r=%.0e: exponents (w=1 | w=w_m): dy %.3f|%.3f  dtheta %.3f|%.3f  dz %.3f|%.3f  dzdz %.3f|%.3f ;  |T_m| r^2 e^{ell'}: %.1e|%.1e (ell' = %d)"
              % ((r,) + tuple(x for q in range(4) for x in (L[0, q], L[1, q])) + tuple(out[i][4] * r**2 * np.exp(min(distS[(rad == R - 1) | (rad == a)])) for i in (0, 1)) + (min(distS[(rad == R - 1) | (rad == a)]),)), flush=True)

if __name__ == "__main__":
    print("claimed exponents: dy 1.2933, dtheta 0.6267, dz 0.9700, dzdz 1.3133 (up to constants, which are visible for large r)")
    one(1, 5, 80, 12, 25, 1e-4, 1, 5.0, 1)
    one(1, 5, 120, 20, 40, 1e-5, 1, 7.0, 2)
    one(2, 4, 17, 3, 6, 1e-4, 2, 4.0, 3)
