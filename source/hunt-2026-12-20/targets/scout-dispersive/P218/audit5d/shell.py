# Audit of Prop. 15 (A), bootstrap (1)-(3) with weight 1 on the core and exp(dist) in the shell only.
# Scaled unknowns g_w = w g, b = w B w (so that nothing is lost by rounding). Sources: random with |Y| <= 1 (scaled), and the worst source for one entry.
# M is as large as (N2') allows: w_x w_x' |M_xx'| <= 1 (NOT small). kappa = k.omega is chosen such that the smallest divisor in (10.4) is exactly gam.
# Reported: sup |g_w| gam^2 and sup |b| gam^3 (must stay polynomial in the size, i.e. must not grow like exp(shell width)).
# Last part: the same with V = 0 in the shell (no localization there): the weighted bounds must then grow exponentially.
import numpy as np
from scipy.linalg import solve_sylvester
rng = np.random.default_rng(3)

def build(nc, ns, eps, Msize):
    n = nc + ns
    V = rng.uniform(-1, 1, n)
    H = np.diag(V) + eps * (np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1))
    w = np.exp(np.concatenate([np.zeros(nc), np.arange(1, ns + 1)]))
    M = rng.uniform(-1, 1, (n, n)); M = (M + M.T) / 2 * Msize / np.outer(w, w)
    A = H + M
    ESh, _ = np.linalg.eigh(H[nc:, nc:])
    mu, _ = np.linalg.eigh(A)
    return A, w, mu, ESh

def divisors(kap, mu, ESh, s1, s2):
    T = np.concatenate([mu, ESh]); 
    one = np.abs(-kap + s1 * T).min(); one2 = np.abs(-kap + s2 * T).min()
    two = np.abs(-kap + s1 * T[:, None] + s2 * T[None, :]).min()
    return min(abs(kap), one, one2, two)

def tune(target, mu, ESh, s1, s2, gam):
    """kappa near target such that the smallest divisor is gam (up to 1e-3 relative)"""
    best = None
    for off in np.concatenate([[1, -1], rng.uniform(-60, 60, 4000)]):
        k = target + off * gam
        dv = divisors(k, mu, ESh, s1, s2)
        if dv >= gam * (1 - 1e-9) and (best is None or dv < best[1]): best = (k, dv)
        if best and best[1] < 1.05 * gam: break
    return best

def solve2(A, w, kap, s1, s2, trials):
    n = len(w)
    L = s1 * A * (w[:, None] / w[None, :]) - kap * np.eye(n); R = s2 * A * (w[None, :] / w[:, None])
    sup = 0; resid = 0
    for t in range(trials):
        Y = rng.choice([-1.0, 1.0], (n, n)) if t else np.ones((n, n))
        b = solve_sylvester(L, R, Y); sup = max(sup, np.abs(b).max()); resid = max(resid, np.abs(L @ b + b @ R - Y).max() / max(1, np.abs(b).max()))
    if n <= 26:   # exact l^inf -> l^inf norm of the solution operator
        K = np.kron(L, np.eye(n)) + np.kron(np.eye(n), R.T)
        sup = max(sup, np.abs(np.linalg.inv(K)).sum(1).max())
    return sup, resid

def solve1(A, w, kap, s1):
    n = len(w); L = s1 * A * (w[:, None] / w[None, :]) - kap * np.eye(n)
    return np.abs(np.linalg.inv(L)).sum(1).max()

for gam in (1e-2, 1e-3):
    for nc, ns in ((6, 4), (6, 8), (6, 16), (6, 20), (6, 40), (6, 80), (20, 60)):
        eps = 0.02; best1 = 0; best2 = 0; res = 0; cnt = 0
        for rep in range(14 if nc + ns <= 26 else 6):
            A, w, mu, ESh = build(nc, ns, eps, 1.0)
            for s1, s2 in ((1, 1), (1, -1), (-1, -1)):
                T1 = rng.choice(mu); T2 = rng.choice(ESh)
                for target in (s1 * T1 + s2 * T2, s1 * T2 + s2 * rng.choice(ESh), s1 * T1 + s2 * rng.choice(mu)):
                    r = tune(target, mu, ESh, s1, s2, gam)
                    if r is None: continue
                    kap, dv = r; cnt += 1
                    b, rs = solve2(A, w, kap, s1, s2, 3); best2 = max(best2, b * dv**3); res = max(res, rs)
                    best1 = max(best1, solve1(A, w, kap, s1) * dv**2)
        print("gam=%.0e core %d shell %d (max weight %.1e): %d cases, sup|g_w| gam^2 = %.2g, sup|b| gam^3 = %.2g, relative residual %.0e" % (gam, nc, ns, np.exp(ns), cnt, best1, best2, res), flush=True)

print("Where the proof must stop: V = 0 in the shell (H_Sh is not localized), hopping 0.3, kappa inside the band, all divisors >= gam = 1e-2:")
for ns in (4, 8, 12, 16, 20, 40):
    out1 = out2 = 0; cnt = 0
    for rep in range(6):
        nc = 6; n = nc + ns; V = np.concatenate([rng.uniform(-1, 1, nc), np.zeros(ns)])
        H = np.diag(V) + 0.3 * (np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)); w = np.exp(np.concatenate([np.zeros(nc), np.arange(1, ns + 1)]))
        M = rng.uniform(-1, 1, (n, n)); M = (M + M.T) / 2 / np.outer(w, w); A = H + M
        ESh = np.linalg.eigvalsh(H[nc:, nc:]); mu = np.linalg.eigvalsh(A)
        r = tune(rng.uniform(-0.4, 0.4), mu, ESh, 1, 1, 1e-2)
        if r is None: continue
        cnt += 1; out1 = max(out1, solve1(A, w, r[0], 1)); out2 = max(out2, solve2(A, w, r[0], 1, 1, 2)[0])
    print("  shell %d: %d cases, sup|g_w| = %.1e, sup|b| = %.1e, e^shell = %.1e" % (ns, cnt, out1, out2, np.exp(ns)), flush=True)
