"""P049 audit: the rounding step (weights -> true subcollection with its own increments) for ABSTRACT set systems.

No geometry: N sets beta_i in a finite measure space, "dilates" G_i in a finite test set Y, g_i = chi_{G_i}/M_i with
eta m(beta_i) <= M_i (this is (3)).  Only the LP value K enters.  At every greedy step the LP is solved for the current V'.
The proof of Lemma 3, step 2, then gives for the final sum G
      max_Y G <= 2 sum_j K_j m(J_j)/S_j + eta^{-1} log|Y| <= 8 max K_j + eta^{-1} log|Y|.
Here eta is large compared with log|Y|, so that (unlike for n = 2) the LP term and not the entropy term is the main one.
Two rules: "best" (Remark 1) and "worst" (at each step the worst ball that the claim still admits).
"""
import math

import numpy as np
from scipy.optimize import linprog


def lp(mE, G, M, mVp):
    N = len(mE)
    w = mE / M
    A = np.vstack([np.hstack([G.T * w[None, :], -np.ones((G.shape[1], 1))]), np.r_[-mE / mVp, 0.0][None, :]])
    b = np.r_[np.zeros(G.shape[1]), -0.5]
    r = linprog(np.r_[np.zeros(N), 1.0], A_ub=A, b_ub=b, bounds=[(0, 1)] * N + [(0, None)], method="highs")
    assert r.status == 0
    th = np.clip(r.x[:N], 0, 1)
    return float((G.T * w[None, :] @ th).max()), float((th * mE).sum()), th


def run(mu, beta, G, M, eta, pick, rng):
    N = len(beta)
    V = beta.any(0)
    mV = int(mu[V].sum())
    Vp = V.copy()
    g = np.zeros(G.shape[1])
    tot, Ks, used, maxsum = 0.0, [], set(), 0.0
    while True:
        mVp = int(mu[Vp].sum())
        if 2 * mVp <= mV:
            break
        cap = (beta & Vp[None, :]) @ mu
        rest = Vp.copy()
        mE = np.zeros(N)
        for i in rng.permutation(N):
            piece = beta[i] & rest
            mE[i] = mu[piece].sum()
            rest &= ~piece
        K, S, th = lp(mE, G, M, mVp)
        assert S >= mVp / 2 * (1 - 1e-7)
        E = np.exp(eta * (g - g.max()))
        t = eta * cap / M
        assert t.max() <= 1 + 1e-12
        rel = np.expm1(t) * (G @ E) / E.sum()
        p = np.where(mE > 0, th * mE / np.maximum(cap, 1), 0.0)
        assert p.max() <= 1 + 1e-9                                 # p_beta <= theta_beta <= 1 because E_beta is part of beta cap V'
        maxsum = max(maxsum, float(p.sum()))
        assert (p * rel).sum() <= 2 * eta * K * (1 + 1e-6)
        ratio = np.where(cap > 0, rel / np.maximum(cap, 1), np.inf)
        assert ratio.min() <= 2 * eta * K / S * (1 + 1e-6), "CLAIM VIOLATED"
        j = int(np.argmin(ratio)) if pick == "best" else int(np.argmax(np.where(ratio <= 2 * eta * K / S * (1 + 1e-6), ratio, -1)))
        assert j not in used and cap[j] > 0
        used.add(j)
        tot += 2 * K * cap[j] / S
        Ks.append(K)
        g += G[j] * cap[j] / M[j]
        Vp &= ~beta[j]
    ent = math.log(G.shape[1]) / eta
    assert g.max() <= tot + ent + 1e-9, "final bound violated"
    assert g.max() <= 8 * max(Ks) + ent + 1e-9
    w = V.copy()
    allg = np.zeros(G.shape[1])
    for i in range(N):
        allg += G[i] * mu[beta[i] & w].sum() / M[i]
        w &= ~beta[i]
    return len(used), max(Ks), float(g.max()), ent, float(allg.max()), maxsum


def systems(rng):
    # hub: half of the sets share one test point, the other half do not
    N = 200
    mu = np.ones(N, dtype=np.int64)
    G = np.zeros((N, 101), dtype=bool)
    G[:100, 0] = True
    G[np.arange(N), 1 + np.arange(N) % 100] = True
    yield "hub, disjoint sets", mu, np.eye(N, dtype=bool), G, 40
    # hub, and the hub sets are 9 times larger (greedy by size would take them)
    beta = np.zeros((190, 1900), dtype=bool)
    for i in range(100):
        beta[i, 9 * i:9 * i + 9] = True
    for i in range(90):
        beta[100 + i, 900 + 11 * i:900 + 11 * i + 11] = True
    beta[100:, :900] = rng.random((90, 900)) < 0.02
    G = np.zeros((190, 120), dtype=bool)
    G[:100, 0] = True
    G[100:] = rng.random((90, 120)) < 0.05
    yield "large hub sets, thin others", np.ones(1900, dtype=np.int64), beta, G, 60
    for d1, d2 in ((0.02, 0.1), (0.05, 0.3), (0.2, 0.05), (0.01, 0.5)):
        N, P, Y = 150, 1200, 200
        yield f"random, densities {d1}, {d2}", rng.integers(1, 20, P), rng.random((N, P)) < d1, rng.random((N, Y)) < d2, 80
    # correlated: sets that cover much new measure sit on the crowded test points
    N, P, Y = 160, 1500, 150
    sz = rng.integers(3, 60, N)
    beta = np.zeros((N, P), dtype=bool)
    G = np.zeros((N, Y), dtype=bool)
    for i in range(N):
        a = rng.integers(0, P - sz[i])
        beta[i, a:a + sz[i]] = True
        G[i] = rng.random(Y) < 0.02
        G[i, :max(1, sz[i] // 6)] = True
    yield "large sets on crowded points", np.ones(P, dtype=np.int64), beta, G, 50


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    print(f"{'system':32s} {'rule':5s} {'sel':>4s} {'max K':>8s} {'max G':>8s} {'entropy':>8s} {'(G-ent)/K':>9s} {'keep all':>8s} {'max sum p':>9s}")
    worst = 0
    for rep in range(3):
        for name, mu, beta, G, eta in systems(rng):
            keep = beta.any(1)
            beta, G = beta[keep], G[keep]
            m = beta @ mu
            M = eta * m * (1 + rng.random(len(m)))
            for pick in ("best", "worst"):
                k, K, g, ent, al, ms = run(mu, beta, G, M, eta, pick, rng)
                q = (g - ent) / K
                worst = max(worst, q)
                print(f"{name:32s} {pick:5s} {k:4d} {K:8.4f} {g:8.4f} {ent:8.4f} {q:9.3f} {al:8.4f} {ms:9.3f}", flush=True)
    print("largest (max G - eta^-1 log|Y|)/max K =", round(worst, 3), "(proof: <= 8)")
    print("ALL ASSERTIONS PASSED")
