"""Numerical test of the core of Lemma 9 (audit of PART2.md), line model (case w = 0), W = (-1/2,1/2), |W| = 1.

By duality Lemma 9 is a density statement: for P in N(W) the cut-off phi_P must be approximable, outside W, by the functions
R_v, v supported by W, in the norm dual to V_0(sigma) = sum_Q q_Q |sigma(Q)|, q_Q = |Q| D(Q,W)^{-3}:
    ||f||_* = min { e : f(x) = sum_{Q ni x} u_Q on R minus W, |u_Q| <= e q_Q }.
E_K(P) = distance of phi_P to span{R_{v_1},...,R_{v_K}}, v_k = u_k', u_k(s) = (1/4-s^2)^3 T_k(2s)  (mean value 0 as in step (ii)).
The span of the R_v contains in its closure all y^3 p(y), y = 1/x, p a polynomial (v = mollified derivatives of delta_0); this
basis is used in the run (function Rpoly) because it is well conditioned. Lemma 9 needs E_K(P) -> 0 (K -> infinity). E_K is computed by a linear programme; leaves of the tree have |Q| <= D(Q,W)/res.
"""
import numpy as np, sys, time
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, csr_matrix, identity, vstack, diags

g, wg = np.polynomial.legendre.leggauss(80)


def smooth(t, gam):
    """C^infinity step from 0 at 0 to 1 at gam"""
    t = np.clip(t / gam, 1e-9, 1 - 1e-9); a = np.exp(-1 / t); b = np.exp(-1 / (1 - t)); return a / (a + b)


def Lam(t, gam): return np.where((t <= 0) | (t >= 1), 0.0, smooth(t, gam) * smooth(1 - t, gam))


def build(om, top, res):
    nodes, leaves, st = [], [], [(-top / 2 + om, float(top), ())]
    while st:
        l, L, anc = st.pop(); c = l + L / 2
        if l >= -.5 and l + L <= .5: continue                          # sigma = 0 on W
        k = len(nodes); D = 1 + L + abs(c); nodes.append((c, L, L / D ** 3)); an = anc + (k,)
        if L <= D / res:
            x = c if abs(c) > .5 else (l if l < -.5 else l + L)
            leaves.append((x, an))
        else: st += [(l, L / 2, an), (c, L / 2, an)]
    return nodes, leaves


def R(k, x):
    s = g / 2; u = (0.25 - s ** 2) ** 3 * np.cos(k * np.arccos(np.clip(2 * s, -1, 1)))
    return -(2 / np.pi) * ((u * wg / 2)[None, :] / (x[:, None] - s[None, :]) ** 3).sum(axis=1)


def Rpoly(k, x):
    """y^3 T_k(y/2), y = 1/x: these functions are limits of functions R_v (v = mollified derivatives of delta_0); well conditioned"""
    y = 1 / x; return y ** 3 * np.cos(k * np.arccos(np.clip(y / 2, -1, 1)))


def run(P, Ks, om, res, gam=.125, top=256, R=Rpoly):
    nodes, leaves = build(om, top, res)
    q = np.array([n[2] for n in nodes]); x = np.array([l[0] for l in leaves]); nn, nl = len(nodes), len(leaves)
    row = np.concatenate([[i] * len(l[1]) for i, l in enumerate(leaves)]); col = np.concatenate([l[1] for l in leaves])
    B = coo_matrix((q[col], (row, col)), shape=(nl, nn)).tocsr()        # u_Q = q_Q z_Q, |z_Q| <= e
    rhs = Lam((x - P[0]) / P[1], gam); out = []
    for K in Ks:
        M = np.array([R(k, x) for k in range(K)]).T if K else np.zeros((nl, 0))
        scale = np.abs(M).max(axis=0) if K else np.ones(0); M = M / scale
        Aeq = hstack([B, csr_matrix(M), csr_matrix((nl, 1))]).tocsr()
        I = identity(nn, format="csr"); Z = csr_matrix((nn, K)); one = csr_matrix(-np.ones((nn, 1)))
        Aub = vstack([hstack([I, Z, one]), hstack([-I, Z, one])]).tocsr()
        c = np.zeros(nn + K + 1); c[-1] = 1
        r = linprog(c, A_ub=Aub, b_ub=np.zeros(2 * nn), A_eq=Aeq, b_eq=rhs, bounds=[(None, None)] * (nn + K) + [(0, None)], method="highs")
        out.append((r.fun if r.status == 0 else np.nan, np.abs(r.x[nn:nn + K] / 1).max() if K and r.status == 0 else 0))
    return nn, nl, out


if __name__ == "__main__":
    Ks = [int(v) for v in sys.argv[1].split(",")]; ress = [int(v) for v in sys.argv[2].split(",")]; gam = float(sys.argv[3])
    om = 0.137
    print("q_P * distance of phi_P to y^3 * (polynomials in y = 1/x of degree < K), |x| >= 1/2, in the norm dual to V_0; gamma =", gam, "K =", Ks)
    def cell(L, x): k = np.floor((x - (-128 + om)) / L); return (-128 + om + k * L, L)
    for name, P in (("P length 1/2, next to W", cell(.5, .9)), ("P length 1, at distance ~1", cell(1.0, 1.9)), ("P length 2, contains part of W", cell(2.0, .6)),
                    ("P length 4 around W", cell(4.0, 0.0)), ("P length 2, at distance ~3", cell(2.0, 4.0))):
        for res in ress:
            t = time.time(); nn, nl, o = run(P, Ks, om, res, gam); qP = P[1] / (1 + P[1] + abs(P[0] + P[1] / 2)) ** 3
            print("  %-32s [%.3f,%.3f) res %3d (%d leaves): " % (name, P[0], P[0] + P[1], res, nl) + "  ".join("%.3g" % (v[0] * qP) for v in o) + "   (%.0fs)" % (time.time() - t), flush=True)
