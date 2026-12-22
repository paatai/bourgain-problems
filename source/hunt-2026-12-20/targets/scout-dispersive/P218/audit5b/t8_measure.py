"""Audit 5B, item B: the excluded parameter set of Proposition 6, by direct sampling.

d = 1, box of n sites, b excited sites (removed), H_0 = restriction of eps*Delta+V to the other sites (independent of xi).
omega(xi) = xi + small Lipschitz function, M(xi) = small symmetric Lipschitz matrix; both saturate (N1) up to a factor < 1, and they
are "nasty": M contains the terms -g*(xi_1 - xi_1^0) on the diagonal so that the eigenvalues of A follow xi as fast as (N1) allows.

(1) fraction of xi in I^b that violates (3.3) for some 0 < |k| <= K, compared with the bound (3.2)/|I|^b, for several gam: linear in gam?
(2) for random lines xi_i -> xi (i = index of the largest |k_i|): diameter of {|d| < gam} against 4 gam, all k, all functions d.
"""
import itertools
import sys

import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
Vs = 1.0
I = 2 * (Vs + 1)


def setup(n, b, eps):
    m = n - b
    V = rng.uniform(-Vs, Vs, n)
    S = np.sort(rng.choice(np.arange(1, n - 1), b, replace=False))
    keep = [x for x in range(n) if x not in S]
    H = np.diag(V) + eps * (np.eye(n, k=1) + np.eye(n, k=-1))
    H0 = H[np.ix_(keep, keep)]
    xi0 = rng.uniform(-1, 1, b)
    # M(xi) = sum_i M_i * phi(xi_i), M_i symmetric with operator norm 1/8, phi 1-Lipschitz bounded
    Ms = []
    for i in range(b):
        A = rng.normal(size=(m, m))
        A = A + A.T
        if i == 0:
            A = np.eye(m)
        Ms.append(A / np.linalg.norm(A, 2) / 8 * .98)
    W = rng.normal(size=(b, b))
    W = W / np.abs(W).sum(0).max() / 8 * .98            # columns: sum_l |d(omega_l - xi_l)/d xi_i| <= 1/8

    def om(xi):
        return xi + W @ np.sin(xi - xi0)

    def A(xi):
        return H0 + sum(M * np.sin(x - x0) for M, x, x0 in zip(Ms, xi, xi0))

    return H0, om, A


def nus(H0, A):
    return np.concatenate([np.linalg.eigvalsh(A), np.linalg.eigvalsh(H0)])


def min_div(kom, nu):
    """smallest value of the functions in (3.3) for all k (kom = vector of k.omega)"""
    s1 = np.concatenate([nu, -nu])
    s2 = np.add.outer(s1, s1).ravel()
    allv = np.sort(np.concatenate([[0.0], s1, s2]))
    p = np.searchsorted(allv, -kom).clip(1, len(allv) - 1)
    return np.minimum(np.abs(allv[p] + kom), np.abs(allv[p - 1] + kom)).min()


for n, b, K, N in ((8, 1, 8, 20000), (8, 2, 5, 20000), (10, 3, 3, 8000)):
    ks = np.array([k for k in itertools.product(range(-K, K + 1), repeat=b) if 0 < sum(map(abs, k)) <= K])
    gams = np.array([1e-3, 1e-4, 1e-5, 1e-6])
    cnt = np.zeros(len(gams))
    for _ in range(N // 100):
        H0, om, A = setup(n, b, .01)
        for _ in range(100):
            xi = rng.uniform(-I / 2, I / 2, b)
            cnt += min_div(ks @ om(xi), nus(H0, A(xi))) < gams
    frac = cnt / N
    bound = 84 * n ** 2 * (2 * K + 1) ** b * gams / I
    print(f"n={n} b={b} K={K}: gam {gams}: excluded fraction {np.round(frac, 5)}, bound (3.2) {np.round(bound, 4)}")

# (2) slices
worst = 0.
slow = 1e9
for trial in range(60):
    b = int(rng.integers(1, 4))
    H0, om, A = setup(8, b, .01)
    k = rng.integers(-4, 5, b)
    if not k.any():
        continue
    i = int(np.abs(k).argmax())
    xi = rng.uniform(-I / 2, I / 2, b)
    ts = np.linspace(-I / 2, I / 2, 4001)
    vals = []
    for t in ts:
        x = xi.copy(); x[i] = t
        nu = nus(H0, A(x))
        s1 = np.concatenate([[0.0], nu, -nu])
        vals.append(k @ om(x) + np.concatenate([s1, np.add.outer(s1[1:], s1[1:]).ravel()]))
    vals = np.array(vals)                                  # (t, function)
    # slowest speed between any two parameters of the slice: enough to look at neighbours if monotone; test all with a stride
    dv = np.abs(np.diff(vals, axis=0)) / np.diff(ts)[:, None]
    sg = np.sign(np.diff(vals, axis=0))
    assert (np.abs(sg.sum(0)) == len(ts) - 1).all(), "a divisor is not monotone"
    slow = min(slow, dv.min())
print(f"slices: every divisor is monotone in xi_i; slowest speed {slow:.3f} (claim: >= 5/8 = 0.625), "
      f"so diam <= {2/slow:.2f} gam (claim: <= 4 gam)")
