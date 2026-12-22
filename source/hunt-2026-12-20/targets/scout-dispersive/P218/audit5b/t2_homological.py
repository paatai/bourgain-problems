"""Audit 5B, test 2: the homological equation of Proposition 6 with a NON-diagonal normal operator.

  -k.omega B + s1 A B + s2 B A = Y,   A = H_0 + M,   |Y_xx'| <= 1/(w_x w_x'),  |M_xx'| <= m0/(w_x w_x').

We measure the weighted size  W(B) = max w_x w_x' |B_xx'|  against the divisor gam, where gam is
  gam_A   = min |k.omega + s1 mu_a + s2 mu_b|               (only divisors of A)
  gam_mix = min over mu and E, mixed (condition (3.3) of the text).
The text claims W(B) <= Q^C gam_mix^{-3}, and W(dB) <= Q^C K gam_mix^{-6} |dxi| for the Lipschitz part.
The frequency is moved to near-resonances so that gam runs over many decades.
Also: is the mixed condition needed?  We look for cases with gam_A = O(1) and gam_mix small.
"""
import numpy as np

rng = np.random.default_rng(5)


def setup(n=41, eps=0.05, S=(-9, 7), a=0.75, m0=0.2):
    xs = np.arange(-(n // 2), n // 2 + 1)
    V = rng.uniform(-1, 1, n)
    H = np.diag(V) + eps * (np.eye(n, k=1) + np.eye(n, k=-1))
    keep = np.array([x not in S for x in xs])
    H0 = H[np.ix_(keep, keep)]
    x = xs[keep]
    dist = np.min(np.abs(x[:, None] - np.array(S)[None, :]), axis=1)
    w = np.exp(a * dist)
    M = rng.uniform(-1, 1, H0.shape)
    M = m0 * (M + M.T) / 2 / np.outer(w, w)
    return H0, M, w, x


def solve(kom, A, Y, s1, s2):
    mu, Phi = np.linalg.eigh(A)
    Yt = Phi.T @ Y @ Phi
    den = -kom + s1 * mu[:, None] + s2 * mu[None, :]
    B = Phi @ (Yt / den) @ Phi.T
    return B, np.abs(den).min(), mu


print("part 1: scan of near-resonances: the largest W(B)*gam_mix^3, W(B)*gam_mix over 40 samples x 6 depths")
stat = {}
for rep in range(40):
    H0, M, w, x = setup()
    A = H0 + M
    E = np.linalg.eigvalsh(H0)
    n = len(w)
    Y = rng.choice([-1.0, 1.0], size=(n, n)) / np.outer(w, w)
    for s1, s2 in ((1, 1), (1, -1), (-1, -1)):
        mu = np.linalg.eigvalsh(A)
        pool = np.concatenate((mu, E))
        for kind in ("mu-mu", "E-mu", "E-E"):
            i, j = rng.integers(0, n, 2)
            if s1 * s2 < 0 and i == j:
                j = (j + 1) % n
            base = {"mu-mu": s1 * mu[i] + s2 * mu[j], "E-mu": s1 * E[i] + s2 * mu[j], "E-E": s1 * E[i] + s2 * E[j]}[kind]
            for dep in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
                kom = base + dep
                B, gA, _ = solve(kom, A, Y, s1, s2)
                gmix = np.abs(-kom + s1 * pool[:, None] + s2 * pool[None, :]).min()
                WB = (np.outer(w, w) * np.abs(B)).max()
                key = (kind, dep)
                cur = stat.setdefault(key, [0, 0, 0, 0])
                cur[0] = max(cur[0], WB)
                cur[1] = max(cur[1], WB * gmix)
                cur[2] = max(cur[2], WB * gmix ** 3)
                cur[3] = max(cur[3], gA / gmix)
for key in sorted(stat):
    s = stat[key]
    print(f"  {key[0]:6s} depth {key[1]:.0e}: max W(B) = {s[0]:.2e}, max W(B)*gam_mix = {s[1]:.2e}, max W(B)*gam_mix^3 = {s[2]:.2e}, max gam_A/gam_mix = {s[3]:.1e}")

print("part 2: Lipschitz part. dY = 0, d(k.omega) = h, dM of weighted size h/8. W(dB)/h against gam_mix")
for dep in (1e-1, 1e-2, 1e-3):
    worst = 0
    worst2 = 0
    for rep in range(40):
        H0, M, w, x = setup()
        n = len(w)
        A = H0 + M
        mu = np.linalg.eigvalsh(A)
        E = np.linalg.eigvalsh(H0)
        pool = np.concatenate((mu, E))
        Y = rng.choice([-1.0, 1.0], size=(n, n)) / np.outer(w, w)
        i, j = rng.integers(0, n, 2)
        kom = mu[i] + mu[j] + dep
        h = dep * 1e-3
        dM = rng.uniform(-1, 1, (n, n))
        dM = h / 8 * (dM + dM.T) / 2 / np.outer(w, w)
        B, _, _ = solve(kom, A, Y, 1, 1)
        B2, _, _ = solve(kom + h, A + dM, Y, 1, 1)
        g = np.abs(-kom + pool[:, None] + pool[None, :]).min()
        WdB = (np.outer(w, w) * np.abs(B2 - B)).max() / h
        worst = max(worst, WdB * g ** 2)
        worst2 = max(worst2, WdB * g ** 6)
    print(f"  depth {dep:.0e}: max W(dB)/h*gam^2 = {worst:.2e}, max W(dB)/h*gam^6 = {worst2:.2e}")

print("part 3: identities (1)-(4) of the bootstrap, checked on one example (residuals)")
H0, M, w, x = setup()
A = H0 + M
E, psi = np.linalg.eigh(H0)
n = len(w)
Y = rng.choice([-1.0, 1.0], size=(n, n)) / np.outer(w, w)
for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    kom = 3.7
    B, _, _ = solve(kom, A, Y, s1, s2)
    r0 = np.abs(-kom * B + s1 * A @ B + s2 * B @ A - Y).max()
    m = 7
    lhs = (-kom + s2 * E[m]) * (B @ psi[:, m]) + s1 * A @ B @ psi[:, m]
    rhs = Y @ psi[:, m] - s2 * B @ M @ psi[:, m]
    r2 = np.abs(lhs - rhs).max()
    L = (-kom + s1 * E[:, None] + s2 * E[None, :]) * (psi.T @ B @ psi)
    R = psi.T @ Y @ psi - s1 * (M @ psi).T @ (B @ psi) - s2 * (B.T @ psi).T @ (M @ psi)
    r4 = np.abs(L - R).max()
    print(f"  s=({s1:+d},{s2:+d}): eq {r0:.1e}, step (2) {r2:.1e}, step (4) {r4:.1e}")
