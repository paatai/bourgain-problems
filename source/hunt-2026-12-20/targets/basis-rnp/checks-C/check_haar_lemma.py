"""Sanity checks for Lemma H (Haar lemma) in PCP-PARTIAL-2.md.  Not a part of the proof.

1. The matrix of the multiplication with 1_[0,t) in the Haar basis: size of the entries on the chain,
   0/1 diagonal off the chain.
2. Norms of the partial sum operators R_{J,m} of the basis (1_J x_l) on
       |||a||| = ||a_0||_F + N((a_I)) + D^{-1/2} H(a)
   for F = l_1^D, l_inf^D and quotient/subspace type norms, and for several F-valued norms N that are spreading and
   unconditional, but not all symmetric (lower estimate of the operator norm by a random search).
One process, one thread.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

rng = np.random.default_rng(20261222)


def haar(h):
    """rows: h_0 = 1, then h_I by levels j = 0..h-1; columns: the 2^h intervals of length 2^-h. L_2-normalized functions."""
    n = 2 ** h
    rows = [np.ones(n)]
    lev = []
    for j in range(h):
        ln = n >> j
        for i in range(2 ** j):
            v = np.zeros(n)
            v[i * ln:i * ln + ln // 2] = 2 ** (j / 2)
            v[i * ln + ln // 2:(i + 1) * ln] = -2 ** (j / 2)
            rows.append(v)
            lev.append((j, i))
    return np.array(rows), lev


def check_matrix(h):
    H, lev = haar(h)
    n = 2 ** h
    worst = 0.0
    maxrow = 0.0
    for t in range(1, n):
        Q = (H[:, :t] @ H[:, :t].T) / n
        T = Q[1:, 1:]
        for a, (j, i) in enumerate(lev):
            ln = n >> j
            ina = i * ln < t < (i + 1) * ln
            for b, (j2, i2) in enumerate(lev):
                ln2 = n >> j2
                inb = i2 * ln2 < t < (i2 + 1) * ln2
                if ina and inb and a != b:
                    worst = max(worst, abs(T[a, b]) / (0.5 * 2 ** (-abs(j - j2) / 2)))
                elif a != b:
                    assert abs(T[a, b]) < 1e-12
                else:
                    assert -1e-12 <= T[a, a] <= 1 + 1e-12
        maxrow = max(maxrow, np.abs(Q).sum(axis=1).max(), np.abs(Q).sum(axis=0).max())
    return worst, maxrow


# ---- F-norms -------------------------------------------------------------------------------------------------
def f_l1(x):
    return np.abs(x).sum(axis=-1)


def f_linf(x):
    return np.abs(x).max(axis=-1)


def make_poly(D, k):
    """norm sup_i |<f_i, x>| with coordinate functionals and k random sign functionals / sqrt(D): unit vectors have norm 1."""
    A = np.vstack([np.eye(D), rng.choice([-1.0, 1.0], size=(k, D))])
    return lambda x: np.abs(x @ A.T).max(axis=-1)


# ---- F-valued sequence norms (order = Haar order by levels) ------------------------------------------------------
def N_lp(p):
    return lambda fn, x: (fn(x) ** p).sum() ** (1 / p)


def N_sup(fn, x):
    return fn(x).max()


def N_l1_of_sum(fn, x):          # sup over signs is too expensive: use l_2-sum maximum with l_1 of a weaker norm (as in the notes)
    return max(np.abs(x).max(axis=-1).sum() / 4, np.sqrt((fn(x) ** 2).sum()))


def N_order(fn, x):
    """spreading, unconditional, not symmetric: sup over n_1<n_2<... of sum ||x_{n_i}|| / i^{1/2} (dynamic programme)."""
    v = fn(x)
    m = len(v)
    best = np.full(m + 1, -1.0)
    best[0] = 0.0
    for u in v:
        for i in range(m, 0, -1):
            if best[i - 1] >= 0:
                best[i] = max(best[i], best[i - 1] + u / np.sqrt(i))
    return best.max()


def triple(fn, N, a, D, lev):
    w = np.array([2 ** (j / 4) for j, _ in lev])
    return fn(a[0]) + N(fn, a[1:]) + D ** -0.5 * np.sqrt(((w[:, None] * a[1:]) ** 2).sum())


def search(D, h, fn, N, trials):
    H, lev = haar(h)
    n = 2 ** h
    worst = 0.0
    for it in range(trials):
        kind = it % 4
        if kind == 0:
            vals = rng.standard_normal((n, D))
        elif kind == 1:
            vals = np.cumsum(rng.standard_normal((n, D)), axis=0)
            vals -= rng.random() * vals.mean(axis=0)
        elif kind == 2:
            c = rng.standard_normal((n, D)) * (np.array([1.0] + [2 ** (-rng.random() * 1.5 * j) for j, _ in lev])[:, None])
            vals = H.T @ c
        else:
            c = np.zeros((n, D))
            idx = rng.choice(n, size=min(n, 3), replace=False)
            c[idx] = rng.standard_normal((len(idx), D))
            vals = H.T @ c
        a = H @ vals / n
        base = triple(fn, N, a, D, lev)
        for _ in range(6):
            J = rng.integers(n)
            m = rng.integers(0, D + 1)
            v2 = np.zeros_like(vals)
            v2[:J] = vals[:J]
            v2[J, :m] = vals[J, :m]
            worst = max(worst, triple(fn, N, H @ v2 / n, D, lev) / base)
    return worst


if __name__ == "__main__":
    for h in (2, 3, 4, 5, 6):
        w, r = check_matrix(h)
        print(f"h={h}: max |entry| / (2^(-d/2)/2) on the chain = {w:.4f} (must be <= 1);  max row/column sum of |Q_t| = {r:.4f}")
    for D in (2, 4, 8):
        h = max(3, int(np.ceil(np.log2(D))) + 2)
        norms = {"l1": f_l1, "linf": f_linf, "poly": make_poly(D, 3 * D)}
        seqs = {"l1": N_lp(1), "l2": N_lp(2), "l4": N_lp(4), "sup": N_sup, "mix": N_l1_of_sum, "order": N_order}
        for fnm, fn in norms.items():
            out = []
            for snm, N in seqs.items():
                tr = 40 if snm == "order" else 400
                out.append(f"{snm}:{search(D, h, fn, N, tr):.2f}")
            print(f"D={D} h={h} F={fnm:5s} largest ratio found  " + "  ".join(out))
