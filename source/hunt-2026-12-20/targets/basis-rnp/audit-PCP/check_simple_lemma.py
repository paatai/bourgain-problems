"""Numerical test of the simplified lemma in AUDIT-PCP.md, Section 5 (1 < p < infinity).

F of dimension D with Auerbach basis x_1..x_D (here: unit vectors), 2^r >= D, N = 2^n,
places s = (i,l), 1 <= i <= N, 1 <= l <= 2^r, in lexicographic order; coefficients c_(i,l), l <= D.
s_I(c) = sum of c_(i,l) x_l over (i,l) in I,   I dyadic interval of the N*2^r places,
|c|_E^p = sum_{j <= n+r} 2^(j*alpha) sum_{I in D_j} |s_I(c)|_F^p,   alpha = (p-1)/2.
Claims: |T_k| <= A_p = 1 + 1/(1-2^(-alpha/p)) for every k,
        J x = (x_l^*(x)/N), |J| <= B_p = (1/(1-2^(-(p-1)/2)) + 1)^(1/p) for N large,
        P c = s_everything(c), |P| <= 1, PJ = Id.
"""
import numpy as np

rng = np.random.default_rng(7)


def nF(kind, x):
    if kind == "l1":
        return np.abs(x).sum(-1)
    if kind == "linf":
        return np.abs(x).max(-1)
    if kind == "l2":
        return np.sqrt((x ** 2).sum(-1))
    # polytope norm with unit vectors as Auerbach basis: sup over sign patterns with |values| <= 1
    return np.abs(x @ POLY[x.shape[-1]].T).max(-1)


POLY = {}
for _D in range(2, 9):
    G = rng.choice([-1.0, 0.0, 1.0], size=(3 * _D, _D))
    POLY[_D] = np.vstack([np.eye(_D), G])


def norms(c, n, r, D, p, kind):
    """c has shape (N*2^r,) ; returns |c|_E"""
    al = (p - 1) / 2
    L = 2 ** r
    N = 2 ** n
    lev = np.zeros((N * L, D))
    pos = np.arange(N * L)
    l = pos % L
    ok = l < D
    lev[pos[ok], l[ok]] = c[ok]
    tot = 0.0
    for j in range(n + r, -1, -1):
        tot += 2 ** (j * al) * (nF(kind, lev) ** p).sum()
        if j:
            lev = lev[0::2] + lev[1::2]
    return tot ** (1 / p), lev[0]


worst = {"T/A": 0.0, "J/B": 0.0, "P": 0.0, "PJ": 0.0}
for p in (1.2, 1.5, 2.0, 3.0, 5.0):
    A = 1 + 1 / (1 - 2 ** (-(p - 1) / 2 / p))
    B = (1 / (1 - 2 ** (-(p - 1) / 2)) + 1) ** (1 / p)
    for kind in ("l1", "linf", "l2", "poly"):
        for D in (2, 3, 5):
            r = int(np.ceil(np.log2(D)))
            L = 2 ** r
            al = (p - 1) / 2
            # smallest n (capped) for which the remainder in |J| is <= 1
            n = 1
            while 2 * (2 ** (n + r)) ** (1 + al) * (D / 2 ** n) ** p > 1 and n < 14:
                n += 1
            small = 2 * (2 ** (n + r)) ** (1 + al) * (D / 2 ** n) ** p <= 1
            N = 2 ** n
            for _ in range(20):
                x = rng.standard_normal(D) * (rng.random(D) < 0.7)
                if not x.any():
                    continue
                c = np.zeros((N, L))
                c[:, :D] = x / N
                v, tot = norms(c.ravel(), n, r, D, p, kind)
                if small:
                    worst["J/B"] = max(worst["J/B"], v / (B * nF(kind, x)))
                worst["PJ"] = max(worst["PJ"], np.abs(tot - x).max())
            m = min(n, 6)
            Nm = 2 ** m
            mask = np.tile(np.arange(L) < D, Nm)
            for t in range(60):
                c = rng.standard_normal(Nm * L) * mask * (rng.random(Nm * L) < rng.random())
                k = int(rng.integers(1, Nm * L + 1))
                if t % 3 == 0:
                    a = rng.standard_normal(D)
                    z = np.zeros((Nm, L))
                    z[:, :D] = a
                    z = z.ravel()
                    z[:k] /= max(k, 1)
                    z[k:] /= -max(Nm * L - k, 1)
                    c = z + 0.01 * c / (Nm * L)
                if not c.any():
                    continue
                v, tot = norms(c, m, r, D, p, kind)
                w, _u = norms(np.where(np.arange(Nm * L) < k, c, 0.0), m, r, D, p, kind)
                best, size = w / v, 0.5
                for it in range(150):
                    j = rng.integers(0, m + r + 1)
                    I = rng.integers(0, 2 ** j)
                    W = 2 ** (m + r - j)
                    b = c.copy()
                    b[I * W:(I + 1) * W] += size * np.abs(c).max() * rng.standard_normal(W) / (W if rng.random() < .5 else 1)
                    b *= mask
                    v2, tot2 = norms(b, m, r, D, p, kind)
                    w2, _u = norms(np.where(np.arange(Nm * L) < k, b, 0.0), m, r, D, p, kind)
                    if w2 / v2 > best:
                        best, c, tot, v = w2 / v2, b, tot2, v2
                    elif it % 50 == 49:
                        size *= .7
                worst["T/A"] = max(worst["T/A"], best / A)
                worst["P"] = max(worst["P"], nF(kind, tot) / v)
print("largest ratios; > 1 (PJ: > 1e-9) would refute the lemma:", {k: float("%.4g" % v) for k, v in worst.items()})
p = 2.0
A = 1 + 1 / (1 - 2 ** (-.25))
B = (1 / (1 - 2 ** (-.5)) + 1) ** .5
K = (1 + (1 + B) ** 2) ** .5 * (1 + B ** 2) ** .5 * A
print("p = 2: A = %.3f, B = %.3f, basis constant of F (+)_2 G <= %.2f" % (A, B, K))
