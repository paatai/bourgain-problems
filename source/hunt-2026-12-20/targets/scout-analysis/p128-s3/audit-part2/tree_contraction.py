"""Binary trees: a bound for ALL depths and ALL signs from a one-cell linear programme (audit of PART2.md; makes TREE-ARGUMENT.md quantitative).

Exactly self-similar tree: the cell I (centre x_I, length |I|) has the own gaps x_I +- (a, a+eta)|I| and the children of length rho|I|,
rho = 1/2 - a - eta.  One even function v on the unit cell, v_I(t) = |I| v((t-x_I)/|I|), F(t) = (1/pi) int v(s)/(t-s)^2 ds, F(0) = 1.
v lives on the own gaps and (optionally) on the end gaps (1/2, 1/2+eta/rho) and their mirror images: these are gaps of ancestors.
Phi = sum tau_I Phi_{v_I}.  b_J = sum over the cells I not contained in J of tau_I F_I, beta_J = b_J(x_J), T = max|tau|.  With
  p = F(d), d = a+eta+rho/2 (centre of the child),   l1 = sup |F'| on the child,
  S0 = sum_{K strictly inside I} |F_K(x_I)|,  S2 = sum_{K in the sibling} |F_K(x_J)|,  S1 = |J| sup_J sum_{K in the sibling} |F_K'|:
  L = sup_J |J| sup_J |b_J'| <= T (rho l1 + S1)/(1-rho),
  tau_I = sigma_I - beta_I - D_I, |D_I| <= T S0,   beta_J = (1-p) beta_I + p sigma_I - p D_I + O(L d + T S2),
so for 0 < p <= 1:  sup|beta| <= 1 + T kap1, kap1 = S0 + (d (rho l1+S1)/(1-rho) + S2)/p,  and  T <= 2 + T kappa, kappa = S0 + kap1.
Sharper: b_I(x_J) - b_I(x_I) is a sum over the cells K not contained in I; for the ancestors K of I only the differences F_K(x_J) - F_K(x_I) count,
so d rho l1/(1-rho) may be replaced by W_1 + ... + W_5 + d l1 rho^6/(1-rho), W_k = max |F_K(x_J) - F_K(x_I)|, I at relative level k inside K.
kappa < 1 gives T <= 2/(1-kappa) for every depth and all signs.   The LP minimizes kappa for given p and R >= sup|v'|, sup|F|.
usage: a eta functions-on-own-gaps functions-on-end-gaps "p list" "R list"
"""
import numpy as np, sys, time
from scipy.optimize import linprog
from numpy.polynomial import legendre as Lg

GN, GW = Lg.leggauss(120); GN = (GN + 1) / 2; GW = GW / 2


def cheb(p, x):
    """T_p, T_p', T_p'' by the three-term recurrence (also outside [-1,1])"""
    x = np.asarray(x, float); T0, T1 = np.ones_like(x), x.copy(); D0, D1 = np.zeros_like(x), np.ones_like(x); E0, E1 = np.zeros_like(x), np.zeros_like(x)
    if p == 0: return T0, D0, E0
    for _ in range(p - 1):
        T0, T1, D0, D1, E0, E1 = T1, 2 * x * T1 - T0, D1, 2 * T1 + 2 * x * D1 - D0, E1, 4 * D1 + 2 * x * E1 - E0
    return T1, D1, E1


def psi(p, s):
    """psi_p = s^3 (1-s)^3 T_p(2s-1) and two derivatives"""
    s = np.asarray(s, float); w = s * (1 - s); w1 = 1 - 2 * s; T, D, E = cheb(p, 2 * s - 1); D = 2 * D; E = 4 * E
    B, B1, B2 = w ** 3, 3 * w ** 2 * w1, 6 * w * w1 ** 2 - 6 * w ** 2
    return B * T, B1 * T + B * D, B2 * T + 2 * B1 * D + B * E


SG = (1 - np.cos(np.pi * np.arange(801) / 800)) / 2
NORM = [np.max(np.abs(psi(p, SG)[1])) for p in range(64)]


def pv(p, der, tau):
    """p.v. int_0^1 q(s)/(tau-s) ds, q = psi_p^{(der)}, der = 1, 2"""
    q = psi(p, GN)[der]; qt = psi(p, tau)[der]
    dif = tau[:, None] - GN[None, :]; dif = np.where(np.abs(dif) < 1e-13, 1e-13, dif)
    with np.errstate(divide="ignore", invalid="ignore"):
        lg = np.log(np.abs(tau / (tau - 1)))
    lg = np.where(np.isfinite(lg), lg, 0.0)
    return ((q[None, :] - qt[:, None]) / dif) @ GW + qt * lg


