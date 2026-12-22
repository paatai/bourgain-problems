"""The extremal problem behind the Lemma, solved from both sides (audit of P022).

    lambda*(n) = inf { int|h| dm / int_I Re h dm : h analytic, Re h >= 0 },   m(I) = 1/n.

The Lemma of CONSTRUCTOR.md says  lambda*(n) >= (log n - log(1+pi)) / (pi/2 + log 2).

PRIMAL (upper bounds for lambda*): an explicit h in a finite dimensional space V.
DUAL   (lower bounds for lambda*): if F = A + iB is analytic, F(0) = 0 and
           (A + lam*1_I)_+^2 + B^2 <= 1      on the circle,                    (D)
   then for every h with Re h >= 0 one has, pointwise,
           lam*1_I*Re h + Re(hF) <= |h|,
   and int hF dm = 0 gives  lam * int_I Re h dm <= int |h| dm.
   So every feasible (F, lam) is itself a proof of the lemma with constant lam.
   No use is made of the function F chosen in CONSTRUCTOR.md.

The space V: functions with real Taylor coefficients (no loss, by the symmetry
z -> conj z), spanned by z^k (k <= K) and by the Cauchy kernels with poles
(1+sigma) e^{+-i pi/n}, sigma running through a geometric sequence from 10^-3/n
to 2, and with real poles 1+sigma, sigma >= 1/n.
Every basis function used for F has the factor z, so F(0) = 0 holds identically.

The numbers printed are recomputed a posteriori on a much finer graded grid,
with the solver output repaired so that it is feasible there (primal: a small
constant is added to h; dual: F and lam are divided by the maximum of (D)^(1/2)).
A second, cruder discretisation (plain polynomials) is run for small n as a check.
"""
import time
import warnings
import numpy as np
import cvxpy as cp

warnings.filterwarnings("ignore")
LOG1PI = np.log(1 + np.pi)
C0 = np.pi / 2 + np.log(2)
GX, GW = np.polynomial.legendre.leggauss(12)


def half_grid(n, per, gauss=False, smin=1e-5):
    """Graded partition of [0, pi], fine near alpha = pi/n and near 0 (scale 1/n)."""
    al = np.pi / n
    lo = al * smin
    inner = al - np.geomspace(lo, al, per * 6)                       # [0, al)
    outer = al + np.geomspace(lo, np.pi - al, int(per * (6 + 1.2 * np.log2(n))))
    p = np.unique(np.concatenate([[0.0], inner, [al], outer, [np.pi], np.linspace(0, np.pi, 8 * per + 1)]))
    p = p[(p >= 0) & (p <= np.pi)]
    if not gauss:
        return p
    a, b = p[:-1], p[1:]
    x = ((a + b) / 2)[:, None] + ((b - a) / 2)[:, None] * GX[None, :]
    w = ((b - a) / 2)[:, None] * GW[None, :]
    return x.ravel(), w.ravel()


class Basis:
    """z^k (k <= K); poles (1+s)e^{+-i pi/n} with s >= 1e-3/n; real poles 1+s with s >= 1/n.
    (Closer real poles would not be resolved by the grid near z = 1.)"""
    def __init__(self, n, K=20):
        self.al, self.K, self.n = np.pi / n, K, n
        self.sig = np.geomspace(1e-3 / n, 2.0, int(np.ceil(1.1 * np.log2(2e3 * n))))

    def __call__(self, th, vanish):
        """Values at e^{i th}; if vanish, every function carries the factor z."""
        z = np.exp(1j * th)
        cols = [z ** k for k in range(1, self.K + 1)]
        if not vanish:
            cols.insert(0, np.ones_like(z))
        for s in self.sig:
            for p in ((self.al, 0.0) if s >= 1.0 / self.n else (self.al,)):
                def cauchy(centre):
                    d = th - centre
                    den = (s + 2 * np.sin(d / 2) ** 2 - 1j * np.sin(d)) / (1 + s)
                    return (s / (1 + s)) / den
                if p == 0.0:
                    b = cauchy(0.0)
                    cols.append(b * z if vanish else b)
                else:
                    # c1 = sum r^k e^{-ik al} z^k, c2 = sum r^k e^{+ik al} z^k
                    c1, c2 = cauchy(p), cauchy(-p)
                    for b in ((c1 + c2) / 2, (c1 - c2) / 2j):
                        cols.append(b * z if vanish else b)
        return np.stack(cols, axis=1)


def solve(prob):
    for solver, kw in ((cp.CLARABEL, {}), (cp.ECOS, {}), (cp.SCS, {"eps": 1e-7})):
        try:
            prob.solve(solver=solver, **kw)
            if prob.status in ("optimal", "optimal_inaccurate"):
                return prob.status
        except Exception:
            pass
    return "failed"


def orth(V, w):
    """Orthonormalise the columns over the reals (weights w) and drop null directions."""
    M = np.vstack([V.real, V.imag]) * np.sqrt(np.concatenate([w, w]))[:, None]
    U, s, Vt = np.linalg.svd(M, full_matrices=False)
    keep = s > 1e-8 * s[0]
    return (Vt[keep].T / s[keep])


