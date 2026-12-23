"""Random tests of Lemma 5 (mean values of Y and Z against X + ||sigma||) and Lemma 8 (|sigma(Q) - int phi_Q dsigma| <= e(Q)) (audit)."""
import numpy as np
TWO = 2 * np.pi; rng = np.random.default_rng(4)


def circ(d): d = np.abs(d) % TWO; return np.minimum(d, TWO - d)


def config():
    n = 40; x = (rng.uniform(0, 1, n) ** rng.integers(1, 6)) * 2 + 1; s = rng.standard_normal(n) * 10.0 ** rng.uniform(-1, 1, n)
    M = 60; c = 1 + 2 * rng.uniform(0, 1, M) ** rng.integers(1, 6); w = 10.0 ** rng.uniform(-3, -1, M)
    return x, s / np.abs(s).sum(), c, w                  # atoms of sigma (total variation 1); centres and lengths of arcs W


def grid(x, s, c, w, om, J):
    """for each generation: indices of the arcs that meet the support, sigma(Q), m(Q)"""
    out = []
    for j in range(J + 1):
        L = TWO / 2 ** j; k = np.floor(((x - om) % TWO) / L).astype(np.int64); u, inv = np.unique(k, return_inverse=True)
        S = np.bincount(inv, s); cen = om + (u + .5) * L
        m = L * (w[None, :] ** 2 / (w[None, :] + L + circ(cen[:, None] - c[None, :])) ** 3).sum(axis=1)
        out.append((u, S, m, L))
    return out


def XYZ(G, A, i0, g):
    gam = 2.0 ** -g; X = Y = Z = 0.0
    for j, (u, S, m, L) in enumerate(G):
        X += (m * np.abs(S)).sum()
        if j > i0:
            pos = u % 2 ** i0; d = np.minimum(pos + .5, 2 ** i0 - pos - .5); Y += (m * np.abs(S))[d <= A].sum()
        for i in range(max(g - 1, 0), j):                 # Q = Q'^(i) != T, |Q'| = 2^-i |Q| <= 2 gam |Q|
            pos = u % 2 ** i; d = np.minimum(pos + .5, 2 ** i - pos - .5) * 2.0 ** -i; ok = d <= 2 * gam
            if ok.any():
                U, _, M, _ = G[j - i]; mm = M[np.searchsorted(U, u[ok] >> i)]
                Z += (2.0 ** -i / gam * mm * np.abs(S[ok])).sum()
    return X, Y, Z


print("Lemma 5: mean over 300 grids; columns A i0 g | max over 6 configurations of EY/(A 2^-i0 E(X+1)), EZ/(g gamma E(X+1))")
for A, i0, g in ((2, 3, 2), (4, 5, 4), (4, 8, 6), (8, 10, 8)):
    rY = rZ = 0
    for _ in range(6):
        x, s, c, w = config(); v = np.array([XYZ(grid(x, s, c, w, om, 26), A, i0, g) for om in rng.uniform(0, TWO, 300)]).mean(axis=0)
        rY = max(rY, v[1] / (A * 2.0 ** -i0 * (v[0] + 1))); rZ = max(rZ, v[2] / (g * 2.0 ** -g * (v[0] + 1)))
    print("   %2d %2d %2d |  %.3f  %.3f" % (A, i0, g, rY, rZ), flush=True)

# Lemma 8 with a smooth Lambda, |Lambda'| <= 2/gamma
def step(t): t = np.clip(t, 0, 1); return t * t * t * (10 - 15 * t + 6 * t * t)          # C^2 step, slope <= 15/8
worst = 0
for trial in range(4000):
    g = rng.integers(2, 6); gam = 2.0 ** -g; n = rng.integers(1, 30)
    x = rng.uniform(0, 1, n); kind = rng.integers(3)
    if kind == 1: x = x * gam * 1.2
    if kind == 2: x = np.concatenate([x * gam, 1 - x * gam])[:n]
    s = rng.standard_normal(n); lam = step(x / gam) * step((1 - x) / gam)      # Q = [0,1)
    lhs = abs(((1 - lam) * s).sum()); e = 0.0
    for i in range(g - 1, 50):
        k = np.floor(x * 2.0 ** i); u, inv = np.unique(k, return_inverse=True); S = np.bincount(inv, s); d = np.minimum(u + .5, 2.0 ** i - u - .5) * 2.0 ** -i
        if 2.0 ** -i <= 2 * gam: e += (2.0 ** -i / gam * np.abs(S)[d <= 2 * gam]).sum()
    if e > 0: worst = max(worst, lhs / e)
    elif lhs > 1e-12: print("VIOLATION", lhs, e)
print("Lemma 8: max |sigma(Q) - int phi_Q dsigma| / e(Q) in 4000 random trials: %.3f (must be <= 1)" % worst)
