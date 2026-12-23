"""(a) Lemma 17: constants.  Random self-adjoint matrices H_big, a set Lam, two eigenvectors with small tails.
(b) Lemma 18: the number of pairs (I,t) with f_I(t)=b is at most m n^{m-1}; count of sign changes on a fine grid
    (a lower bound for the number of solutions), and Monte Carlo of the averaged inequality.
(c) Lemma 24: (7.1) and (7.2) with the explicit R of the proof, for operators on long intervals (d=1);
    the constant C_1 is computed (tail of the geometric series).
Fixed seed, one core.
"""
from itertools import permutations
import numpy as np

rng = np.random.default_rng(11)

print("(a) Lemma 17")
worst_a = worst_b = worst_c = 0.0
cases = 0
for _ in range(6000):
    n1, n2 = rng.integers(2, 7), rng.integers(1, 5)
    n = n1 + n2
    # H_big = block operator with a small coupling, so that some eigenvectors live essentially in Lam
    A = rng.normal(size=(n1, n1)); A = (A + A.T) / 2
    if rng.random() < 0.6:                      # force a nearly double eigenvalue in Lam
        w, U = np.linalg.eigh(A)
        i = rng.integers(0, n1 - 1)
        w[i + 1] = w[i] + 10 ** rng.uniform(-5, -1)
        A = (U * w) @ U.T
    B = rng.normal(size=(n2, n2)); B = (B + B.T) / 2 + rng.choice([-1, 1]) * 3 * np.eye(n2)
    c = 10 ** rng.uniform(-4, -0.3)
    K = c * rng.normal(size=(n1, n2))
    H = np.block([[A, K], [K.T, B]])
    W1 = np.linalg.norm(H, 2)
    ev, U = np.linalg.eigh(H)
    HL = np.linalg.eigvalsh(H[:n1, :n1])
    tails = np.linalg.norm(U[n1:], axis=0)
    good = [i for i in range(n) if tails[i] <= 0.25]
    for i in good:
        for j in good:
            if i == j:
                continue
            z = max(tails[i], tails[j], 1e-14)
            cases += 1
            # (a): distance of E_i to spec(H_Lam) / (2 W1 zeta)
            worst_a = max(worst_a, np.min(np.abs(HL - ev[i])) / (2 * W1 * z))
            kap = abs(ev[i] - ev[j])
            rad = 2 * kap + 2 * W1 * z
            # (b): the second smallest distance to E_i must be <= rad
            second = np.sort(np.abs(HL - ev[i]))[1]
            worst_b = max(worst_b, second / rad)
print(f"  {cases} pairs; largest dist/(2 W1 zeta) in (a): {worst_a:.3f} <= 1;  largest second distance/(2 kappa+2 W1 zeta) in (b): {worst_b:.3f} <= 1")
print("  norm bookkeeping: |a1|^2+|a2|^2 <= 8/7, |a1|+|a2| <= sqrt(16/7) =", round((16 / 7) ** .5, 4), "<= 2, |a2| <= sqrt(8/7) <= 2")

print("(b) Lemma 18")


def lap(n):
    return np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1)


maxratio = 0
for n, m in ((4, 2), (5, 2), (6, 2), (4, 3), (5, 3)):
    top = 0
    for trial in range(12):
        v = rng.uniform(-1, 1, n)
        y = rng.integers(n)
        c = rng.integers(-3, 4, m).astype(float) if trial % 2 else rng.normal(size=m)
        if not np.any(c):
            c[0] = 1
        # grid in t, compactified: t = tan(s)
        s = np.linspace(-np.pi / 2 + 1e-6, np.pi / 2 - 1e-6, 20001)
        t = np.tan(s)
        A = rng.choice([0.2, 1.0]) * lap(n) + np.diag(v)
        A[y, y] = 0
        P = np.zeros((n, n)); P[y, y] = 1
        ev = np.linalg.eigvalsh(A[None] + t[:, None, None] * P[None])
        fI = np.stack([sum(c[j] * ev[:, I[j]] for j in range(m)) for I in permutations(range(n), m)], axis=1)
        for b in rng.normal(size=6) * 2:
            sg = np.sign(fI - b)
            top = max(top, int(np.sum(sg[1:] * sg[:-1] < 0)))
    deg = m
    for i in range(1, m):
        deg *= n - i
    print(f"  n={n} m={m}: largest number of sign changes {top}; exact degree bound m(n-1)...(n-m+1) = {deg}; printed bound m n^(m-1) = {m*n**(m-1)}")
    assert top <= deg
N = 6000
for n, m, eps in ((6, 2, 0.3), (5, 3, 0.3), (8, 2, 1.0), (6, 3, 1.0)):
    A = eps * lap(n)
    V = rng.uniform(-1, 1, size=(N, n))
    ev, U = np.linalg.eigh(A[None] + V[:, :, None] * np.eye(n)[None])
    y = n // 2
    p = U[:, y, :] ** 2
    for c in (np.array([1.0, -1.0, 0.0][:m]) if m == 2 else np.array([1.0, 1.0, -2.0]), np.ones(m), np.array([1.0, -2.0, 1.0][:m])):
        for eta in (0.02, 0.2):
            c0 = 0.3
            tot = np.zeros(N)
            for I in permutations(range(n), m):
                f = sum(c[j] * ev[:, I[j]] for j in range(m)) - c0
                q = np.abs(sum(c[j] * p[:, I[j]] for j in range(m)))
                tot += q * (np.abs(f) <= eta)
            lhs, se = tot.mean(), tot.std() / N ** .5
            rhs = 2 * 0.5 * m * n ** (m - 1) * eta
            assert lhs - 4 * se <= rhs
            print(f"  n={n} m={m} eps={eps} c={c} eta={eta}: E = {lhs:.4f} +- {se:.4f} <= 2 rho m n^(m-1) eta = {rhs:.4f}")

print("(c) Lemma 24, d = 1, interval |x| <= 150, eps = 0.4, V uniform on [-1,1]")
d = 1
L = 150
xs = np.arange(-L, L + 1)
n = len(xs)
dist = np.abs(xs[:, None] - xs[None, :])
mu = 0.2                                    # any rate for which X is moderate, see the output for X
C1 = sum(np.exp(-mu * k / 4) * 2 for k in range(1, 4000))   # sum_{|y-x|>R} e^{-mu|x-y|/2} <= C1 e^{-mu R/4}
wr = 1e9
wd = 0
for trial in range(40):
    H = 0.4 * lap(n) + np.diag(rng.uniform(-1, 1, n))
    ev, U = np.linalg.eigh(H)
    a = np.abs(U)
    Q = a @ a.T
    X = 1 + np.sum((1 + np.abs(xs))[:, None] ** (-d - 1.0) * np.exp(mu / 2 * dist) * Q)
    for k in range(n):
        ix = int(np.argmax(a[:, k])); x = xs[ix]
        # (7.1) with mu_1 = mu/2
        wd = max(wd, np.max(a[ix, k] * a[:, k] / (X * (1 + abs(x)) ** (d + 1) * np.exp(-mu / 2 * dist[ix]))))
        R = 1 + 4 / mu * np.log(2 * C1 * X * (1 + abs(x)) ** (d + 1))
        wr = min(wr, a[ix, k] ** 2 * 2 * (2 * R + 1) ** d)
    if trial < 3:
        print(f"  sample {trial}: X = {X:.1f}")
print(f"  (7.1): largest quotient left/right {wd:.3f} <= 1;  (7.2): smallest |psi(x)|^2 * 2(2R+1)^d = {wr:.2f} >= 1")