def rational(n, per=26):
    al = np.pi / n
    basis = Basis(n)
    t = half_grid(n, per)
    edges = np.concatenate([[0], (t[1:] + t[:-1]) / 2, [np.pi]])
    lw = np.diff(edges) / (t + al)                  # logarithmic weight, for conditioning only
    I = t <= al * (1 + 1e-13)
    x, w = half_grid(n, 60, gauss=True)
    w = w / np.pi

    # ---- dual
    V = basis(t, True)
    T = orth(V, lw)
    Q = V @ T
    g, lam, p = cp.Variable(T.shape[1]), cp.Variable(), cp.Variable(len(t))
    st2 = solve(cp.Problem(cp.Maximize(lam), [p >= 0, p >= Q.real @ g + lam * I,
                cp.SOC(np.ones(len(t)), cp.vstack([p, Q.imag @ g]), axis=0)]))
    c, lam = T @ g.value, float(lam.value)
    tf = np.unique(np.concatenate([half_grid(n, 1200, smin=1e-8), np.linspace(0, np.pi, 20001)]))
    M = 0.0
    for tb in np.array_split(tf, 60):
        F = basis(tb, True) @ c
        M = max(M, (np.maximum(F.real + lam * (tb <= al * (1 + 1e-13)), 0) ** 2 + F.imag ** 2).max())
    dual = lam / np.sqrt(M)

    # ---- primal
    V = basis(t, False)
    T = orth(V, lw)
    Q = V @ T
    qx = np.concatenate([basis(xb, False) @ T for xb in np.array_split(x, 40)])
    lin = n * (qx.real.T @ (w * (x <= al)))
    a, s = cp.Variable(T.shape[1]), cp.Variable(len(t))
    U = Q.real @ a
    st1 = solve(cp.Problem(cp.Minimize(n * (np.diff(edges) / np.pi) @ s),
                [cp.SOC(s, cp.vstack([U, Q.imag @ a]), axis=0), U >= 0, lin @ a == 1]))
    c = T @ a.value
    mn = min((basis(tb, False) @ c).real.min() for tb in np.array_split(tf, 60))
    shift = max(0.0, -mn) * 1.001
    h = qx @ a.value + shift
    primal = np.sum(w * np.abs(h)) / np.sum((w * h.real)[x <= al])
    return dual, primal, st2, st1


def polynomial(n, D):
    al = np.pi / n
    N = 6 * D
    t = np.unique(np.concatenate([np.linspace(0, np.pi, N + 1), al + np.linspace(-3, 3, 25) * np.pi / N, [al]]))
    t = t[(t >= 0) & (t <= np.pi)]
    k = np.arange(1, D + 1)
    C, S = np.cos(np.outer(t, k)), np.sin(np.outer(t, k))
    I = (t <= al * (1 + 1e-13)).astype(float)
    g, lam, p = cp.Variable(D), cp.Variable(), cp.Variable(len(t))
    solve(cp.Problem(cp.Maximize(lam), [p >= 0, p >= C @ g + lam * I,
          cp.SOC(np.ones(len(t)), cp.vstack([p, S @ g]), axis=0)]))
    g, lam = g.value, float(lam.value)
    tf = np.sort(np.concatenate([np.linspace(0, np.pi, 40 * D + 1), al + np.linspace(-1, 1, 801) * np.pi / N]))
    M = 0
    for tb in np.array_split(tf, 20):
        A, B = np.cos(np.outer(tb, k)) @ g, np.sin(np.outer(tb, k)) @ g
        M = max(M, (np.maximum(A + lam * (tb <= al), 0) ** 2 + B ** 2).max())
    return lam / np.sqrt(M)


def main():
    print("lemma  = (log n - log(1+pi))/(pi/2+log 2), the constant claimed in CONSTRUCTOR.md")
    print("dual   = lower bound for lambda*(n) from a feasible F found by the solver (rational basis)")
    print("primal = upper bound for lambda*(n) from an explicit h (rational basis)")
    print("poly   = lower bound from a second discretisation (plain polynomials), small n only")
    print(f"{'n':>8} {'lemma':>8} {'poly':>8} {'dual':>9} {'primal':>9} {'(2/pi)log n':>12} {'dual-(2/pi)log n':>17} {'sec':>6}")
    rows = []
    for n in [2, 3, 4, 5, 10, 20, 50, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6]:
        t0 = time.time()
        d, pr, s2, s1 = rational(n)
        po = polynomial(n, min(150, 24 * n)) if n <= 20 else np.nan
        lem = (np.log(n) - LOG1PI) / C0
        ok = lem <= d <= pr * (1 + 1e-6)
        rows.append((np.log(n), d, pr))
        print(f"{n:>8} {lem:>8.4f} {po:>8.4f} {d:>9.5f} {pr:>9.5f} {2/np.pi*np.log(n):>12.4f} {d-2/np.pi*np.log(n):>17.4f} {time.time()-t0:>6.1f}  "
              f"{'ok' if ok else 'CHECK'} [{s2},{s1}]", flush=True)
    X = np.array([r for r in rows if r[0] >= np.log(99)])
    print("slope against log n for n >= 100:  dual %.4f, primal %.4f   (2/pi = %.4f; slope in the lemma = %.4f)"
          % (np.polyfit(X[:, 0], X[:, 1], 1)[0], np.polyfit(X[:, 0], X[:, 2], 1)[0], 2 / np.pi, 1 / C0))


if __name__ == "__main__":
    main()
