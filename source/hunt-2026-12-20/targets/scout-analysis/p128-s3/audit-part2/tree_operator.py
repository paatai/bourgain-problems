"""Binary trees: norm of an explicit LINEAR interpolation operator for all signs at once (audit of PART2.md; uses tree_contraction.py).

v = one function for the unit cell, chosen by the one-cell LP (minimize R >= sup|v'|, sup|F| subject to kappa <= kappa0 for given p = F(d)).
Interpolation: Phi = sum tau_I Phi_{v_I}, tau = M^{-1} sigma, M_{JI} = F_I(x_J).  For a tree with J levels the exact value of
   N(J) = sup over all signs sigma and all grid points theta of max(|Re Phi(theta)|, |Im Phi(theta)|) = max_theta max(||F(theta) M^{-1}||_1, ||v'(theta) M^{-1}||_1)
is an upper bound (up to the grid) for the interpolation constant C of the tree, without any search for bad signs.
A priori bound for every depth: N <= max(T G, 1 + T kap1 + T A), T = 2/(1-kappa), G = sup_theta sum_I |v_I'(theta)|,
A = sup_theta sum_I |F_I(theta) - 1{I not in K(theta)} F_I(x_{K(theta)})|, K(theta) = the smallest cell K with theta in K or in its end gaps.
usage: a eta No Ne "p list" "kappa0 list" Jmax
"""
import numpy as np, sys, time
from scipy.interpolate import CubicSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, lil_matrix, hstack, vstack
from tree_contraction import Problem, SG, GN, GW, psi, NORM
import lp_core


def solve_R(P, p, kap0):
    """minimize R subject to kappa(p) <= kap0"""
    n = P.C.n; rho, d = P.rho, P.d; k0 = len(P.m0); nv = n + 2 + 7 * k0 + 6; iR = nv - 1; iW = nv - 6
    rows, rhs = [], []
    def block(M, col, k):
        U = lil_matrix((M.shape[0], nv - n))
        for i in range(M.shape[0]): U[i, col - n + (i if k else 0)] = -1.0
        U = U.tocsr()
        for s in (1, -1): rows.append(hstack([csr_matrix(s * M), U])); rhs.append(np.zeros(M.shape[0]))
    block(P.dF, n, 0); block(P.m0, n + 2, 1); block(P.m2, n + 2 + k0, 1)
    for j, M in enumerate(P.m1):
        block(M, n + 2 + (2 + j) * k0, 1)
        r = np.zeros((1, nv)); r[0, n + 2 + (2 + j) * k0:n + 2 + (3 + j) * k0] = 1; r[0, n + 1] = -1; rows.append(csr_matrix(r)); rhs.append(np.zeros(1))
    for k in range(5): block(P.W[k], iW + k, 0)
    r = np.zeros((1, nv)); r[0, n] = d * rho ** 6 / (1 - rho) / p; r[0, n + 1] = d / (1 - rho) / p; r[0, iW:iW + 5] = 1 / p
    r[0, n + 2:n + 2 + k0] = 4.0; r[0, n + 2 + k0:n + 2 + 2 * k0] = 1 / p; rows.append(csr_matrix(r)); rhs.append(np.array([kap0]))
    block(P.gg, iR, 0); block(P.FF, iR, 0)
    cst = np.zeros(nv); cst[iR] = 1
    Aeq = np.zeros((2, nv)); Aeq[:, :n] = P.A0
    r = linprog(cst, A_ub=vstack(rows).tocsr(), b_ub=np.concatenate(rhs), A_eq=Aeq, b_eq=[1.0, p], bounds=[(None, None)] * n + [(0, None)] * (nv - n), method="highs")
    return (r.x[:n], r.x[-1]) if r.status == 0 else (None, None)


