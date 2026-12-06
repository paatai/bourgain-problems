"""KILLER check (b): primal test of Lemma 1 (weak duality) for truncated Family A.

Truncated set E_J = {1} U {e^{+-i 2^-j (1+k/N)}: 1<=j<=J, 0<=k<=N}; gamma = 2^-J, beta = 1.
Primal problem: phi = D_tau u, odd, continuous, piecewise polynomial (degree d) on the pieces
  [0,gamma], the N*J gaps inside (gamma,1), and [1,pi];
  constraints: mean of phi on every gap inside (gamma,1) equals 1 (data F' = sign on the s-support);
  minimize M = max(||phi||_inf, ||phi~||_inf) (evaluated on a grid; post-checked on a finer grid).
If Lemma 1 is right: every feasible phi has M >= LB(J) = ||g||_1/(||h||_1 + ||s-g||_1).
(Proof of weak duality: int s phi = ||s||_1, and int g phi = int h~ phi = -int h phi~.)

Conjugate of a piecewise polynomial (odd phi, x in [0,pi]):
  phi~(x) = (1/2pi) int_0^pi phi(t) [cot((x-t)/2) - cot((x+t)/2)] dt
  cot(y/2) = 2/y + R(y);  cot(z/2) = 2/z + 2/(z-2pi) + R2(z)   (R, R2 smooth on the relevant ranges)
  => int P K = 2 I_x + 2 I_{-x} + 2 I_{2pi-x} + int P [R(x-t) - R2(x+t)],  I_c = int P(t)/(c-t) dt,
  and for P = P_k(u(t)) (Legendre on the piece), I_c = 2 Q_k(u(c)) (Neumann's formula; p.v. inside).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
import sys
import time

TWO_PI = 2 * np.pi


def R(y):
    y = np.asarray(y, dtype=float)
    out = np.empty_like(y)
    small = np.abs(y) < 0.5
    ys = y[small]
    # cot(y/2) - 2/y = -y/6 - y^3/360 - y^5/15120 - y^7/604800 - y^9/23950080 - ...
    out[small] = -(ys / 6 + ys ** 3 / 360 + ys ** 5 / 15120 + ys ** 7 / 604800 + ys ** 9 / 23950080
                   + ys ** 11 * 691 / 653837184000)
    yl = y[~small]
    out[~small] = 1 / np.tan(yl / 2) - 2 / yl
    return out


def R2(z):
    """cot(z/2) - 2/z - 2/(z-2pi) for z in [0, 2pi]."""
    z = np.asarray(z, dtype=float)
    out = np.empty_like(z)
    lo = z < np.pi
    out[lo] = R(z[lo]) - 2 / (z[lo] - TWO_PI)
    out[~lo] = R(z[~lo] - TWO_PI) - 2 / z[~lo]
    return out


def legendre_P(u, d):
    u = np.asarray(u, dtype=float)
    P = np.zeros((d + 1,) + u.shape)
    P[0] = 1
    if d >= 1:
        P[1] = u
    for n in range(1, d):
        P[n + 1] = ((2 * n + 1) * u * P[n] - n * P[n - 1]) / (n + 1)
    return P


def legendre_Q(u, d):
    u = np.asarray(u, dtype=float)
    Q = np.zeros((d + 1,) + u.shape)
    Q[0] = 0.5 * np.log(np.abs((1 + u) / (1 - u)))
    if d >= 1:
        Q[1] = u * Q[0] - 1
    for n in range(1, d):
        Q[n + 1] = ((2 * n + 1) * u * Q[n] - n * Q[n - 1]) / (n + 1)
    return Q


class PiecewiseConj:
    def __init__(self, nodes, d, ng=24):
        self.nodes = np.asarray(nodes, dtype=float)
        self.a = self.nodes[:-1]
        self.b = self.nodes[1:]
        self.mid = (self.a + self.b) / 2
        self.half = (self.b - self.a) / 2
        self.d = d
        self.npc = len(self.a)
        gx, gw = leggauss(ng)
        self.gx, self.gw = gx, gw
        self.Pg = legendre_P(gx, d)  # (d+1, ng)

    def I_matrix(self, c):
        """I[i, p, k] = int_{piece p} P_k(u(t))/(c_i - t) dt for points c (array)."""
        c = np.asarray(c, dtype=float)
        cu = (c[:, None] - self.mid[None, :]) / self.half[None, :]  # (n, npc)
        out = np.empty((len(c), self.npc, self.d + 1))
        near = np.abs(cu) <= 1.5
        # near: 2 Q_k(cu)
        Q = legendre_Q(cu[near], self.d)  # (d+1, m)
        out[near] = 2 * Q.T
        # far: Gauss quadrature of P_k(u)/(cu - u) du
        far = ~near
        cuf = cu[far]
        w = self.gw[None, :] / (cuf[:, None] - self.gx[None, :])  # (m, ng)
        out[far] = w @ self.Pg.T
        return out

    def conj_matrix(self, x):
        x = np.asarray(x, dtype=float)
        S = 2 * self.I_matrix(x) + 2 * self.I_matrix(-x) + 2 * self.I_matrix(TWO_PI - x)
        # smooth part: int P_k(u(t)) [R(x-t) - R2(x+t)] dt = half * sum_g w_g P_k(x_g) [..]
        tg = self.mid[:, None] + self.half[:, None] * self.gx[None, :]  # (npc, ng)
        for i0 in range(0, len(x), 256):
            xs = x[i0:i0 + 256]
            ker = R(xs[:, None, None] - tg[None]) - R2(xs[:, None, None] + tg[None])  # (n, npc, ng)
            S[i0:i0 + 256] += np.einsum('npg,g,kg->npk', ker, self.gw, self.Pg) * self.half[None, :, None]
        return S.reshape(len(x), -1) / TWO_PI

    def val_matrix(self, x):
        x = np.asarray(x, dtype=float)
        p = np.clip(np.searchsorted(self.nodes, x, side='right') - 1, 0, self.npc - 1)
        u = (x - self.mid[p]) / self.half[p]
        P = legendre_P(u, self.d)  # (d+1, n)
        A = np.zeros((len(x), self.npc, self.d + 1))
        A[np.arange(len(x)), p, :] = P.T
        return A.reshape(len(x), -1)

    def grid(self, rel):
        rel = np.asarray(rel)
        return (self.a[:, None] + (self.b - self.a)[:, None] * rel[None, :]).ravel()


def selftest():
    # phi = sin(t) on [0,pi] (odd), conj = -cos(t); geometric mesh
    nodes = np.unique(np.concatenate([[0], np.geomspace(1e-6, 1, 40), np.linspace(1, np.pi, 8)]))
    d = 7
    pc = PiecewiseConj(nodes, d)
    # coefficients by Gauss projection on each piece
    coef = np.zeros((pc.npc, d + 1))
    gx, gw = leggauss(20)
    Pk = legendre_P(gx, d)
    for p in range(pc.npc):
        tt = pc.mid[p] + pc.half[p] * gx
        f = np.sin(tt)
        coef[p] = (Pk * f * gw).sum(axis=1) * (2 * np.arange(d + 1) + 1) / 2
    x = pc.grid([0.01, 0.37, 0.8])
    approx = pc.conj_matrix(x) @ coef.ravel()
    err = np.max(np.abs(approx + np.cos(x)))
    print(f"selftest: max |phi~ - (-cos)| on {len(x)} points = {err:.2e}")


def solve(N, J, d=5, verbose=True, rel=None):
    gam = 2.0 ** (-J)
    inner = []
    for j in range(J, 0, -1):
        for k in range(N):
            inner.append(2.0 ** (-j) * (1 + k / N))
    nodes = np.array([0.0] + inner + [1.0, np.pi])
    pc = PiecewiseConj(nodes, d)
    npc, nv = pc.npc, pc.npc * (d + 1)
    # gaps inside (gamma, 1) are pieces 1..npc-2
    Aeq, beq = [], []

    def row():
        return np.zeros(nv + 1)
    P1 = np.ones(d + 1)
    Pm1 = (-1.0) ** np.arange(d + 1)
    for p in range(npc - 1):  # continuity
        r = row()
        r[p * (d + 1):(p + 1) * (d + 1)] = P1
        r[(p + 1) * (d + 1):(p + 2) * (d + 1)] = -Pm1
        Aeq.append(r); beq.append(0.0)
    r = row(); r[0:d + 1] = Pm1; Aeq.append(r); beq.append(0.0)  # phi(0)=0
    r = row(); r[(npc - 1) * (d + 1):npc * (d + 1)] = P1; Aeq.append(r); beq.append(0.0)  # phi(pi)=0
    for p in range(1, npc - 1):  # mean on gap = 1  (Legendre c_0)
        r = row(); r[p * (d + 1)] = 1.0; Aeq.append(r); beq.append(1.0)
    Aeq, beq = np.array(Aeq), np.array(beq)
    if rel is None:
        rel = np.array([1e-3, 1e-2, 0.05, 0.15, 0.3, 0.5, 0.7, 0.85, 0.95, 0.99, 0.999])
    x = pc.grid(rel)
    t0 = time.time()
    V = pc.val_matrix(x)
    T = pc.conj_matrix(x)
    ones = np.ones((len(x), 1))
    Aub = np.vstack([np.hstack([V, -ones]), np.hstack([-V, -ones]), np.hstack([T, -ones]), np.hstack([-T, -ones])])
    bub = np.zeros(Aub.shape[0])
    cvec = np.zeros(nv + 1); cvec[-1] = 1
    bounds = [(None, None)] * nv + [(0, None)]
    res = linprog(cvec, A_ub=Aub, b_ub=bub, A_eq=Aeq, b_eq=beq, bounds=bounds, method='highs')
    t1 = time.time()
    if res.status != 0:
        print("LP failed", res.message)
        return None
    coef = res.x[:nv]
    M_lp = res.x[-1]
    # post-check on a finer grid
    relf = np.concatenate([np.geomspace(1e-7, 1e-2, 12), np.linspace(0.02, 0.98, 49), 1 - np.geomspace(1e-7, 1e-2, 12)])
    xf = pc.grid(np.sort(relf))
    Mphi = np.max(np.abs(pc.val_matrix(xf) @ coef))
    Mconj = np.max(np.abs(pc.conj_matrix(xf) @ coef))
    if verbose:
        print(f"  N={N} J={J} d={d}: pieces={npc} vars={nv} rows={Aub.shape[0]}  M_LP={M_lp:.5f}  "
              f"post-check max|phi|={Mphi:.5f} max|phi~|={Mconj:.5f}  ({t1 - t0:.1f}s)")
        sys.stdout.flush()
    return M_lp, max(Mphi, Mconj)


if __name__ == "__main__":
    selftest()
    import mpmath as mp
    from certificate_killer import famA_block, k_cot
    from h_norm import hnorm
    for N in [1, 2, 4, 8]:
        print(f"N={N}")
        kc = k_cot()
        for J in [5, 10, 20, 40, 60]:
            cm = ce = mp.mpf(0)
            for j in range(1, J + 1):
                m, e, _ = famA_block(N, j, kc)
                cm += 2 * m; ce += 2 * e
            hn, _ = hnorm(mp.mpf(2) ** (-J))
            LB = float(cm / (hn + ce))
            out = solve(N, J, d=5)
            if out:
                M_lp, M_true = out
                print(f"     dual LB(J)={LB:.5f}   primal M_true={M_true:.5f}   M_true >= LB: {M_true >= LB}   ratio={M_true / LB:.3f}")
                sys.stdout.flush()
