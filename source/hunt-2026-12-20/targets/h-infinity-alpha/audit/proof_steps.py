"""Each inequality used in the proof of the Lemma of CONSTRUCTOR.md, tested on its own
(audit of P022).  F(z) = -log(1 - r z), r = 1 - 1/n, F = A + iB on the circle.

  (a)  |B| < pi/2                          slack  pi/2 - max|B|
  (b)  A >= -log 2                         slack  min A + log 2
  (c)  A >= log n - log(1+pi) on I         slack  min_I A - log n + log(1+pi)
  (d)  int hF dm = 0, that is  int u A = int v B     (sign conventions)

(a)-(c) are evaluated on a grid graded towards theta = 0 at scale 1/n; the exact
extrema are max|B| = arcsin r, min A = -log(1+r), and min_I A at theta = pi/n.
(d) is evaluated with the trapezoidal rule for h = u + iv with random complex
coefficients; the aliasing error is of size r^N.
"""
import numpy as np

rng = np.random.default_rng(7)

print(f"{'n':>9} {'(a) slack':>11} {'exact':>11} {'(b) slack':>11} {'exact':>11} {'(c) slack':>11} {'exact':>11}")
worst = np.inf
for n in [2, 3, 4, 5, 7, 10, 30, 100, 10 ** 3, 10 ** 4, 10 ** 6, 10 ** 9]:
    r = 1 - 1 / n
    th = np.unique(np.concatenate([[0.0], np.geomspace(1e-6 / n, np.pi, 400001), np.linspace(0, np.pi / n, 20001), [np.pi / n, np.pi]]))
    # 1 - r e^{i th} = (1/n + 2 r sin^2(th/2)) - i r sin th, without cancellation
    re, im = 1 / n + 2 * r * np.sin(th / 2) ** 2, -r * np.sin(th)
    A, B = -np.log(np.hypot(re, im)), -np.arctan2(im, re)
    I = th <= np.pi / n
    sa, sb, sc = np.pi / 2 - np.abs(B).max(), A.min() + np.log(2), A[I].min() - np.log(n) + np.log(1 + np.pi)
    end = -0.5 * np.log((1 / n + 2 * r * np.sin(np.pi / n / 2) ** 2) ** 2 + (r * np.sin(np.pi / n)) ** 2) - np.log(n) + np.log(1 + np.pi)
    ea, eb = np.arctan2(np.sqrt((1 - r) * (1 + r)), r), np.log(2 / (1 + r))
    worst = min(worst, sa, sb, sc)
    print(f"{n:>9} {sa:>11.3e} {ea:>11.3e} {sb:>11.3e} {eb:>11.3e} {sc:>11.5f} {end:>11.5f}")
print("smallest slack met (must be > 0):", worst)

print("\n(d)      n   deg h     int u A       int v B     |int hF|")
for n in (2, 3, 10, 100, 1000):
    r = 1 - 1 / n
    N = 2 ** 17
    z = np.exp(2j * np.pi * np.arange(N) / N)
    F = -np.log(1 - r * z)
    for deg in (0, 1, 5, 200):
        c = rng.normal(size=deg + 1) + 1j * rng.normal(size=deg + 1)
        h = np.polynomial.polynomial.polyval(z, c)
        print(f"  {n:>7} {deg:>7} {np.mean(h.real * F.real):>13.8f} {np.mean(h.imag * F.imag):>13.8f} {abs(np.mean(h * F)):>12.2e}")