class Fun:
    """F, v' of the chosen v: spline for |t| <= 4, moments beyond"""
    def __init__(self, P, c):
        kn = [np.linspace(-4, 4, 1601)]
        for al, h, N in P.C.gaps:
            for s in (1, -1): kn.append(s * (al + h * (1 - np.cos(np.pi * np.arange(301) / 300)) / 2))
            for e in (al, al + h):
                for s in (1, -1):
                    z = 10.0 ** np.linspace(-6, -1, 60); kn += [s * e + z, s * e - z]
        kn = np.unique(np.round(np.concatenate(kn), 12)); kn = kn[np.concatenate([[True], np.diff(kn) > 1e-7])]
        self.F1 = CubicSpline(kn, P.C.F(kn)[0] @ c)
        self.gap = P.C.gaps; self.c = c; self.P = P
        tk = np.unique(np.concatenate([al + h * (1 - np.cos(np.pi * np.arange(401) / 400)) / 2 for al, h, N in P.C.gaps]))
        self.V1 = CubicSpline(tk, P.C.v(tk)[1] @ c); self.lo = [(al, al + h) for al, h, N in P.C.gaps]
        nodes = np.concatenate([al + h * GN for al, h, N in P.C.gaps]); w = np.concatenate([h * GW for al, h, N in P.C.gaps]); val = P.C.v(nodes)[0] @ c
        self.mom = [2 * (2 * k + 1) * (w * val * nodes ** (2 * k)).sum() / np.pi for k in range(8)]
    def F(self, t):
        out = np.zeros_like(t); near = np.abs(t) <= 4; out[near] = self.F1(t[near]); u = 1 / t[~near] ** 2; s = np.zeros_like(u)
        for k in range(7, -1, -1): s = s * u + self.mom[k]
        out[~near] = s * u; return out
    def g(self, t):
        s = np.abs(t); out = np.zeros_like(t)
        for lo, hi in self.lo:
            q = (s > lo) & (s < hi); out[q] = self.V1(s[q]) * np.sign(t[q])
        return out


def tree(J, d, rho):
    X, Y, Z = [np.zeros(1)], [np.ones(1)], [np.zeros(1, int)]
    for j in range(1, J):
        x, y = X[-1], Y[-1]; X.append(np.stack([x - d * y, x + d * y], 1).ravel()); Y.append(np.repeat(rho * y, 2)); Z.append(np.full(2 ** j, j))
    return np.concatenate(X), np.concatenate(Y), np.concatenate(Z)


CH = (1 - np.cos(np.pi * np.arange(1, 121) / 120)) / 2


def multi(eta, rho, kmax):
    """distances s to the outer end of an own gap (unit cell): Chebyshev grids on (0, eta rho^k), k = 0..kmax; they resolve the end gaps of all descendants"""
    return np.unique(np.concatenate([eta * rho ** k * CH for k in range(kmax + 1)]))


def grid(X, Y, Z, J, a, eta, rho):
    """right half of the line (the tree is symmetric): core, own gaps, child intervals, end gap of the root"""
    out = [.5 + multi(eta / rho, rho, min(J, 6)), [.5, .9, 1.2, 2., 4.]]
    for z in range(J):
        q = (Z == z) & (X >= -1e-12); s = multi(eta, rho, min(J - 1 - z, 6))
        tg = np.concatenate([[0, .5 * a, a, a + eta], a + eta - s, a + eta + rho * np.array([.06, .2, .4, .6, .8, .94])])
        out += [(X[q][:, None] + Y[q][:, None] * tg).ravel(), (X[q][:, None] - Y[q][:, None] * tg).ravel()]
    th = np.concatenate(out); return th[th >= 0]


def operator_norm(f, J, P, want=False):
    a, eta, rho, d = P.aa, P.eta, P.rho, P.d; X, Y, Z = tree(J, d, rho); n = len(X)
    M = f.F(((X[:, None] - X[None, :]) / Y[None, :]).ravel()).reshape(n, n); Mi = np.linalg.inv(M)
    th = grid(X, Y, Z, J, a, eta, rho); nf = ng = 0.0; arg = None
    for i in range(0, len(th), 2000):
        t = ((th[i:i + 2000, None] - X[None, :]) / Y[None, :]); sh = t.shape
        q = np.abs(f.F(t.ravel()).reshape(sh) @ Mi).sum(1); nf = max(nf, q.max()); q2 = np.abs(f.g(t.ravel()).reshape(sh) @ Mi).sum(1); ng = max(ng, q2.max())
    return n, np.abs(Mi).sum(1).max(), nf, ng


