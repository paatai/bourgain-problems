"""P049 audit: Lemma 2 and the greedy step of Lemma 3, tested with exact areas.

B = cube (l_infty ball) in R^2, radii in [1, 2), one cell.  All coordinates are integers in units of 1/q, so all areas are
exact integers (pixel counts).  At EVERY greedy step the LP of Lemma 2 is solved for the current V' and the current
disjoint pieces E_beta; theta is rounded to rationals and (1), (2) are re-evaluated in exact arithmetic.  This gives an
exact value K for which (1), (2) hold with K in place of K_1.  Then the averaging argument says

    min_beta (Psi_beta - Psi) / (Psi m(beta cap V')) <= 2 eta K / S,     S = sum theta_beta m(E_beta) >= m(V')/2,

and after the last step  max_Y G <= 2 sum_j K_j m(J_j)/S_j + eta^{-1} log|Y|.  Two modes: "best" = the greedy rule of Remark 1;
"worst" = at each step the worst ball that still satisfies the inequality of the claim (the proof allows any such ball).  The constant 2 e^3 W >= 40 of the claim would
make the test empty for n = 2, so the true LP values K_j are used instead.
"""
import math
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import linprog

n = 2
q = 8                       # units per length 1; the grid Y has spacing 1/n = q/n units
eta = n ** n
D = n * n + 2 * n
L = 4 * n * D
Ycount = (n * L) ** n


def sat(M):
    S = np.zeros((M.shape[0] + 1, M.shape[1] + 1), dtype=M.dtype if M.dtype.kind == "f" else np.int64)
    S[1:, 1:] = M.cumsum(0).cumsum(1)
    return S


def box(S, x0, x1, y0, y1):
    return S[x1, y1] - S[x0, y1] - S[x1, y0] + S[x0, y0]


