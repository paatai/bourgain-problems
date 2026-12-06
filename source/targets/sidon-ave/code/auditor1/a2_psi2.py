#!/usr/bin/env python3
"""
AUDITOR1, check A2: psi_2 constants of the Theorem A system (CONSTRUCTOR Lemma A3, (T2), (T3) = Lemma P).
Tag: NUMERICAL (float64 on exact atom laws; adversarial search by local optimisation with restarts) except
where marked EXACT/SYMBOLIC.

  (a) SYMBOLIC: the Gaussian-trick constants. Real: (1-2 s sig^2)^(-1/2) = 2  ->  t = sqrt(8/3) sig.
      Complex, split proxies: (1-4 s sig^2)^(-1/4) = 2  ->  t = sqrt(64/15) sig.  Full proxies: (1-4s sig^2)^(-1/2)=2
      -> t = 4/sqrt3 sig.  With sig^2 = 2|a|^2 (Lemma A3): 4/sqrt3 and sqrt(128/15).  Pisier's "<= e" variants.
  (b) endpoint convexity in (T2): max over x in [0,c] of -(1/4)[ln(1-x)+ln(1-c+x)] is attained at x in {0,c}.
  (c) Lemma A3 MGF bound E exp(lam sum a phi) <= exp(lam^2 |a|^2): adversarial search over (a, lam), real a,
      on the exact atom law of Phi_{L,m} (m = 1: L = 6..12; m = 2: L = 6, 7).
  (d) adversarial psi_2 norms ||sum a phi||_psi2 / |a|_2 (Luxemburg, "<= 2"), real and complex a.
  (e) Lemma P: random symmetric discrete laws normalised to E exp(Y^2) = 2: sup_lam log E cosh(lam Y)/(lam^2/2) <= 1.
"""
import itertools
import sys
from math import sqrt, log, exp

import numpy as np
from scipy.optimize import minimize, brentq
import sympy as sp

LN2 = log(2.0)


def floor_T(L):
    return int(np.floor(np.sqrt(4 * L * LN2) + 1e-12))


def block_matrix(L, Tint, m=1):
    """atoms x (mL) matrix of phi_{R,k} on the uniform cube {-1,1}^{mL} (all atoms equally likely)."""
    om = np.array(list(itertools.product([-1.0, 1.0], repeat=L)))
    S = np.zeros(len(om))
    F = np.zeros((len(om), L))
    for k in range(L):
        v = (np.abs(S) <= Tint).astype(float)
        F[:, k] = om[:, k] * v
        S += F[:, k]
    p = np.sqrt((F ** 2).mean(axis=0))
    Phi1 = F / p
    if m == 1:
        return Phi1, p
    idx = np.array(list(itertools.product(range(len(om)), repeat=m)))
    return np.concatenate([Phi1[idx[:, R]] for R in range(m)], axis=1), p


def psi2(vals):
    """Luxemburg psi_2 norm of a r.v. uniform on the given (complex) values."""
    x2 = np.abs(vals) ** 2
    if x2.max() == 0:
        return 0.0
    f = lambda t: np.mean(np.exp(np.minimum(x2 / t ** 2, 700.0))) - 2.0
    lo, hi = sqrt(x2.mean() / 10), sqrt(x2.max() / log(2.0)) * 1.0001
    return brentq(f, lo, hi, xtol=1e-12)


def worst_psi2(Phi, complex_coeff, restarts, rng):
    n = Phi.shape[1]
    best = (0.0, None)

    def neg(z):
        a = z[:n] + 1j * z[n:] if complex_coeff else z
        na = np.linalg.norm(a)
        if na < 1e-12:
            return 0.0
        return -psi2(Phi @ (a / na))

    starts = [np.ones(n), np.eye(n)[-1], np.array([(-1) ** k for k in range(n)], dtype=float)]
    starts += [rng.standard_normal(n) for _ in range(restarts)]
    for s0 in starts:
        z0 = np.concatenate([s0, rng.standard_normal(n) * 0.3]) if complex_coeff else s0
        res = minimize(neg, z0, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-7, "fatol": 1e-10})
        if -res.fun > best[0]:
            best = (-res.fun, res.x)
    return best[0]


def worst_mgf(Phi, restarts, rng):
    """sup over real a (|a|=1) and lam of log E exp(lam <a,phi>) / lam^2  (Lemma A3 claims <= 1)."""
    n = Phi.shape[1]
    best = 0.0

    def neg(z):
        a, lam = z[:n], z[n]
        na = np.linalg.norm(a)
        if na < 1e-12 or abs(lam) < 1e-6:
            return 0.0
        X = lam * (Phi @ (a / na))
        mx = X.max()
        val = mx + np.log(np.mean(np.exp(X - mx)))
        return -val / lam ** 2

    for r in range(restarts):
        z0 = np.concatenate([rng.standard_normal(n), [rng.uniform(0.2, 6.0)]])
        res = minimize(neg, z0, method="Nelder-Mead", options={"maxiter": 6000, "xatol": 1e-8, "fatol": 1e-12})
        best = max(best, -res.fun)
    return best


