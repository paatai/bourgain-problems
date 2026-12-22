"""Audit 5B, test 1: Lemmas 1-4 of the frozen text on random examples in d = 1 and d = 2.

Checked, for a site j in the centre of a ball B = B(j,l) (l^1 ball):
  (b)  V_j := v_j(E)  ==>  H_B phi = E phi, |phi| = 1;
  v_j'(E) = 1 + |f|^2 (so v_j is monotone), Lipschitz constant of f;
  L4   the map (zeta,z) -> zeta phi + U z is orthogonal and
       W^T H_B W = diag(E, H_{B'} + M) with the M of Lemma 4;
  decay of f and of M (weighted constants).
The constants are printed for several eps, to see the powers of eps in Lemma 3(a) and Lemma 4.
"""
import itertools
import numpy as np

rng = np.random.default_rng(218)


def ball(d, l):
    pts = [p for p in itertools.product(range(-l, l + 1), repeat=d) if sum(map(abs, p)) <= l]
    pts.sort(key=lambda p: (sum(map(abs, p)), p))
    return np.array(pts)


def hop(pts):
    D = np.abs(pts[:, None, :] - pts[None, :, :]).sum(-1)
    return (D == 1).astype(float), D


def G_ok(GB, dist, D, eps, d):
    """condition (1.1)"""
    bound = abs(eps) ** (-0.25) * (1 + dist[:, None] + dist[None, :]) ** (4 * d + 4) * np.exp(-8.0 * D)
    return np.all(np.abs(GB) <= bound)


def objects(E, HBp, chi, eps):
    n = len(chi)
    G = np.linalg.inv(HBp - E * np.eye(n))
    f = -eps * G @ chi
    v = E - eps * chi @ f
    c = (1 + f @ f) ** (-0.5)
    return G, f, v, c


for d, l in ((1, 10), (2, 5)):
    pts = ball(d, l)
    T, D = hop(pts)
    n = len(pts)
    dist = np.abs(pts).sum(1)
    assert dist[0] == 0
    chi = T[0, 1:].copy()
    V = rng.uniform(-1, 1, n)
    for eps in (1e-2, 1e-3, 1e-4, 1e-5):
        HBp = eps * T[1:, 1:] + np.diag(V[1:])
        # choose a good energy E at random (first one that satisfies (1.1))
        ok = None
        for trial in range(2000):
            E = rng.uniform(-1, 1)
            G, f, v, c = objects(E, HBp, chi, eps)
            if G_ok(G, dist[1:], D[1:, 1:], eps, d):
                ok = E
                break
        if ok is None:
            print(d, eps, "no good energy found")
            continue
        VB = V.copy()
        VB[0] = v
        HB = eps * T + np.diag(VB)
        phi = c * np.concatenate(([1.0], f))
        res_eig = np.abs(HB @ phi - E * phi).max()
        # Lemma 4
        U = np.zeros((n, n - 1))
        U[0, :] = -c * f
        U[1:, :] = np.eye(n - 1) - (c ** 2 / (1 + c)) * np.outer(f, f)
        W = np.column_stack((phi, U))
        M = -(eps * c / (1 + c)) * (np.outer(f, chi) + np.outer(chi, f)) + (c / (1 + c)) ** 2 * (v - E) * np.outer(f, f)
        target = np.zeros((n, n))
        target[0, 0] = E
        target[1:, 1:] = HBp + M
        res_orth = np.abs(W.T @ W - np.eye(n)).max()
        res_form = np.abs(W.T @ HB @ W - target).max()
        # derivative of v and Lipschitz constant of f, by the resolvent formula
        dE = 1e-7
        _, f2, v2, c2 = objects(E + dE, HBp, chi, eps)
        dv = (v2 - v) / dE
        df = -eps * G @ (G @ chi)
        w6 = np.exp(6.0 * dist[1:])
        Cf = max((np.abs(f) * w6).max(), (np.abs(df) * w6).max()) / eps ** 0.5
        Mw = np.abs(M) * np.exp(5.0 * (dist[1:, None] + dist[None, 1:]))
        CM = Mw.max() / eps ** 1.5
        print(f"d={d} l={l} eps={eps:.0e} E={E:+.3f} tries={trial+1:3d} | eig {res_eig:.1e} orth {res_orth:.1e} form {res_form:.1e}"
              f" | dv-(1+|f|^2) {dv-(1+f@f):+.1e} | C_f={Cf:.3g} C_M={CM:.3g} |v-E|/eps^1.5={abs(v-E)/eps**1.5:.3g} c={c:.6f}")