def FdF(p, tau):
    """F and dF/dtau of psi_p"""
    tau = np.asarray(tau, float); F = np.zeros_like(tau); G = np.zeros_like(tau); near = (tau > -.02) & (tau < 1.02); far = ~near
    if near.any(): F[near] = -pv(p, 1, tau[near]) / np.pi; G[near] = -pv(p, 2, tau[near]) / np.pi
    if far.any():
        v = psi(p, GN)[0] * GW; d = tau[far][:, None] - GN[None, :]
        F[far] = (v / d ** 2).sum(1) / np.pi; G[far] = (-2 * v / d ** 3).sum(1) / np.pi
    return F / NORM[p], G / NORM[p]


class Cell:
    def __init__(self, a, eta, No, Ne):
        self.a, self.eta, self.rho = a, eta, .5 - a - eta
        self.gaps = [(a, eta, No)] + ([(.5, eta / self.rho, Ne)] if Ne else [])
        self.n = No + Ne

    def F(self, t):
        """matrices of F and F' at the points t (even functions v)"""
        t = np.asarray(t, float).ravel(); A = np.zeros((t.size, self.n)); B = A.copy(); j = 0
        for al, h, N in self.gaps:
            for p in range(N):
                f, g = FdF(p, (t - al) / h); f2, g2 = FdF(p, (-t - al) / h)
                A[:, j] = f + f2; B[:, j] = (g - g2) / h; j += 1
        return A, B

    def v(self, t):
        t = np.abs(np.asarray(t, float).ravel()); V = np.zeros((t.size, self.n)); G = V.copy(); j = 0
        for al, h, N in self.gaps:
            s = (t - al) / h; ins = (s > 0) & (s < 1)
            for p in range(N):
                y = psi(p, s[ins]); V[ins, j] = h * y[0] / NORM[p]; G[ins, j] = y[1] / NORM[p]; j += 1
        return V, G


def descend(c, l, rho, d, depth):
    """centres and lengths of all cells contained in the cell (c, l), including itself"""
    X, Y = [np.array([c])], [np.array([l])]
    for _ in range(depth):
        x, y = X[-1], Y[-1]; X.append(np.concatenate([x - d * y, x + d * y])); Y.append(np.concatenate([rho * y, rho * y]))
    return np.concatenate(X), np.concatenate(Y)


