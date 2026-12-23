"""Numerical stress test of the CLAIM in Step 7 of BLIND-A.md (basis constant < 24 of the u_ij), by the CCP auditor.

The CLAIM uses only (7.1)-(7.4) and Lemmas C, D; the smallness of tau is needed only in Step 8.  So it can be tested for
small r with delta = 6 (2/3)^r (equality in (7.2), eta = 0).  u = U f + delta sum a_ij e_ij.

Joint norm of U(S) and the Hilbert space: only (7.3), (7.4) are known.  The "worst" version below is an upper bound for
the ratio over all joint norms max(||g||, |z + Bg|_2) with ||B|| <= 1.
Second column: the variant of the auditor with e_ij replaced by e_ij - (mean over i of e_ij) (no Step 8 needed; see
AUDIT-CCP.md, Section 9).  Its bound for eta = 0 is 19 + 2 (2 + tau), tau = delta sqrt(N) n; for these small r tau is
not small, so the bound is printed too.  Search: random starts and hill climbing.  Weak evidence only.
"""
import numpy as np

rng = np.random.default_rng(4242)
W = 1.5


def haar(r):
    N = 2 ** r
    rows, lev = [np.ones(N)], [0]
    for k in range(r):
        L = N >> k
        for j in range(2 ** k):
            v = np.zeros(N)
            v[j * L:j * L + L // 2] = 1
            v[j * L + L // 2:(j + 1) * L] = -1
            rows.append(v)
            lev.append(k)
    return np.array(rows), np.array(lev)


def make_F(n, kind):
    if kind == "linf":
        A = np.eye(n)
    elif kind == "l1":
        A = np.array([[1 if (k >> i) & 1 else -1 for i in range(n)] for k in range(2 ** (n - 1))], float)
    else:
        A = np.vstack([np.eye(n), rng.choice([-1.0, 1.0], size=(3 * n, n)) * rng.uniform(0.6, 1, size=(3 * n, n))])
    return A                                             # rows |.| <= 1, contains or dominates the coordinates: Auerbach basis e_l


def seqnorm(A, x0, x, model):
    n0 = np.abs(A @ x0).max()
    v = np.abs(x @ A.T).max(1)
    if model == "l1":
        return n0 + 2 * v.sum()
    if model == "l2":
        return np.sqrt(n0 ** 2 + 2 * (v ** 2).sum())
    if model == "linf":
        return max(n0, v.max())
    if model == "c":
        return max(n0, np.abs((x + x0) @ A.T).max())
    if model == "c+mixed":                               # c-type for all functionals and l_1 for the first coordinate
        return max(n0, np.abs((x + x0) @ A.T).max(), abs(x0[0]) + np.abs(x[:, 0]).sum())
    if model == "lorentz":
        s = np.sort(v)[::-1]
        return n0 + (s / np.sqrt(np.arange(1, len(s) + 1))).sum()
    raise ValueError


def make(r, n, A, model):
    H, lev = haar(r)
    N = 2 ** r
    delta = 6 * (2 / 3) ** r
    scale = (2.0 / W) ** lev / N
    scale[0] = 1.0 / N

    def Unorm(a):
        c = (H @ a) * scale[:, None] / np.sqrt(n)        # f = sum a_ij 1_{A_i} f_j, f_j = n^{-1/2} e_j
        return seqnorm(A, c[0], c[1:], model)

    def ratio(a, k):
        b = a.reshape(-1).copy()
        b[k:] = 0
        b = b.reshape(N, n)
        g, g1 = Unorm(a), Unorm(b)
        z, z1 = delta * np.linalg.norm(a), delta * np.linalg.norm(b)
        r1 = (g1 + z1) / max(g, z - g, z / 2)
        z0, z01 = delta * np.linalg.norm(a - a.mean(0)), delta * np.linalg.norm(b - b.mean(0))
        r2 = (g1 + z01) / max(g, z0 - g, z0 / 2)
        return r1, r2

    return H, lev, N, ratio


tot = [0.0, 0.0]
for n, r in [(2, 4), (3, 5), (4, 6)]:
    for kind in ["linf", "l1", "rand"]:
        A = make_F(n, kind)
        for model in ["l1", "l2", "linf", "c", "c+mixed", "lorentz"]:
            H, lev, N, ratio = make(r, n, A, model)
            best = [0.0, 0.0]
            for which in (0, 1):
                for start in range(14):
                    e = rng.uniform(0, 1.3)
                    if start % 3 == 0:
                        a = np.tile(rng.normal(size=n), (N, 1)) + 0.05 * rng.normal(size=(N, n))
                    elif start % 3 == 1:
                        a = H.T @ (rng.normal(size=(N, n)) * (2.0 ** (-lev * e))[:, None])
                    else:
                        a = np.zeros((N, n)); a[rng.integers(0, N)] = rng.normal(size=n)
                    k = int(rng.integers(1, N * n))
                    cur, step = ratio(a, k)[which], 0.5
                    for it in range(260):
                        if it % 5 == 4:
                            k2 = int(rng.integers(1, N * n)); t = a
                        else:
                            k2 = k
                            d = H.T @ (rng.normal(size=(N, n)) * (2.0 ** (-lev * rng.uniform(0, 1.5)))[:, None]
                                       * (rng.random((N, 1)) < rng.choice([1.0, 0.1])))
                            m = np.abs(d).max()
                            t = a + d * (step * np.abs(a).max() / m if m > 0 else 0)
                        new = ratio(t, k2)[which]
                        if new > cur:
                            a, k, cur = t, k2, new
                        elif k2 == k:
                            step = max(0.97 * step, 1e-3)
                    best[which] = max(best[which], cur)
            tot = [max(x, y) for x, y in zip(tot, best)]
            bv = 19 + 2 * (2 + 6 * (2 / 3) ** r * np.sqrt(N) * n)
            print("n=%d r=%d F=%-5s model=%-8s largest ratio: BLIND-A %.2f (bound 23)  variant %.2f (bound %.1f)" % (n, r, kind, model, *best, bv), flush=True)
print("overall: BLIND-A %.2f (claim with eta = 0: <= 23), variant %.2f" % tuple(tot))
