# Floating-point SANITY CHECK of the construction in CONSTRUCTOR.md (Theorem 1). Not part of any proof.
# Random systems x_1..x_n in l_1^m (counting measure). Checks, per instance:
#  (a) Lemma A per coefficient vector: int max_i |l_i x_i| >= (E||sum eps_i l_i x_i||_1 / |l|_1)^2 |l|_1,
#      with the Rademacher average computed by full enumeration of signs;
#  (b) LP duality in Lemma B: max-min assignment value = min over w of int max_i w_i |x_i| (sum w = 1);
#  (c) Lemma C colouring (Perron-weighted local search, t colours): own-class out-weight <= 2/t;
#      also the elementary product colouring (k^2 colours): own-class out-weight <= 1/k;
#  (d) every colour class is (alpha - own-class load)-good, where alpha = assignment value (the proof's bound),
#      by computing min ||sum_A l_i x_i||_1 over |l|_1 = 1 exactly (one LP per sign orthant).
import itertools
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(20261221)


def random_system(n, m, k):
    X = np.zeros((m, n))
    for i in range(n):
        S = rng.choice(m, size=k, replace=False)
        X[S, i] = rng.choice([-1.0, 1.0], size=k) * (0.2 + rng.random(k))
        X[:, i] /= np.abs(X[:, i]).sum()
    return X


def rad_avg(X, lam):
    n = X.shape[1]
    tot = 0.0
    for eps in itertools.product([-1.0, 1.0], repeat=n):
        tot += np.abs(X @ (np.array(eps) * lam)).sum()
    return tot / 2 ** n


def assignment(A):
    m, n = A.shape
    nv = m * n + 1
    c = np.zeros(nv); c[-1] = -1.0
    rows, b = [], []
    for t in range(m):
        r = np.zeros(nv); r[t * n:(t + 1) * n] = 1.0; rows.append(r); b.append(1.0)
    for i in range(n):
        r = np.zeros(nv); r[[t * n + i for t in range(m)]] = -A[:, i]; r[-1] = 1.0; rows.append(r); b.append(0.0)
    res = linprog(c, A_ub=np.array(rows), b_ub=b, bounds=[(0, None)] * nv, method="highs")
    return res.x[:-1].reshape(m, n), res.x[-1]


def maxfun_dual(A):
    m, n = A.shape
    nv = n + m  # w (n), u (m)
    c = np.zeros(nv); c[n:] = 1.0
    rows, b = [], []
    for t in range(m):
        for i in range(n):
            r = np.zeros(nv); r[i] = A[t, i]; r[n + t] = -1.0; rows.append(r); b.append(0.0)
    Aeq = np.zeros((1, nv)); Aeq[0, :n] = 1.0
    res = linprog(c, A_ub=np.array(rows), b_ub=b, A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * nv, method="highs")
    return res.fun


def colour_product(W, k):
    n = W.shape[0]
    c1, c2 = [None] * n, [None] * n
    for i in reversed(range(n)):
        loads = [sum(W[i, j] for j in range(i + 1, n) if c1[j] == col) for col in range(k)]
        c1[i] = int(np.argmin(loads))
    for i in range(n):
        loads = [sum(W[i, j] for j in range(i) if c2[j] == col) for col in range(k)]
        c2[i] = int(np.argmin(loads))
    return [(c1[i], c2[i]) for i in range(n)]


def colour_perron(W, t, eps=1e-9):
    n = W.shape[0]
    rs = W.sum(axis=1)
    We = (1 - eps) * W + ((eps + (1 - eps) * (1 - rs)) / (n - 1))[:, None]
    np.fill_diagonal(We, 0.0)
    vals, vecs = np.linalg.eig(We.T)
    u = np.real(vecs[:, np.argmin(np.abs(vals - 1.0))])
    u = u / u.sum()
    assert (u > 0).all()
    B = u[:, None] * We
    S = B + B.T
    c = list(rng.integers(0, t, size=n))
    improved = True
    while improved:
        improved = False
        for i in range(n):
            cost = [sum(S[i, j] for j in range(n) if j != i and c[j] == s) for s in range(t)]
            s = int(np.argmin(cost))
            if cost[s] < cost[c[i]] - 1e-15:
                c[i] = s
                improved = True
    return c


