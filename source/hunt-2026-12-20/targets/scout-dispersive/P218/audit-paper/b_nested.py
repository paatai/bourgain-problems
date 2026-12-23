"""Lemma 13 of the paper, (3.3):  E prod_j max(X_j - j + 1, 0) <= prod_j rho |I_j| |Lam|
for ARBITRARY bounded intervals I_1,...,I_r (not nested, not ordered), positive parts.
(a) Monte Carlo, d = 1 and d = 2, uniform law on [-1,1] (rho = 1/2), several choices of intervals,
    among them the bad order (large interval first) and disjoint intervals.
(b) the pointwise inequality of the proof:
      prod_j max(X_j-j+1,0) <= sum_x nu_x(I_1) prod_{j>=2} max(X_j^{(x)}-j+2,0)
    for random V and random independent copies of V_x.  It must hold for every sample.
Fixed seed, one core.
"""
import numpy as np

rng = np.random.default_rng(20261222)


def laplacian(shape):
    n = int(np.prod(shape))
    idx = np.arange(n).reshape(shape)
    A = np.zeros((n, n))
    for ax in range(len(shape)):
        a = np.take(idx, range(shape[ax] - 1), axis=ax).ravel()
        b = np.take(idx, range(1, shape[ax]), axis=ax).ravel()
        A[a, b] = A[b, a] = 1.0
    return A


def count(ev, I):
    return np.sum((ev >= I[0]) & (ev <= I[1]), axis=-1)


print("(a) Monte Carlo of (3.3); rho = 1/2, V uniform on [-1,1]")
N = 60000
viol = 0
for shape, eps in (((14,), 1.0), ((8,), 0.3), ((3, 3), 0.5), ((5,), 0.05)):
    A = eps * laplacian(shape)
    n = A.shape[0]
    V = rng.uniform(-1, 1, size=(N, n))
    ev = np.linalg.eigvalsh(A[None] + V[:, :, None] * np.eye(n)[None])
    fams = {
        "nested, small first": [(-0.05, 0.05), (-0.2, 0.2), (-0.5, 0.5)],
        "nested, LARGE first": [(-0.5, 0.5), (-0.2, 0.2), (-0.05, 0.05)],
        "disjoint": [(-0.6, -0.4), (0.0, 0.2), (0.5, 0.7)],
        "overlapping": [(-0.2, 0.1), (0.0, 0.3), (-0.05, 0.6)],
        "equal": [(-0.1, 0.1)] * 3,
        "wide": [(-2.0, 2.0), (-0.1, 0.1), (-0.3, 0.3)],
    }
    for name, Is in fams.items():
        for r in (2, 3):
            X = [count(ev, I) for I in Is[:r]]
            Y = np.ones(N)
            for j in range(r):
                Y = Y * np.maximum(X[j] - j, 0)          # j is 0-based: X_j - j + 1 with 1-based j
            lhs, se = Y.mean(), Y.std() / np.sqrt(N)
            rhs = np.prod([0.5 * (I[1] - I[0]) * n for I in Is[:r]])
            flag = "ok" if lhs - 4 * se <= rhs else "VIOLATED"
            viol += flag != "ok"
            print(f"  {str(shape):8s} eps={eps:<5} r={r} {name:20s} E = {lhs:9.5f} +- {se:.5f}   bound {rhs:9.5f}   {flag}")
print("  violations:", viol)

print("(b) pointwise inequality of the proof, random operators and random intervals")
tests = fails = tight = 0
for _ in range(4000):
    shape = [(4,), (6,), (2, 3), (3, 3), (2, 2, 2)][rng.integers(5)]
    eps = rng.choice([0.05, 0.3, 1.0])
    A = eps * laplacian(shape)
    n = A.shape[0]
    v = rng.uniform(-1, 1, n)
    w = rng.uniform(-1, 1, n)
    r = rng.integers(2, 5)
    Is = [tuple(np.sort(rng.uniform(-1.5, 1.5, 2))) for _ in range(r)]
    ev, U = np.linalg.eigh(A + np.diag(v))
    lhs = 1
    for j in range(r):
        lhs *= max(count(ev, Is[j]) - j, 0)
    rhs = 0.0
    for x in range(n):
        v2 = v.copy()
        v2[x] = w[x]
        e2 = np.linalg.eigvalsh(A + np.diag(v2))
        nu = np.sum(U[x, (ev >= Is[0][0]) & (ev <= Is[0][1])] ** 2)
        t = nu
        for j in range(1, r):
            t *= max(count(e2, Is[j]) - (j - 1), 0)
        rhs += t
    tests += 1
    fails += lhs > rhs + 1e-9
    tight += lhs > 0 and rhs < 1.05 * lhs
print(f"  tests {tests}, failures {fails}, cases with equality up to 5 percent {tight}")
