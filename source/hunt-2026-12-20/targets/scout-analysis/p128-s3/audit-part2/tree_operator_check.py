"""Independent check of tree_operator.py: assemble v = sum tau_I v_I for given signs, integrate v(t)/(x-t)^2 over the gaps of the tree by composite
Gauss quadrature and compare with the prescribed signs; also supp v inside the gaps, |v'| <= N, |v| <= N dist(.,E), and |F| <= N at points of the filled part."""
import numpy as np
from tree_contraction import Problem
from tree_operator import solve_R, Fun, tree, operator_norm
q, w = np.polynomial.legendre.leggauss(40); q = (q + 1) / 2; w = w / 2
for a, eta, p, k in ((.1, .1, .4, .7), (.05, .2, .3, .3)):
    P = Problem(a, eta, 12, 12); c, R = solve_R(P, p, k); f = Fun(P, c); rho, d = P.rho, P.d
    for J in (3, 5):
        X, Y, Z = tree(J, d, rho); n = len(X); rng = np.random.default_rng(J)
        M = f.F(((X[:, None] - X[None, :]) / Y[None, :]).ravel()).reshape(n, n)
        lo = np.concatenate([X + Y * a, X - Y * (a + eta), [.5, -.5 - eta / rho]]); hi = np.concatenate([X + Y * (a + eta), X - Y * a, [.5 + eta / rho, -.5]])
        o = np.argsort(lo); assert np.all(hi[o][:-1] <= lo[o][1:] + 1e-12)                                       # the gaps are disjoint
        # every gap is cut into pieces, graded towards both ends down to the size of the smallest cells
        cut = np.unique(np.concatenate([[0, 1], .5 ** np.arange(1, 18), 1 - .5 ** np.arange(1, 18)]))
        T = np.concatenate([l + (h - l) * (u + (v - u) * q) for l, h in zip(lo, hi) for u, v in zip(cut[:-1], cut[1:])])
        W = np.concatenate([(h - l) * (v - u) * w for l, h in zip(lo, hi) for u, v in zip(cut[:-1], cut[1:])])
        dist = np.concatenate([np.minimum(t - l, h - t) for l, h in zip(lo, hi) for t in [np.concatenate([l + (h - l) * (u + (v - u) * q) for u, v in zip(cut[:-1], cut[1:])])]])
        rel = (T[:, None] - X[None, :]) / Y[None, :]
        V = (P.C.v(rel.ravel())[0] @ c).reshape(rel.shape) * Y[None, :]; G = (P.C.v(rel.ravel())[1] @ c).reshape(rel.shape) * np.where(rel > 0, 1.0, -1.0)
        nn, Tm, nf, ng = operator_norm(f, J, P); N = max(nf, ng); err = 0; mf = mg = mv = 0
        free = np.concatenate([(X[Z == J - 1][:, None] + s * Y[Z == J - 1][:, None] * (a + eta + rho * np.array([.1, .3, .5, .7, .9]))).ravel() for s in (1, -1)])
        for trial in range(20):
            sg = rng.choice([-1.0, 1.0], n) if trial else (-1.0) ** Z; tau = np.linalg.solve(M, sg); v = V @ tau
            Fx = ((W * v)[None, :] / (X[:, None] - T[None, :]) ** 2).sum(1) / np.pi; err = max(err, np.abs(Fx - sg).max())
            mf = max(mf, np.abs(((W * v)[None, :] / (free[:, None] - T[None, :]) ** 2).sum(1) / np.pi).max()); mg = max(mg, np.abs(G @ tau).max()); mv = max(mv, (np.abs(v) / dist).max())
        print("a=%g eta=%g, %d levels, 20 sign patterns: max |Re Phi(x) - sigma(x)| = %.1e;  N = %.1f;  max|v'| = %.1f, max|v|/dist = %.1f, max|Re Phi| on the filled part = %.1f"
              % (a, eta, J, err, N, mg, mv, mf), flush=True)