class Problem:
    def __init__(self, a, eta, No, Ne, depth=7):
        C = self.C = Cell(a, eta, No, Ne); rho = C.rho; self.d = d = a + eta + rho / 2; self.rho = rho; self.eta = eta; self.aa = a
        A0, _ = C.F([0.0, d]); self.A0 = A0
        th = a + eta + rho * SG[::20]; self.dF = C.F(th)[1]                                  # F' on the child
        X, Y = descend(d, rho, rho, d, depth); self.Y = Y
        self.m0 = C.F(X / Y)[0]                                                              # F_K(0), K in the right child
        self.m2 = C.F((d + X) / Y)[0]                                                        # F_K(x_J), K in the left child
        self.m1 = [C.F((t + X) / Y)[1] * (rho / Y)[:, None] for t in (a + eta, a + eta + rho / 4, d, a + eta + .75 * rho, .5)]
        tg = [al + h * SG[::16] for al, h, N in C.gaps]
        self.gg = np.concatenate([C.v(t)[1] for t in tg])
        self.pts = np.concatenate([np.linspace(0, a, 6)] + tg + [np.linspace(a + eta, .5, 25), .5 + eta / rho * SG[::16], np.array([.9, 1., 1.2, 1.5, 2, 3, 5, 9])])
        self.FF = C.F(self.pts)[0]
        # sharper criterion: only the differences F_K(x_J) - F_K(x_I), I at relative level k = 1..5 inside K, J a child of I, are needed
        self.W = []; x, y = np.array([d]), np.array([rho])
        for k in range(1, 6):
            self.W.append(np.concatenate([C.F(x + d * y)[0] - C.F(x)[0], C.F(x - d * y)[0] - C.F(x)[0]]))
            x, y = np.concatenate([x - d * y, x + d * y]), np.concatenate([rho * y, rho * y])

    def parts(self, c):
        rho, d = self.rho, self.d
        p = self.A0[1] @ c; l1 = np.abs(self.dF @ c).max(); S0 = 2 * np.abs(self.m0 @ c).sum(); S2 = np.abs(self.m2 @ c).sum()
        S1 = max(np.abs(m @ c).sum() for m in self.m1)
        kap1 = S0 + (d * (rho * l1 + S1) / (1 - rho) + S2) / p
        W = [np.abs(m @ c).max() for m in self.W]; k1 = S0 + (sum(W) + d * l1 * rho ** 6 / (1 - rho) + d * S1 / (1 - rho) + S2) / p
        kap1 = min(kap1, k1)
        return dict(p=p, l1=l1, S0=S0, S1=S1, S2=S2, W=W, kap1=kap1, kappa=S0 + kap1, L=(rho * l1 + S1) / (1 - rho))

    def solve(self, p, R):
        """variables: c (n), l1, S1, abs values u0 (m0), u2 (m2), u1 (m1, 5 blocks)"""
        n = self.C.n; rho, d = self.rho, self.d; k0 = len(self.m0)
        # only cells with a relevant contribution get their own variable; the sum over the deep levels is included, too
        nv = n + 2 + 2 * k0 + 5 * k0
        cst = np.zeros(nv); cst[n] = d * rho / (1 - rho) / p; cst[n + 1] = d / (1 - rho) / p
        cst[n + 2:n + 2 + k0] = 4.0; cst[n + 2 + k0:n + 2 + 2 * k0] = 1 / p
        from scipy.sparse import lil_matrix, csr_matrix, vstack, hstack, eye
        rows, rhs = [], []
        def block(M, col, k):                                              # +-M c - u <= 0
            U = lil_matrix((M.shape[0], nv - n))
            for i in range(M.shape[0]): U[i, col - n + (i if k else 0)] = -1.0
            U = U.tocsr()
            for s in (1, -1): rows.append(hstack([csr_matrix(s * M), U])); rhs.append(np.zeros(M.shape[0]))
        block(self.dF, n, 0); block(self.m0, n + 2, 1); block(self.m2, n + 2 + k0, 1)
        for j, M in enumerate(self.m1):
            block(M, n + 2 + (2 + j) * k0, 1)
            r = np.zeros((1, nv)); r[0, n + 2 + (2 + j) * k0:n + 2 + (3 + j) * k0] = 1; r[0, n + 1] = -1; rows.append(csr_matrix(r)); rhs.append(np.zeros(1))
        for M in (self.gg, self.FF):
            for s in (1, -1): rows.append(hstack([csr_matrix(s * M), csr_matrix((M.shape[0], nv - n))])); rhs.append(np.full(M.shape[0], R))
        Aeq = np.zeros((2, nv)); Aeq[:, :n] = self.A0
        r = linprog(cst, A_ub=vstack(rows).tocsr(), b_ub=np.concatenate(rhs), A_eq=Aeq, b_eq=[1.0, p],
                    bounds=[(None, None)] * n + [(0, None)] * (nv - n), method="highs")
        return r.x[:n] if r.status == 0 else None


if __name__ == "__main__":
    # self-test of F, F' against a fine quadrature
    from scipy.integrate import quad
    for tau in (-1.3, -.03, -.01, 1.015, 1.4):
        for p in (0, 5, 11):
            I = quad(lambda s: psi(p, np.array([s]))[0][0] / (tau - s) ** 2, 0, 1, limit=400, epsabs=1e-13)[0] / np.pi / NORM[p]
            J = quad(lambda s: -2 * psi(p, np.array([s]))[0][0] / (tau - s) ** 3, 0, 1, limit=400, epsabs=1e-13)[0] / np.pi / NORM[p]
            f, g = FdF(p, np.array([tau])); assert abs(f[0] - I) < 1e-9 and abs(g[0] - J) < 1e-7, (tau, p, f[0] - I, g[0] - J)
    a, eta = float(sys.argv[1]), float(sys.argv[2]); No, Ne = int(sys.argv[3]), int(sys.argv[4])
    P = Problem(a, eta, No, Ne)
    print(f"a={a} eta={eta} rho={P.rho:.3f}, functions: {No} on each own gap, {Ne} on each end gap", flush=True)
    for R in [float(x) for x in sys.argv[6].split(",")]:
        for p in [float(x) for x in sys.argv[5].split(",")]:
            t0 = time.time(); c = P.solve(p, R)
            if c is None: print("  R=%g p=%g: infeasible" % (R, p), flush=True); continue
            q = P.parts(c)
            print("  R=%8g p=%.2f: kappa %.4f (S0 %.4f, S1 %.4f, S2 %.4f, l1 %.4f)  T <= %s   %.1fs" % (R, p, q["kappa"], q["S0"], q["S1"], q["S2"], q["l1"],
                  "%.2f" % (2 / (1 - q["kappa"])) if q["kappa"] < 1 else "-", time.time() - t0), flush=True)
