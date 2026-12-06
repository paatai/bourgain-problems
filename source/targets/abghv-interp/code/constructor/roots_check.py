"""NUMERICAL sanity checks for CONSTRUCTOR.md Sec. 10 (roots of unity, sharp constant 2/pi).

Upper bound: tent extension g = sum_m y_m phi_m, phi_m = 2(1 - |t - c_m|/w)_+, w = pi/n, c_m = (2m+1) w.
   Claimed:  sup_x sum_m |phi_m~(x)|  <=  (2/pi) log n + 2.39   (n >= 8).
Lower bound: Poisson pair with 1 - r = K/n, K = log n:
   Claimed:  b_0(E_n) >= (2/pi)(log n - log log n) - 1.57  for even n >= 4.
Also: Hilbert transform of the tent Lambda = (1-|x|)_+ :
   H[Lambda](x) = (1/pi)[(x+1)log|x+1| - 2x log|x| + (x-1)log|x-1|], max 0.56110 at x = 1/sqrt 2.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 25


def HL(x):
    x = mp.mpf(x)
    f = lambda y: 0 if y == 0 else y * mp.log(abs(y))
    return (f(x + 1) - 2 * f(x) + f(x - 1)) / mp.pi


print("1. Hilbert transform of the tent: formula vs direct p.v. quadrature")
for x in [0.3, 1 / np.sqrt(2), 1.0, 1.7, 3.0]:
    g = lambda t: (1 - abs(t)) / (x - t)
    if abs(x) < 1:
        eps = mp.mpf('1e-12')
        direct = (mp.quad(g, [-1, x - eps]) + mp.quad(g, [x + eps, 1])) / mp.pi
    else:
        direct = mp.quad(g, [-1, 0, 1]) / mp.pi
    print(f"   x={x:.6f}: formula {mp.nstr(HL(x), 12)}  direct {mp.nstr(direct, 12)}")
print(f"   H[Lambda](1/sqrt2) = {mp.nstr(HL(1/mp.sqrt(2)), 12)}, H(1) = {mp.nstr(HL(1), 12)} = 2log2/pi = {mp.nstr(2*mp.log(2)/mp.pi, 12)}, H(2) = {mp.nstr(HL(2), 12)}")
xs = np.linspace(0, 6, 60001)
vals = np.array([float(HL(x)) for x in xs[::50]])
print(f"   grid max of H[Lambda] on [0,6]: {vals.max():.6f} at x = {xs[::50][vals.argmax()]:.4f}; min {vals.min():.2e}")


def conj_tent_circle(x, c, w):
    """phi~(x) for phi = 2(1-|t-c|/w)_+ on T, via (1/2pi) int (phi(t)-phi(x)) cot((x-t)/2) dt (exact p.v.)."""
    def phi(t):
        d = (t - c + np.pi) % (2 * np.pi) - np.pi
        return max(0.0, 2 * (1 - abs(d) / w))
    px = phi(x)
    f = lambda t: (phi(float(t)) - px) * mp.cot((x - t) / 2)
    pts = sorted({float(x) - np.pi, float(x) + np.pi, c - w, c, c + w, c - w + 2 * np.pi, c + 2 * np.pi, c + w + 2 * np.pi,
                  c - w - 2 * np.pi, c - 2 * np.pi, c + w - 2 * np.pi, float(x)})
    pts = [p for p in pts if x - np.pi <= p <= x + np.pi]
    return float(mp.quad(f, pts)) / (2 * np.pi)


print("\n2. sup_x sum_m |phi_m~(x)| (tent extension) versus the bound (2/pi) log n + 2.39")
for n in [8, 16, 32, 64]:
    w = np.pi / n
    best = 0.0
    for s in np.linspace(0, 1, 11):            # by symmetry x = c_0 + s w, s in [0,1]
        x = w + s * w
        tot = sum(abs(conj_tent_circle(x, (2 * m + 1) * w, w)) for m in range(n))
        best = max(best, tot)
    print(f"   n={n:4d}: sup sum |phi_m~| = {best:.4f};  bound (2/pi)log n + 2.39 = {2/np.pi*np.log(n)+2.39:.4f};  (2/pi)log n = {2/np.pi*np.log(n):.4f}")


print("\n3. Lower bound via the Poisson pair, exact step error, K = log n (n even)")
for n in [8, 16, 64, 256, 1024, 2 ** 14]:
    K = np.log(n)
    r = 1 - K / n
    knorm = (2 / np.pi) * np.log((1 + r) / (1 - r))
    # exact step error: k = Q_r/(2pi), arcs (2pi m/n, 2pi(m+1)/n); antiderivative of Q_r is log(1 - 2r cos t + r^2)
    th = 2 * np.pi * np.arange(n + 1) / n
    A = lambda t: np.log(1 - 2 * r * np.cos(t) + r * r) / (2 * np.pi)
    err = 0.0
    for a, b in zip(th[:-1], th[1:]):
        avg = (A(b) - A(a)) / (b - a)
        tt = np.linspace(a, b, 2001)
        q = (2 * r * np.sin(tt) / (1 - 2 * r * np.cos(tt) + r * r)) / (2 * np.pi)
        err += np.trapezoid(np.abs(q - avg), tt)
    lb = knorm / (1 + err)
    claimed = (2 / np.pi) * (np.log(n) - np.log(np.log(n))) - 1.57
    bound_err = 4 * r / (n * (1 - r * r))
    print(f"   n={n:6d}: ||k||_1={knorm:.4f}, step err={err:.4f} (bound {bound_err:.4f}), LB={lb:.4f}, claimed >= {claimed:.4f}, (2/pi)log n={2/np.pi*np.log(n):.4f}")