def apriori(f, P, kap1, kappa, depth=10, lev=4):
    """G and A on a tree with `depth` levels around cells of level lev (all shapes of the path to the root)"""
    a, eta, rho, d = P.aa, P.eta, P.rho, P.d; X, Y, Z = tree(depth, d, rho); G = A = 0.0
    s = multi(eta, rho, 3)                    # distance to the outer end of the own gap
    for idx in np.nonzero(Z == lev)[0]:
        for side in (1, -1):
            x0, y0 = X[idx], Y[idx]; th = np.concatenate([x0 + side * y0 * np.linspace(0, a, 5), x0 + side * y0 * (a + eta - s)])
            # smallest cell K_m in the chain of descendants at the outer end with distance <= (eta/rho)|K_m|; for the core: the cell itself
            xk = np.full(len(th), x0); yk = np.full(len(th), y0); m = np.zeros(len(th), int)
            c, l, k = x0, y0, 0
            while lev + k + 1 < depth:
                c, l = (c + side * d * l, rho * l) if k == 0 else (c - side * d * l, rho * l); k += 1
                dist = np.concatenate([np.full(5, 9e9), y0 * s]); q = dist <= eta / rho * l * (1 + 1e-12); xk[q] = c; yk[q] = l; m[q] = k
            for i in range(0, len(th), 16):
                t = th[i:i + 16, None]; FT = f.F(((t - X) / Y).ravel()).reshape(-1, len(X)); FK = f.F(((xk[i:i + 16, None] - X) / Y).ravel()).reshape(-1, len(X))
                inside = np.abs(X[None, :] - xk[i:i + 16, None]) < yk[i:i + 16, None] / 2 * (1 - 1e-9); inside &= (Y[None, :] <= yk[i:i + 16, None] * (1 + 1e-9))
                A = max(A, np.abs(FT - np.where(inside, 0.0, FK)).sum(1).max()); G = max(G, np.abs(f.g(((t - X) / Y).ravel()).reshape(-1, len(X))).sum(1).max())
    T = 2 / (1 - kappa); return G, A, T, max(T * G, 1 + T * kap1 + T * A)


def delta(J, P):
    X, Y, Z = tree(J, P.d, P.rho); a, h = [], []
    for s in (1, -1):
        lo = X + s * Y * P.aa; hi = X + s * Y * (P.aa + P.eta); a += list(np.minimum(lo, hi)); h += list(Y * P.eta)
    e = P.eta / P.rho; a += [-.5 - e, .5]; h += [e, e]; D, H = lp_core.metric(np.array(a), np.array(h), X)
    return min(D.min() if len(X) > 1 else np.inf, 2 * H.min())


if __name__ == "__main__":
    a, eta = float(sys.argv[1]), float(sys.argv[2]); No, Ne = int(sys.argv[3]), int(sys.argv[4]); ps = [float(x) for x in sys.argv[5].split(",")]
    ks = [float(x) for x in sys.argv[6].split(",")]; Jm = int(sys.argv[7]); P = Problem(a, eta, No, Ne)
    print(f"a={a} eta={eta} rho={P.rho:.3f}, functions: {No} per own gap, {Ne} per end gap", flush=True); best = None
    for p in ps:
        for k in ks:
            c, R = solve_R(P, p, k)
            if c is None: continue
            f = Fun(P, c); n6 = operator_norm(f, 6, P); v = max(n6[2], n6[3])
            print("  p=%.2f kappa0=%.2f: R=%.1f, N(6)=%.1f" % (p, k, R, v), flush=True)
            if best is None or v < best[0]: best = (v, p, k, c, R)
    v, p, k, c, R = best; q = P.parts(c); f = Fun(P, c)
    print("best: p=%.2f kappa=%.3f R=%.1f; S0 %.4f S1 %.4f S2 %.4f l1 %.4f" % (p, q["kappa"], R, q["S0"], q["S1"], q["S2"], q["l1"]), flush=True)
    t = np.array([.05, .13, .21, .4, .56, .9, 3.5, 4.5, 20.]); print("spline and moment check: %.1e" % np.abs(f.F(t) - P.C.F(t)[0] @ c).max())
    print("levels  points  delta  4pi/delta  max|tau|   N_Re     N_Im   (exact sup over ALL signs)", flush=True)
    for J in range(1, Jm + 1):
        t0 = time.time(); n, T, nf, ng = operator_norm(f, J, P); dl = delta(J, P) if J <= 7 else np.nan
        print("%4d   %5d   %.3f  %6.2f   %6.3f   %7.2f  %7.2f   %.0fs" % (J, n, dl, 4 * np.pi / dl, T, nf, ng, time.time() - t0), flush=True)
    if q["kappa"] < 1:
        G, A, T, N = apriori(f, P, q["kap1"], q["kappa"]); print("a priori, every depth and all signs: T <= %.3f, G = %.1f, A = %.1f, N <= %.1f" % (T, G, A, N), flush=True)
