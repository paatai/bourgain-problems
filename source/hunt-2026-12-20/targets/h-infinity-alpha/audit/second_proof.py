"""Numerical check of a second, independent proof of the lemma (audit of P022).

For h in H^infty with u = Re h >= 0, u not identically 0, h maps the disc into the
right half plane, h log h is in H^infty, and its mean value is h(0) log h(0).  With
T = int |h|, t = |h(0)| <= T, a = int_I u and m(I) = 1/n:

  (1)  int u log(|h|/t) = int v arg h - Im h(0) arg h(0) <= (pi/2) int |v|
  (2)  int u log(u/t) <= int u log(|h|/t)
  (3)  int_I u log(u/t) >= a log(n a / t)                         (Jensen)
  (4)  int_{off I} u log(u/t) >= -t/e                             (x log x >= -1/e)
  (5)  a log(t/a) <= t/e
hence  log n * int_I Re h <= (pi/2 + 2/e) int |h|.

This is the classical argument for "u >= 0 and conjugate in L^1 => u in L log L"
(M. Riesz, Zygmund).  F(z) = -log(1 - r z) of CONSTRUCTOR.md is not used.
Every line (1)-(5) and the conclusion is tested on the families of lemma_families.py.

The column "err(1)" is the error in the identity (1), relative to T.  It is a
quadrature error: v arg h has kinks where h vanishes on the circle, and these points
are not in the grid.  It decreases when the grid is refined (compare the two columns),
except for the outer step functions, whose boundary zeros accumulate at the end
points of the arc.  A pair is skipped if the grid does not even reproduce the mean
value h(0) to 1e-7 T (essential singularity of the singular inner functions).
"""
import numpy as np
import lemma_families as L

L.rng = np.random.default_rng(424242)
C1 = np.pi / 2 + 2 / np.e


def lines(h, n, centre, sing, base):
    th, w = L.nodes(sing, breaks=[centre - np.pi / n, centre + np.pi / n], base=base)
    val, h0 = h(np.exp(1j * th)), complex(h(np.array([0j]))[0])
    u, v, I = np.maximum(val.real, 0), val.imag, L.in_arc(th, centre, n)
    T, a, t = np.sum(w * np.abs(val)), np.sum(w[I] * u[I]), abs(h0)
    if abs(np.sum(w * val) - h0) > 1e-7 * T:
        return None
    ulog = lambda x: np.where(u > 0, u * np.log(np.maximum(x, 1e-300) / t), 0)
    lhs = np.sum(w * ulog(np.abs(val)))
    rhs = np.sum(w * v * np.angle(val)) - h0.imag * np.angle(h0)
    full, onI = np.sum(w * ulog(u)), np.sum((w * ulog(u))[I])
    return np.array([abs(lhs - rhs),
                     np.pi / 2 * np.sum(w * np.abs(v)) - rhs,
                     lhs - full,
                     onI - a * np.log(n * a / t),
                     full - onI + t / np.e,
                     t / np.e - a * np.log(t / a),
                     np.log(n) * a / C1]) / T


print(f"{'family':<20} {'pairs':>5} {'skip':>4} {'err(1) coarse':>13} {'err(1) fine':>11} | smallest slack / T in: "
      f"{'(1)':>8} {'(2)':>8} {'(3)':>9} {'(4)':>8} {'(5)':>8} | {'max ratio':>9}")
total, worst = 0, 0
for fam in L.FAMS:
    err = np.zeros(2)
    low, top, used, skip = np.full(5, np.inf), 0, 0, 0
    for n in (2, 3, 5, 8, 16, 64, 256, 1024, 16384, 2 ** 20):
        for _ in range(30):
            h, sing, name = fam(n)
            for centre in (0.0, L.rng.uniform(-3, 3) * np.pi / n):
                c, f = lines(h, n, centre, sing, 128), lines(h, n, centre, sing, 2048)
                if c is None or f is None:
                    skip += 1
                    continue
                used += 1
                err = np.maximum(err, [c[0], f[0]])
                low = np.minimum(low, f[1:6])
                top = max(top, f[6])
    total += used
    worst = max(worst, top)
    print(f"{fam.__name__:<20} {used:>5} {skip:>4} {err[0]:>13.1e} {err[1]:>11.1e} | {'':>23}"
          f"{low[0]:>8.1e} {low[1]:>8.1e} {low[2]:>9.1e} {low[3]:>8.1e} {low[4]:>8.1e} | {top:>9.4f}")
print(f"\n{total} pairs (h, I) used; largest ratio log n * int_I Re h / ((pi/2+2/e) int|h|) = {worst:.4f} (a counterexample needs > 1)")