def lower_l1_const(XA):
    m, a = XA.shape
    best = np.inf
    for sig in itertools.product([-1.0, 1.0], repeat=a - 1):
        sig = np.array((1.0,) + sig)
        nv = a + m
        c = np.zeros(nv); c[a:] = 1.0
        rows, b = [], []
        for t in range(m):
            r = np.zeros(nv); r[:a] = XA[t]; r[a + t] = -1.0; rows.append(r); b.append(0.0)
            r = np.zeros(nv); r[:a] = -XA[t]; r[a + t] = -1.0; rows.append(r); b.append(0.0)
        for i in range(a):
            r = np.zeros(nv); r[i] = -sig[i]; rows.append(r); b.append(0.0)
        Aeq = np.zeros((1, nv)); Aeq[0, :a] = sig
        bounds = [(None, None)] * a + [(0, None)] * m
        res = linprog(c, A_ub=np.array(rows), b_ub=b, A_eq=Aeq, b_eq=[1.0], bounds=bounds, method="highs")
        best = min(best, res.fun)
    return best


def check_classes(X, W, col):
    classes = {}
    for i, cl in enumerate(col):
        classes.setdefault(cl, []).append(i)
    max_load = max(sum(W[i, j] for j in cls if j != i) for cls in classes.values() for i in cls)
    min_good = min(lower_l1_const(X[:, cls]) for cls in classes.values())
    return len(classes), max_load, min_good


for trial in range(6):
    n, m, ksup = 12, 30, int(rng.integers(3, 9))
    X = random_system(n, m, ksup)
    A = np.abs(X)
    worst_a = np.inf
    for _ in range(20):
        lam = rng.standard_normal(n) * (rng.random(n) < 0.7)
        if not lam.any():
            continue
        g = rad_avg(X, lam) / np.abs(lam).sum()
        lhs = np.max(np.abs(X * lam), axis=1).sum()
        worst_a = min(worst_a, lhs - g * g * np.abs(lam).sum())
    rho, alpha = assignment(A)
    dual = maxfun_dual(A)
    W = np.array([[0.0 if i == j else rho[:, j] @ A[:, i] for j in range(n)] for i in range(n)])
    k = int(np.ceil(2.0 / alpha))
    ncl_p, load_p, good_p = check_classes(X, W, colour_product(W, k))
    t = int(np.ceil(4.0 / alpha))
    ncl_b, load_b, good_b = check_classes(X, W, colour_perron(W, t))
    # key estimate on random 2-colourings: class constant >= min_i (d_i - W_A(i))
    d = np.array([rho[:, i] @ A[:, i] for i in range(n)])
    key_ok = True
    for _ in range(3):
        mask = rng.random(n) < 0.5
        for cls in (np.flatnonzero(mask), np.flatnonzero(~mask)):
            if len(cls) == 0:
                continue
            bound = min(d[i] - sum(W[i, j] for j in cls if j != i) for i in cls)
            key_ok &= lower_l1_const(X[:, cls]) >= bound - 1e-7
    print(f"trial {trial}: support {ksup}, LemmaA slack min {worst_a:.4f} (>=0 expected), "
          f"alpha {alpha:.4f} vs dual {dual:.4f}; "
          f"product colouring k={k}: classes {ncl_p}, max load {load_p:.4f} (<= {1.0 / k:.4f}), "
          f"min class const {good_p:.4f} (>= {alpha - 1.0 / k:.4f}); "
          f"Perron colouring t={t}: classes {ncl_b}, max load {load_b:.4f} (<= {2.0 / t:.4f}), "
          f"min class const {good_b:.4f} (>= {alpha - 2.0 / t:.4f}); "
          f"key estimate on random halves holds: {key_ok}")
