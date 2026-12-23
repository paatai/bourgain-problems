# Audit of CONSTRUCTOR5, Proposition 6. Two tests.
# (1) Weighted bounds for the solution of  -kap B + s1 A B + s2 B A = Y,  A = H_0 + M, on a chain with S = {0}:
#     Y with |Y_xx'| = 1/(w_x w_x') and random signs, M with |M_xx'| <= 1/(w_x w_x') (all that (N2) allows),
#     kap chosen such that the smallest divisor (eigenvalues of A and of H_0, all combinations) is exactly gam.
#     Quotient  max w_x w_x' |B_xx'| * gam^3  (the text: <= Q^C) and the same with gam^1.
# (2) Size of the set removed by (3.3), Monte Carlo, against 84 |Lam|^2 (2K+1)^b gam |I|^(b-1).
import numpy as np
from scipy.linalg import solve_sylvester
rng = np.random.default_rng(5)

def chain(R, eps):
    X = np.array([x for x in range(-R, R + 1) if x != 0])
    H = np.diag(rng.uniform(-1, 1, len(X)))
    for i in range(len(X)):
        for j in range(len(X)):
            if abs(X[i] - X[j]) == 1:
                H[i, j] = eps
    return X, H

def solve_scaled(kap, A, s1, s2, Yw, w):
    # b = D B D, D = diag(w), solves (s1 D A D^-1 - kap) b + s2 b D^-1 A D = D Y D =: Yw.  Weights up to e^60 each:
    # solving for B itself in double precision and multiplying with w w' afterwards gives only rounding errors at the far corners
    # (a first version of this script did so and printed 1e17-1e19 for the longest chain with a = 1).
    A1 = s1 * (A * (w[:, None] / w[None, :])) - kap * np.eye(len(w))
    B1 = s2 * (A * (w[None, :] / w[:, None]))
    b = solve_sylvester(A1, B1, Yw)
    res = np.max(np.abs(A1 @ b + b @ B1 - Yw))
    return b, res

for R in (15, 30, 60):
    for a in (0.5, 1.0):
        worst = {}; resmax = 0
        for eps in (0.05,):
            for trial in range(60):
                X, H0 = chain(R, eps)
                w = np.exp(a * np.abs(X))
                m = rng.uniform(-1, 1, (len(X),) * 2); m = (m + m.T) / 2
                M = m / np.outer(w, w)
                A = H0 + M
                nu = np.concatenate([np.linalg.eigvalsh(A), np.linalg.eigvalsh(H0)])
                s1, s2 = rng.choice([-1, 1], 2)
                sums = np.sort((s1 * nu[:, None] + s2 * nu[None, :]).ravel())
                for gam in (1e-2, 1e-4, 1e-6):
                    # kap at distance exactly gam above a random sum whose gap to the next one is large enough
                    for _ in range(4000):
                        i = rng.integers(len(sums))
                        kap = sums[i] + gam
                        if np.min(np.abs(sums - kap)) >= gam * (1 - 1e-9):
                            break
                    else:
                        continue
                    b, res = solve_scaled(kap, A, s1, s2, rng.choice([-1.0, 1.0], (len(X),) * 2), w)
                    q = np.max(np.abs(b)); resmax = max(resmax, res)
                    worst[gam] = max(worst.get(gam, 0), q)
        print("chain -%d..%d, a=%.1f: " % (R, R, a) + ";  ".join(
            "gam=%.0e: max w w'|B| = %.2e, times gam %.2e, times gam^3 %.1e" % (g, v, v * g, v * g**3) for g, v in sorted(worst.items(), reverse=True)) + ";  residual <= %.0e" % resmax, flush=True)

# (2)
def measure(b, R, K, gam, n=200000):
    X, H0 = chain(R, 0.05)
    E = np.linalg.eigvalsh(H0)
    I = 2.0
    ks = [k for k in np.ndindex(*(2 * K + 1,) * b)]
    ks = np.array(ks) - K
    ks = ks[(np.abs(ks).sum(1) > 0) & (np.abs(ks).sum(1) <= K)]
    xi = rng.uniform(-I, I, (n, b))
    bad = np.zeros(n, bool)
    # omega = xi + h(xi) with Lipschitz constant 1/8 per coordinate; mu_a = E_a + (1/8) sin(xi_1): what (N1) allows
    om = xi + 0.12 / b * np.sin(xi.sum(1))[:, None]
    dmu = 0.12 * np.sin(xi[:, :1])
    for k in ks:
        t = om @ k
        bad |= np.abs(t) < gam
        nus = np.concatenate([np.repeat(E[None, :], n, 0), E[None, :] + dmu], 1)
        for s in (-1, 1):
            bad |= (np.abs(t[:, None] + s * nus) < gam).any(1)
        for s1 in (-1, 1):
            for s2 in (-1, 1):
                for j in range(nus.shape[1]):
                    bad |= (np.abs(t[:, None] + s1 * nus + s2 * nus[:, j:j + 1]) < gam).any(1)
    meas = bad.mean() * (2 * I) ** b
    bound = 84 * (2 * R + 1) ** 2 * (2 * K + 1) ** b * gam * (2 * I) ** (b - 1)
    return meas, bound

for b, R, K, gam in ((1, 3, 3, 1e-5), (2, 3, 2, 1e-5), (2, 3, 3, 3e-6)):
    m, B = measure(b, R, K, gam)
    print("(3.2): b=%d, |Lam|=%d, K=%d, gam=%.0e: removed measure %.2e, bound %.2e, quotient %.3f" % (b, 2 * R + 1, K, gam, m, B, m / B), flush=True)
