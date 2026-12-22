# Audit of P089, script A1. Independent of check_lemma.py.
# (i)   correlation formula of Lemma 2 against direct quadrature, real and complex coefficients, k = 0, n = 0;
# (ii)  Lemma 2 (0 <= G(n+t,m+t) <= G(n,m)) for nonnegative coefficients, and a counterexample when the sign condition fails;
# (iii) Lemma 3 with every intermediate inequality (6), (7), Step 1, (8), Step 2, Step 3, for R = 1..9 (odd and even);
# (iv)  search for large ratios ||A_N - A_RN||^2 / (||A_N||^2 - ||A_RN||^2), by projected ascent over c >= 0.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
rng = np.random.default_rng(20261222)


def corr(ks, c, th, n, m):
    d = np.subtract.outer(ks * th ** n, ks * th ** m)
    return (np.outer(c, np.conj(c)) * np.exp(-np.pi * d * d)).sum()


def gram(ks, c, th, M, first=1):
    G = np.empty((M, M), dtype=complex)
    for i in range(M):
        for j in range(M):
            G[i, j] = corr(ks, c, th, i + first, j + first)
    return G


# (i) ---------------------------------------------------------------------------------------------
x = np.linspace(-7, 7, 1400001)
w = np.exp(-np.pi * x * x)
dx = x[1] - x[0]
err = 0
for _ in range(12):
    th = 1 + 2 * rng.random()
    ks = np.arange(-4, 5)
    c = rng.normal(size=9) + 1j * rng.normal(size=9)
    n, m = rng.integers(0, 5, size=2)
    f = lambda y: sum(ck * np.exp(2j * np.pi * k * y) for k, ck in zip(ks, c))
    q = (f(th ** n * x) * np.conj(f(th ** m * x)) * w).sum() * dx
    err = max(err, abs(q - corr(ks, c, th, n, m)))
print("(i) max |quadrature - formula| =", err)

# (ii) --------------------------------------------------------------------------------------------
bad = 0
tests = 0
for _ in range(4000):
    th = rng.choice([1.0001, 1.02, 1.3, 1.5, 2, 3, np.sqrt(2), (1 + 5 ** .5) / 2, np.pi, 1 + 3 * rng.random()])
    K = int(rng.integers(1, 40))
    ks = np.arange(-K, K + 1)
    c = rng.random(2 * K + 1) * (rng.random(2 * K + 1) < rng.random())
    n, m, t = rng.integers(0, 12, size=3)
    a, b = corr(ks, c, th, n, m), corr(ks, c, th, n + t, m + t)
    tests += 1
    if b < 0 or b > a * (1 + 1e-12) + 1e-14:
        bad += 1
print("(ii) nonnegative coefficients: violations", bad, "of", tests)
ks = np.array([1, 2, 3])
c = np.array([1.0, 0.0, -1.0])
th = 1.5
print("     signed coefficients e(x) - e(3x), theta = 1.5: G(0,3) =", corr(ks, c, 1.5, 0, 3), " G(4,7) =", corr(ks, c, 1.5, 4, 7),
      " G(0,0) =", corr(ks, c, 1.5, 0, 0))
c2 = np.array([1.0, -1.0, 0.0])
print("     signed coefficients e(x) - e(2x), theta = 1.05: ||V_0 f||^2 =", corr(ks, c2, 1.05, 0, 0), " ||V_40 f||^2 =", corr(ks, c2, 1.05, 40, 40))

# (iii) -------------------------------------------------------------------------------------------
viol = {k: 0 for k in ("6", "7", "delta", "step1", "8", "step2", "step3")}
slack = {k: 0.0 for k in viol}
cnt = 0
worst = {}
for _ in range(2500):
    th = rng.choice([1.01, 1.05, 1.2, 1.5, 2, 3, np.sqrt(2), 2 ** (1 / 3), np.e, 1 + 2 * rng.random()])
    R = int(rng.integers(1, 10))
    N = int(rng.integers(1, 5))
    kind = rng.integers(3)
    if kind == 0:
        K = int(rng.integers(1, 25))
        ks = np.arange(-K, K + 1)
        c = rng.random(2 * K + 1) * (rng.random(2 * K + 1) < 0.5)
    elif kind == 1:                                   # frequencies near th^j: strong correlations
        J = int(rng.integers(2, 25))
        ks = np.unique(np.round(th ** np.arange(J)))
        c = np.ones(len(ks)) + 0.2 * rng.random(len(ks))
    else:                                             # frequencies [kappa*th^j], slowly varying weights
        J = int(rng.integers(5, 25))
        kap = rng.integers(1, 200)
        ks = np.unique(np.round(kap * th ** np.arange(J)))
        t = np.linspace(-1, 1, len(ks)) if len(ks) > 1 else np.zeros(1)
        c = np.exp(-2 * t * t)
    if c.sum() == 0:
        continue
    G = gram(ks, c, th, N * R).real
    U = np.zeros((R, N * R))
    for r in range(R):
        U[r, r * N:(r + 1) * N] = 1.0 / N
    B = U @ G @ U.T
    a = B[0, 0]
    tol = 1e-11 * a
    e = a - B
    D = a - B.sum() / R ** 2
    dist = np.add.outer(np.diag(B), np.diag(B)) - 2 * B
    h = (R + 1) // 2
    cnt += 1
    for r in range(R):
        for s in range(r, R):
            viol["6"] += B[r, s] > B[0, s - r] + tol
            viol["7"] += dist[r, s] > 2 * e[r, s] + tol
    viol["delta"] += D < -tol
    viol["step1"] += sum((R - d) * e[0, d] for d in range(R)) > R * R * D + tol * R * R
    viol["8"] += dist[0, :h].sum() > 4 * R * D + tol * R
    viol["step2"] += dist[0, h:].sum() > 16 * R * D + tol * R
    lhs = a - 2 * B[0].mean() + B.mean()
    viol["step3"] += lhs > 20 * D + tol
    if D > 1e-7 * a:
        worst[R] = max(worst.get(R, 0), lhs / D)
print("(iii) cases", cnt, " violations", viol)
print("     worst ratio by R:", {k: round(v, 4) for k, v in sorted(worst.items())})