def main():
    rng = np.random.default_rng(20261205)
    print("(a) SYMBOLIC Gaussian-trick constants")
    s, sig = sp.symbols("s sigma", positive=True)
    t_real = sp.sqrt(1 / sp.solve(sp.Eq((1 - 2 * s * sig ** 2) ** sp.Rational(-1, 2), 2), s)[0])
    t_cplx = sp.sqrt(1 / sp.solve(sp.Eq((1 - 4 * s * sig ** 2) ** sp.Rational(-1, 4), 2), s)[0])
    t_full = sp.sqrt(1 / sp.solve(sp.Eq((1 - 4 * s * sig ** 2) ** sp.Rational(-1, 2), 2), s)[0])
    print("   real      t/sigma =", sp.nsimplify(sp.simplify(t_real / sig)), "=", float(t_real / sig))
    print("   complex   t/sigma =", sp.nsimplify(sp.simplify(t_cplx / sig)), "=", float(t_cplx / sig))
    print("   full-prox t/sigma =", sp.nsimplify(sp.simplify(t_full / sig)), "=", float(t_full / sig))
    print("   Lemma A3 (sigma = sqrt2 |a|): real %.6f, complex %.6f  (CONSTRUCTOR: 2.3094, 2.9212)" % (
        sqrt(2) * float(t_real / sig), sqrt(2) * float(t_cplx / sig)))
    print("   Pisier '<= e' normalisation: real %.6f, complex %.6f  (CONSTRUCTOR: 2.1509, 2.8547)" % (
        sqrt(2) * sqrt(2 / (1 - exp(-2))), sqrt(2) * sqrt(4 / (1 - exp(-4)))))
    print()
    print("(b) endpoint convexity of g(x) = -(1/4)[ln(1-x) + ln(1-c+x)] on [0,c]")
    worst = -1.0
    for c in np.linspace(0.01, 0.99, 99):
        xs = np.linspace(0, c, 2001)
        g = -0.25 * (np.log(1 - xs) + np.log(1 - c + xs))
        worst = max(worst, g.max() - max(g[0], g[-1]))
    print("   max_c [max_x g - max(g(0), g(c))] = %.3e  (<= 0 up to rounding)" % worst)
    print()
    print("(c) Lemma A3 MGF bound: sup_{a,lam} log E exp(lam <a,phi>)/(lam^2 |a|^2)  (claim <= 1)")
    for (L, m) in [(6, 1), (8, 1), (10, 1), (12, 1), (6, 2), (7, 2)]:
        Tint = floor_T(L)
        Phi, p = block_matrix(L, Tint, m)
        w = worst_mgf(Phi, restarts=12 if m == 1 else 6, rng=rng)
        print("   L=%2d m=%d floor(T)=%d min p^2=%.4f : sup = %.4f" % (L, m, Tint, (p ** 2).min(), w))
        assert w <= 1.0 + 1e-9
    print()
    print("(d) adversarial psi_2 norm ratios (Luxemburg, E exp(|f|^2/t^2) <= 2)")
    for (L, m) in [(6, 1), (8, 1), (10, 1), (12, 1), (6, 2)]:
        Tint = floor_T(L)
        Phi, p = block_matrix(L, Tint, m)
        wr = worst_psi2(Phi, False, restarts=8 if m == 1 else 3, rng=rng)
        wc = worst_psi2(Phi, True, restarts=4 if m == 1 else 2, rng=rng)
        print("   L=%2d m=%d : worst real-coeff ratio found %.4f (<= 2.3094) ; complex-coeff %.4f (<= 2.9212)" % (L, m, wr, wc))
        assert wr <= 4 / sqrt(3) and wc <= sqrt(128 / 15)
    print()
    print("(e) Lemma P on random symmetric discrete laws with E exp(Y^2) = 2 (s = 1)")
    worst = 0.0
    for trial in range(3000):
        k = rng.integers(1, 5)
        y = np.abs(rng.standard_normal(k)) * rng.uniform(0.1, 3.0)
        w = rng.dirichlet(np.ones(k + 1))  # mass at 0 and at +-y_i
        # scale y so that E exp(Y^2) = 2:  w0 + sum w_i exp(c^2 y_i^2) = 2
        f = lambda c: w[0] + np.sum(w[1:] * np.exp(np.minimum((c * y) ** 2, 700))) - 2.0
        if f(1e-9) >= 0:
            continue
        hi = 1.0
        while f(hi) < 0:
            hi *= 2
        c = brentq(f, 1e-9, hi)
        Y = c * y
        for lam in np.concatenate([np.linspace(0.01, 3, 60), np.linspace(3, 30, 60)]):
            val = log(w[0] + np.sum(w[1:] * np.cosh(lam * Y))) / (lam ** 2 / 2)
            worst = max(worst, val)
    print("   sup log E cosh(lam Y) / (lam^2/2) over 3000 random laws and lam grid = %.4f (claim <= 1)" % worst)
    assert worst <= 1.0
    return 0


if __name__ == "__main__":
    sys.exit(main())
