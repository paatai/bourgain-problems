"""Several simple factors, and a group that is not simply connected (auditor's code; sanity check for Lemma 8, (G1), Proposition 10).

Gamma = < (u, u), (v_tau, v_{tau^2}) >  in SL_2 x SL_2,  u = (1 1; 0 1), v_t = (1 0; t 1), tau transcendental.
Gamma is Zariski dense: both projections are dense and no automorphism maps (u, v_tau) to (u, v_{tau^2}), as tr(u v_t) = 2 + t.
phi: tau -> t in F_p.  Prediction of Lemma 8: the image is all of SL(2,p)^2 unless phi kills one fixed element of A; here
the exceptions are t = 0 (projections too small) and t = 1 (image = diagonal, a Goursat-type subgroup).

For every t the script computes
  n1, n2   norm of Av on l^2_0(SL(2,p)) for the two factors,
  N        norm of Av on l^2_0(SL(2,p) x SL(2,p)),
  Nc       the same on the functions invariant under the centre element (-1,-1), i.e. for the central product (type SO(4)).
As 1 is in S_1, the image is everything iff N < 1.  Always max(n1,n2) <= N and Nc <= N.
"""
import os
import sys
import time
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh
from lemma2_exact import sl2_elements, perm_left_inverse

rng = np.random.default_rng(5)
TOL = float(os.environ.get("TOL", "1e-7"))   # residual tolerance; the error of the eigenvalue is quadratic in it


def norm(apply, proj, shape):
    n = int(np.prod(shape))
    A = LinearOperator((n, n), matvec=lambda x: proj(apply(proj(x.reshape(shape)))).ravel(), dtype=np.float64)
    v0 = proj(rng.standard_normal(shape)).ravel()
    return float(abs(eigsh(A, k=1, which="LM", v0=v0, tol=TOL, maxiter=3000, return_eigenvectors=False)[0]))


def orbit(P1, P2, n, e):
    seen = np.zeros(n * n, dtype=bool)
    fr = np.array([e * n + e])
    seen[fr] = True
    while len(fr):
        x, y = fr // n, fr % n
        new = np.unique(np.concatenate([a[x] * n + b[y] for a, b in zip(P1, P2)]))
        fr = new[~seen[new]]
        seen[fr] = True
    return int(seen.sum())


def main(ps):
    for p in ps:
        t0 = time.time()
        E, look, w = sl2_elements(p)
        n = len(E)
        e = int(look[np.array([1, 0, 0, 1]) @ w])
        minus = perm_left_inverse(E, look, w, (-1, 0, 0, -1), p)
        U = [perm_left_inverse(E, look, w, g, p) for g in [(1, 1, 0, 1), (1, -1, 0, 1)]]
        V = {t: [perm_left_inverse(E, look, w, (1, 0, s * t, 1), p) for s in (1, -1)] for t in range(p)}
        rows = []
        for t in range(p):
            P1, P2 = U + V[t], U + V[t * t % p]
            size = orbit(P1, P2, n, e)
            full = size == n * n
            assert full == (t not in (0, 1)), (p, t, size)
            if t == 1:
                assert size == n            # the diagonal subgroup
            if not full:
                rows.append((t, size, None))
                continue
            mean0 = lambda f: f - f.mean()
            n1 = norm(lambda f: (f + sum(f[q] for q in P1)) / 5, mean0, (n,))
            n2 = norm(lambda f: (f + sum(f[q] for q in P2)) / 5, mean0, (n,))
            ap = lambda f: (f + sum(f[a][:, b] for a, b in zip(P1, P2))) / 5
            N = norm(ap, mean0, (n, n))
            inv = lambda f: mean0((f + f[minus][:, minus]) / 2)
            Nc = norm(ap, inv, (n, n))
            assert max(n1, n2) <= N + 1e-5 and Nc <= N + 1e-5 and N < 1 - 1e-4
            rows.append((t, size, (n1, n2, N, Nc)))
        good = [r for r in rows if r[2]]
        print(f"p={p}: |SL(2,p)^2|={n*n}; proper image exactly for t = {[r[0] for r in rows if not r[2]]} (orders {[r[1] for r in rows if not r[2]]})")
        print("    t :  n1     n2     N      Nc")
        for t, _, (a, b, c, d) in good:
            print(f"    {t:2d}: {a:.4f} {b:.4f} {c:.4f} {d:.4f}")
        print(f"    N over the good t: median {np.median([r[2][2] for r in good]):.4f}, max {max(r[2][2] for r in good):.4f}   [{time.time()-t0:.0f}s]", flush=True)
    print("all assertions passed")


if __name__ == "__main__":
    main([int(x) for x in sys.argv[1:]] or [5, 7, 11])
