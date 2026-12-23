"""Independent numerical stress test of Section 2.4 (A), (B) of PCP-PARTIAL-2-frozen-1543.md.

E = functions constant on the intervals of D_h with values in F = (R^D, polyhedral norm), norm
|||a||| = ||a_0||_F + N((a_I)) + D^{-1/2} H((a_I)).  N runs over several norms on F^m that satisfy (N1)-(N3) with C = 1
(they are 1-spreading and suppression 1-unconditional), among them norms that are not l_p-sums and that treat the
coordinates of F differently.  For the basis 1_J x_l (lexicographic order) the largest ratio
|||partial sum of a||| / |||a||| is searched for by random starts and coordinate/subgradient ascent.
Claim: ratio <= 57 (C = 1).  This is weak evidence only (a maximum is only approached from below).
"""
import numpy as np

rng = np.random.default_rng(20261222)


def haar(h):
    n = 2 ** h
    rows = [np.ones(n)]
    lev = [0]
    for j in range(h):
        for r in range(2 ** j):
            w = n >> j
            v = np.zeros(n)
            v[r * w:r * w + w // 2] = 2 ** (j / 2)
            v[r * w + w // 2:(r + 1) * w] = -2 ** (j / 2)
            rows.append(v)
            lev.append(j)
    return np.array(rows), np.array(lev[1:])


def make_F(D, kind):
    if kind == "linf":
        A = np.eye(D)
    elif kind == "l1":
        A = np.array([[1 if (k >> i) & 1 else -1 for i in range(D)] for k in range(2 ** (D - 1))], float)
    else:
        A = np.vstack([np.eye(D), rng.normal(size=(4 * D, D))])
        A /= np.maximum(1.0, np.abs(A).sum(1, keepdims=True) / 1.6)
    # normalise: |x_l| = 1 for the unit vectors and coordinate functionals of norm <= 1 (Auerbach) is guaranteed by
    # the rows of the identity; rescale rows so that ||e_l|| = 1
    A = A / np.maximum(1.0, np.abs(A).max(1, keepdims=True))
    return A


def norms(A, b, which):
    """N(b) for b of shape (m, D)"""
    v = np.abs(b @ A.T).max(1)          # ||b_I||_F
    if which == "l1":
        return v.sum()
    if which == "l2":
        return np.sqrt((v ** 2).sum())
    if which == "linf":
        return v.max()
    if which == "lorentz":              # Lorentz type sum (weights k^{-1/2})
        s = np.sort(v)[::-1]
        return (s / np.sqrt(np.arange(1, len(s) + 1))).sum()
    if which == "mixed":                # first coordinate in l_1, the others in l_infty, plus the F-norm sup
        return max(np.abs(b[:, 0]).sum(), v.max())
    if which == "schreier":             # sup over sets E with #E <= min E of sum of norms (spreading up to const, unconditional)
        m = len(v)
        best = v.max()
        for k in range(1, m + 1):
            tail = np.sort(v[k - 1:])[::-1][:k].sum()
            best = max(best, tail)
        return best
    if which == "opnorm":               # sup_{x*} l_2-norm of (x*(b_I)): weakly 2-summing norm
        return np.sqrt((np.abs(b @ A.T) ** 2).sum(0).max())
    raise ValueError


def total(A, H, lev, a, which):
    n = a.shape[0]
    c = (H @ a) / n                    # coefficients in L_2[0,1)
    D = a.shape[1]
    b = c[1:]
    hilb = np.sqrt(((2.0 ** (lev / 2))[:, None] * b ** 2).sum())
    return np.abs(A @ c[0]).max() + norms(A, b, which) + hilb / np.sqrt(D)


def partial(a, k):
    n, D = a.shape
    f = a.reshape(-1).copy()
    f[k:] = 0
    return f.reshape(n, D)


res = []
for D, h in [(2, 4), (3, 7), (4, 8)]:
    H, lev = haar(h)
    n = 2 ** h
    for kind in ["linf", "l1", "rand"]:
        A = make_F(D, kind)
        for which in ["l1", "l2", "linf", "lorentz", "mixed", "schreier", "opnorm"]:
            best = 0.0
            starts = []
            # structured starts: constants, Haar functions, single intervals, random signs in Haar coefficients
            for _ in range(6):
                x = rng.normal(size=D)
                starts.append(np.tile(x, (n, 1)))
                I = rng.integers(1, n)
                starts.append(np.outer(H[I], rng.normal(size=D)))
                coef = rng.normal(size=(n, D)) * (2.0 ** (-np.concatenate([[0], lev]) * rng.uniform(0, 1.2)))[:, None]
                starts.append(H.T @ coef)
                J = rng.integers(0, n)
                e = np.zeros((n, D)); e[J] = rng.normal(size=D)
                starts.append(e)
            for a in starts:
                ks = rng.integers(1, n * D, size=6)
                for k in ks:
                    r = total(A, H, lev, partial(a, k), which) / total(A, H, lev, a, which)
                    aa, step = a.copy(), 0.5
                    for it in range(25):
                        coef = rng.normal(size=(n, D)) * (2.0 ** (-np.concatenate([[0], lev]) * rng.uniform(0, 1.5)))[:, None]
                        d = H.T @ coef
                        d *= step * np.abs(aa).max() / np.abs(d).max()
                        t = aa + d
                        r2 = total(A, H, lev, partial(t, k), which) / total(A, H, lev, t, which)
                        if r2 > r:
                            aa, r = t, r2
                        else:
                            step *= 0.9
                    best = max(best, r)
            res.append((best, D, h, kind, which))
            print("D=%d h=%d F=%-5s N=%-9s largest ratio found %.3f" % (D, h, kind, which, best), flush=True)
print("overall maximum %.3f (claim: <= 57)" % max(r[0] for r in res))