def run(balls, rng, lp_every=1, order="random", pick="best"):
    """balls: integer array (cx, cy, r) in units, q <= r < n q.  Returns a dict of statistics; asserts all inequalities."""
    balls = np.unique(np.asarray(balls, dtype=np.int64), axis=0)
    N = len(balls)
    c, r = balls[:, :2], balls[:, 2]
    assert (r >= q).all() and (r < n * q).all()
    pad = (n + 2) * n * q + q
    off = c.min(0) - pad
    c = c - off
    size = c.max(0) + pad
    # V = union of the balls (pixel mask)
    V = np.zeros(size, dtype=np.int64)
    for i in range(N):
        V[c[i, 0] - r[i]:c[i, 0] + r[i], c[i, 1] - r[i]:c[i, 1] + r[i]] = 1
    mV = int(V.sum())
    mbeta = (2 * r) ** 2
    mstar = (2 * n * r) ** 2
    assert all(Fr(int(a), int(b)) == Fr(1, n ** n) for a, b in zip(mbeta, mstar))
    # grid Y: points z with z = 0 mod q/n (in units); z in open box beta*** iff |z - c| < (n+2) r
    st = q // n
    gx, gy = np.arange(0, size[0], st), np.arange(0, size[1], st)
    lox = np.searchsorted(gx, c[:, 0] - (n + 2) * r, side="right")
    hix = np.searchsorted(gx, c[:, 0] + (n + 2) * r, side="left")
    loy = np.searchsorted(gy, c[:, 1] - (n + 2) * r, side="right")
    hiy = np.searchsorted(gy, c[:, 1] + (n + 2) * r, side="left")
    G = np.zeros((len(gx), len(gy)))
    rest = Ycount - G.size          # points of Y outside the window: G = 0 there for ever
    assert rest >= 0
    # atoms of the arrangement of the boxes beta***
    ex = np.unique(np.concatenate([c[:, 0] - (n + 2) * r, c[:, 0] + (n + 2) * r]))
    ey = np.unique(np.concatenate([c[:, 1] - (n + 2) * r, c[:, 1] + (n + 2) * r]))
    inx = (c[:, 0] - (n + 2) * r)[None, :] <= ex[:-1, None]
    inx &= ex[1:, None] <= (c[:, 0] + (n + 2) * r)[None, :]
    iny = (c[:, 1] - (n + 2) * r)[None, :] <= ey[:-1, None]
    iny &= ey[1:, None] <= (c[:, 1] + (n + 2) * r)[None, :]
    inc = (inx[:, None, :] & iny[None, :, :]).reshape(-1, N)
    inc = np.unique(inc, axis=0)
    Vp = V.copy()
    sel, J = [], []
    Kmax, bound_exp, worst = Fr(0), 0.0, 0.0
    K = S = None
    step = 0
    while True:
        mVp = int(Vp.sum())
        if 2 * mVp <= mV:
            break
        SV = sat(Vp)
        cap = np.array([box(SV, c[i, 0] - r[i], c[i, 0] + r[i], c[i, 1] - r[i], c[i, 1] + r[i]) for i in range(N)])
        E = np.exp(eta * G)
        Psi = E.sum() + rest
        SE = sat(E)
        yb = np.array([box(SE, lox[i], hix[i], loy[i], hiy[i]) for i in range(N)])
        t = eta * cap / mstar
        assert t.max() <= 1 + 1e-15                       # inequality (3)
        dPsi = np.expm1(t) * yb                           # Psi_beta - Psi, exact up to rounding
        with np.errstate(divide="ignore", invalid="ignore"):
            ratio = np.where(cap > 0, dPsi / (Psi * cap), np.inf)
        if step % lp_every == 0:
            # disjoint pieces E_beta of V' in some order
            perm = rng.permutation(N) if order == "random" else np.argsort(-r, kind="stable")
            tmp = Vp.copy()
            mE = np.zeros(N, dtype=np.int64)
            for i in perm:
                sl = (slice(c[i, 0] - r[i], c[i, 0] + r[i]), slice(c[i, 1] - r[i], c[i, 1] + r[i]))
                mE[i] = tmp[sl].sum()
                tmp[sl] = 0
            assert tmp.sum() == 0 and mE.sum() == mVp
            w = mE / mstar
            A = np.hstack([inc * w[None, :], -np.ones((len(inc), 1))])
            A = np.vstack([A, np.concatenate([-mE / mVp, [0.0]])[None, :]])
            b = np.concatenate([np.zeros(len(inc)), [-0.5]])
            res = linprog(np.concatenate([np.zeros(N), [1.0]]), A_ub=A, b_ub=b, bounds=[(0, 1)] * N + [(0, None)], method="highs")
            assert res.status == 0, res.message
            # exact re-evaluation
            th = [min(Fr(1), max(Fr(0), Fr(int(round(v * 2 ** 30)) + (1 if 0 < v < 1 else 0), 2 ** 30))) for v in res.x[:N]]
            S = sum(a * int(b_) for a, b_ in zip(th, mE))
            assert 2 * S >= mVp                                                      # (1) exactly
            wt = [a * int(b_) / int(m_) for a, b_, m_ in zip(th, mE, mstar)]
            den = math.lcm(*[x.denominator for x in wt])
            num = np.array([x.numerator * (den // x.denominator) for x in wt], dtype=object)
            K = max(sum(num[row].tolist(), 0) for row in inc)
            K = Fr(K, den)                                                          # (2) exactly, with K
            assert abs(float(K) - res.fun) < 1e-5 * (1 + res.fun)
            Kmax = max(Kmax, K)
            # weighted average, exactly the display in the proof of the claim
            p = np.array([float(a) * int(b_) / int(c_) if b_ > 0 else 0.0 for a, b_, c_ in zip(th, mE, cap)])
            lhs = float((p * dPsi).sum())
            assert lhs <= 2 * eta * float(K) * Psi * (1 + 1e-9), "averaging inequality violated"
            q1 = float(ratio.min() / (2 * eta * float(K) / float(S)))
            worst = max(worst, q1)
            assert q1 <= 1 + 1e-9, "CLAIM VIOLATED"
        if pick == "best":
            j = int(np.argmin(ratio))
        else:                   # the proof allows ANY ball that satisfies the inequality of the claim: take the worst such ball
            adm = ratio <= 2 * eta * float(K) / float(S)
            j = int(np.argmax(np.where(adm, ratio, -1.0)))
        assert cap[j] > 0 and j not in sel
        sel.append(j)
        J.append(int(cap[j]))
        bound_exp += 2 * eta * float(K) * cap[j] / float(S) if lp_every == 1 else 0.0
        G[lox[j]:hix[j], loy[j]:hiy[j]] += cap[j] / mstar[j]
        Vp[c[j, 0] - r[j]:c[j, 0] + r[j], c[j, 1] - r[j]:c[j, 1] + r[j]] = 0
        step += 1
    if lp_every == 1:
        assert G.max() <= bound_exp / eta + math.log(Ycount) / eta + 1e-9, "final bound violated"
    # (ii): the sum with beta** at all pixels against the grid maximum of G (passage x -> z)
    H = np.zeros(size)
    Hstar = np.zeros(size)
    for j, a in zip(sel, J):
        k = (n + 1) * r[j]
        H[c[j, 0] - k:c[j, 0] + k, c[j, 1] - k:c[j, 1] + k] += a / mstar[j]
        k = n * r[j]
        Hstar[c[j, 0] - k:c[j, 0] + k, c[j, 1] - k:c[j, 1] + k] += a / mstar[j]
    assert H.max() <= G.max() + 1e-9
    # all balls kept, in the given order (for comparison)
    tmp = V.copy()
    A_all = np.zeros(size)
    for i in range(N):
        sl = (slice(c[i, 0] - r[i], c[i, 0] + r[i]), slice(c[i, 1] - r[i], c[i, 1] + r[i]))
        a = tmp[sl].sum()
        tmp[sl] = 0
        k = n * r[i]
        A_all[c[i, 0] - k:c[i, 0] + k, c[i, 1] - k:c[i, 1] + k] += a / mstar[i]
    return dict(N=N, chosen=len(sel), cov=sum(J) / mV, Kmax=float(Kmax), Gmax=float(G.max()), H=float(H.max()),
                B=float(Hstar.max()), all=float(A_all.max()), worst=worst)


def families(rng, m):
    u = q
    yield "equal radii r=1, random centres", np.c_[rng.integers(0, 6 * u, (m, 2)), np.full(m, u)]
    yield "equal radii r=15/8, random centres", np.c_[rng.integers(0, 6 * u, (m, 2)), np.full(m, 2 * u - 1)]
    k = max(2, int(round(math.sqrt(m))))
    g = np.arange(k) * 2 * u
    yield "tiling by unit cubes", np.array([(a, b, u) for a in g for b in g])
    g = np.arange(k) * u // 2
    yield "dense lattice, r=1", np.array([(a, b, u) for a in g for b in g])
    yield "one large, many small", np.vstack([np.c_[rng.integers(0, 4 * u, (m - 1, 2)), np.full(m - 1, u)], [[2 * u, 2 * u, 2 * u - 1]]])
    rad = np.unique(np.minimum(2 * u - 1, np.round(u * (1 + 1 / n) ** (np.arange(m) / m * 1.7)).astype(int)))
    rr = rad[rng.integers(0, len(rad), m)]
    ang = rng.random(m) * 8
    side = np.floor(ang / 2).astype(int)
    s = (ang % 2 - 1)
    dist = (n * rr - rr)
    cx = np.where(side == 0, dist, np.where(side == 1, -dist, np.round(s * dist))).astype(int)
    cy = np.where(side == 2, dist, np.where(side == 3, -dist, np.round(s * dist))).astype(int)
    yield "shells: 0 on the edge of beta^*", np.c_[cx, cy, rr]
    yield "random centres and radii", np.c_[rng.integers(0, 8 * u, (m, 2)), rng.integers(u, 2 * u, m)]
    yield "concentric + satellites", np.vstack([np.c_[np.zeros((8, 2), int), u + np.arange(8)], np.c_[rng.integers(-3 * u, 3 * u, (m - 8, 2)), np.full(m - 8, u)]])


if __name__ == "__main__":
    reps = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rng = np.random.default_rng(20261222)
    print(f"n={n}, eta={eta}, D={D}, L={L}, |Y|={Ycount}, eta^-1 log|Y| = {math.log(Ycount) / eta:.4f}")
    print(f"{'pick':5s} {'family':36s} {'N':>4s} {'sel':>4s} {'cover':>6s} {'K_LP':>7s} {'max G':>7s} {'(ii)':>7s} {'(2.13)':>7s} {'all':>7s} {'claim':>6s}")
    glob = 0
    for m in (20, 45):
        for _ in range(reps):
            for name, fam in families(rng, m):
              for pick in ("best", "worst"):
                d = run(fam, rng, pick=pick)
                glob = max(glob, d["worst"])
                print(f"{pick:5s} {name:36s} {d['N']:4d} {d['chosen']:4d} {d['cov']:6.3f} {d['Kmax']:7.4f} {d['Gmax']:7.4f} {d['H']:7.4f} {d['B']:7.4f} {d['all']:7.4f} {d['worst']:6.3f}", flush=True)
    print("largest (greedy ratio)/(bound of the claim with the LP value) =", round(glob, 4), "(must be <= 1)")
    print("ALL ASSERTIONS PASSED")
