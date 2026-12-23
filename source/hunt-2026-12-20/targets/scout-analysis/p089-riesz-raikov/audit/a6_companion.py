# Audit of P089, script A6: Bourgain's companion theorem (Israel J. Math. 71 (1990)): f*mu_j -> f*mu a.e. for all
# f in L^infty(T) iff theta is algebraic, mu_j = conv_{k<=j} (delta_{-xi^k}+delta_{xi^k})/2, xi = 1/theta.
# Multiplier of f*mu_j at frequency n: m_j(n) = prod_{k<=j} cos(2 pi n xi^k).
# (a) The analogue of the variance drop (Lemma 3) fails there: one factor can be close to -1. The step k-1 -> k below.
# (b) For A_N it holds (constant 1 for R = 2), and the covering numbers of {A_N f : N >= 1} stay O(delta^-3).
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from mpmath import mp, mpf, cos, pi
mp.dps = 60

print("(a) f = e(nx), theta = pi, J = 6: search n with n*xi^k close to 1/2 mod 1 for k = j+1 and close to 0 for the other k <= J")
xi = 1 / mp.pi
J = 6
xf = np.array([float(xi ** k) for k in range(1, J + 1)], dtype=np.longdouble)
n = np.arange(1, 40_000_001, dtype=np.int64)
for flip in (3, 5):
    best = (9.0, 0)
    for part in np.array_split(n, 40):
        fr = np.mod(part[:, None].astype(np.longdouble) * xf[None, :], 1.0)
        target = np.zeros(J); target[flip - 1] = 0.5
        d = np.abs(fr - target); d = np.minimum(d, 1 - d)
        # after the flip only the modulus matters; ask for closeness in all coordinates
        q = d.max(axis=1); i = int(q.argmin())
        if q[i] < best[0]:
            best = (float(q[i]), int(part[i]))
    m = [mpf(1)]
    for k in range(1, J + 1):
        m.append(m[-1] * cos(2 * pi * best[1] * xi ** k))
    jump = float((m[flip - 1] - m[flip]) ** 2); drop = float(m[flip - 1] ** 2 - m[flip] ** 2)
    print("    flip at k = %d: n = %d, distance %.4f, |m_{k-1}-m_k|^2 = %.4f, m_{k-1}^2-m_k^2 = %.4f, ratio %.1f"
          % (flip, best[1], best[0], jump, drop, jump / drop))

print("(b) A_N f for random f with nonnegative coefficients: greedy covering number of {A_N f : 1 <= N <= 4096} in L^2(w)")
rng = np.random.default_rng(6)
NM = 4096
for th in (np.pi, 1.5, 1.1):
    worst = {}
    for trial in range(6):
        K = 60
        k = np.arange(1, K + 1)
        c = rng.random(K) ** 3 * (rng.random(K) < 0.5); c[0] += 0.1; c /= np.sqrt((c ** 2).sum())
        nz = np.nonzero(c)[0]; k = k[nz].astype(float); c = c[nz]
        # G(n,m) for n <= m; pairs with theta^n large are zero unless k theta^n = l theta^m (never for the pairs used)
        G = np.zeros((NM, NM), dtype=np.float32)
        lam = np.array([mp.mpf(th) ** i for i in range(1, NM + 1)], dtype=object)
        dmax = int(np.ceil(np.log(2 * K + 5) / np.log(th))) + 1
        L = min(NM, int(np.ceil(np.log(1e7) / np.log(th))) + 1)
        lf = np.array([float(v) for v in lam[:min(NM, L + dmax)]])
        for i in range(L):
            js = np.arange(i, min(len(lf), i + dmax + 1))
            D = k[:, None, None] * lf[i] - k[None, :, None] * lf[js][None, None, :]
            G[i, js] = np.einsum("a,b,abj->j", c, c, np.exp(-np.pi * D ** 2))
        # beyond L only exact resonances k theta^d = l survive; for these theta and K they are collected here
        res = np.zeros(dmax + 1)
        for d in range(dmax + 1):
            t = k * th ** d; r = np.rint(t)
            ok = np.abs(t - r) < 1e-9
            for a in np.nonzero(ok)[0]:
                b = np.nonzero(k == r[a])[0]
                if len(b): res[d] += c[a] * c[b[0]]
        for d in range(dmax + 1):
            idx = np.arange(L, NM - d); G[idx, idx + d] = res[d]
        G = np.triu(G) + np.triu(G, 1).T
        S = G.astype(np.float64).cumsum(0).cumsum(1)
        Ns = np.unique(np.concatenate([np.arange(1, 65), np.unique((2 ** np.arange(6, 12.0001, 1 / 16)).astype(int))]))
        A = S[np.ix_(Ns - 1, Ns - 1)] / np.outer(Ns, Ns)
        dg = np.diag(A); dist2 = np.maximum(dg[:, None] + dg[None, :] - 2 * A, 0)
        # variance drop for R = 2
        for N in range(1, NM // 2 + 1):
            aN = S[N - 1, N - 1] / N ** 2; a2 = S[2 * N - 1, 2 * N - 1] / (4 * N * N); cr = S[N - 1, 2 * N - 1] / (2 * N * N)
            assert aN + a2 - 2 * cr <= aN - a2 + 1e-9, (th, N)
        for dl in (0.5, 0.25, 0.125, 0.0625):
            left = np.ones(len(Ns), bool); cnt = 0
            while left.any():
                i = np.nonzero(left)[0][0]; left &= dist2[i] > dl ** 2; cnt += 1
            worst[dl] = max(worst.get(dl, 0), cnt)
    print("    theta = %.4f: variance drop with constant 1 for all N <= %d: ok; covering numbers %s" % (th, NM // 2, worst))
