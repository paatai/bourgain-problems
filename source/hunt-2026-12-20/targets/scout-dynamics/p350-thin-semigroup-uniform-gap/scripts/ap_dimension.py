"""Numerical Hausdorff dimension of continued fractions with partial quotients in {a >= 1 : a = r mod p}
(or in a finite list), via the one-step operator L_s f(x) = sum_a (a+x)^(-2s) f(1/(a+x)) on [0,1],
Chebyshev collocation with n nodes.  Digits a <= M explicit; for a > M the tail uses the Taylor
polynomial of f at 0 (order J) and Hurwitz zeta sums.  Numerical evidence only.
Usage: python3 ap_dimension.py
"""
import numpy as np
from mpmath import zeta, mpf, factorial
from scipy.optimize import brentq

n, M, J = 14, 60, 6
k = np.arange(n)
x = 0.5 * (1 - np.cos((2 * k + 1) * np.pi / (2 * n)))
w = (-1.0) ** k * np.sin((2 * k + 1) * np.pi / (2 * n))
V = np.vander(x, n, increasing=True)
Vinv = np.linalg.inv(V)            # coefficients of the interpolant in monomials

def interp(y):
    d = y[:, None] - x[None, :]
    ex = np.isclose(d, 0); d[ex] = 1
    m = w / d; m /= m.sum(1, keepdims=True)
    r = ex.any(1); m[r] = ex[r]
    return m

def op(s, digits=None, r=None, p=None):
    L = np.zeros((n, n))
    first = (r if r > 0 else p) if digits is None else None
    ds = digits if digits is not None else (list(range(first, M + 1, p)) or [first])
    for a in ds:
        L += ((a + x) ** (-2 * s))[:, None] * interp(1 / (a + x))
    if digits is None:
        a0 = ds[-1] + p
        for j in range(J + 1):
            # sum_{i>=0} (a0 + p i + x)^(-2s-j) = p^(-2s-j) zeta(2s+j, (a0+x)/p)
            t = np.array([float(p ** (-(2 * s + j)) * zeta(mpf(2 * s + j), (a0 + xx) / mpf(p))) for xx in x])
            L += t[:, None] * Vinv[j][None, :]
    return L

def dim(**kw):
    f = lambda s: np.max(np.abs(np.linalg.eigvals(op(s, **kw)))) - 1
    lo = 0.501 if kw.get('digits') is None else 0.01
    return brentq(f, lo, 1.2, xtol=1e-10)

if __name__ == "__main__": print("sanity: {1,2}   ", dim(digits=[1, 2]), "(literature value 0.5312805...)")
if __name__ == "__main__": print("sanity: all digits", dim(r=1, p=1), "(exact value 1)")
if __name__ == "__main__":
  for p in [2, 3, 5, 7, 11, 13, 31, 101]:
      vals = [(dim(r=r, p=p), r) for r in range(p if p <= 13 else 3)]
      best = max(vals)
      print(f"p={p}: D(p) ~ {best[0]:.6f} at residue r={best[1]}; r=1 gives {[v for v, r in vals if r == 1][0]:.6f}")
