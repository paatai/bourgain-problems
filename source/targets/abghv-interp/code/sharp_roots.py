"""Sharp constant for b_0(E_n), E_n = n-th roots of unity: numerical evidence for b_0(E_n) ~ (2/pi) log n.

Lower bound (certificate, rigorous inequality b_0 >= inf_c||s-c||_1 / (||h||_1 + ||s - h~||_1)):
  h  = P_r/(2 pi)  (Poisson kernel, h >= 0, ||h||_1 = 1 w.r.t. d theta),
  h~ = Q_r/(2 pi), Q_r(t) = 2 r sin t / (1 - 2 r cos t + r^2)  (> 0 on (0,pi), odd),
  s  = average of h~ on each arc (2 pi k/n, 2 pi (k+1)/n); s odd, so inf_c ||s-c||_1 = ||s||_1 = ||h~||_1
     = (2/pi) log((1+r)/(1-r)).
  err = ||s - h~||_1 computed exactly per arc (Q_r is unimodal on (0,pi); crossing points in closed form).
Upper bound: UB_lin from roots_of_unity.py (linear extension, slope 2/pi)."""
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def arc_err(a, b, r):
    """int_a^b |Q_r - avg| dt for 0 <= a < b <= pi."""
    F = lambda t: mp.log(1 - 2 * r * mp.cos(t) + r * r)
    Q = lambda t: 2 * r * mp.sin(t) / (1 - 2 * r * mp.cos(t) + r * r)
    m = (F(b) - F(a)) / (b - a)
    R = 2 * r * mp.sqrt(1 + m * m)
    phi = mp.atan(m)
    z = m * (1 + r * r) / R
    roots = []
    if abs(z) <= 1:
        th1 = mp.asin(z) - phi
        th2 = mp.pi - mp.asin(z) - phi
        roots = sorted([t for t in (th1, th2) if a < t < b])
    pts = [a] + roots + [b]
    tot = mp.mpf(0)
    for u, v in zip(pts[:-1], pts[1:]):
        tot += abs(F(v) - F(u) - m * (v - u))
    return tot


def lb_poisson(n, K):
    r = 1 - mp.mpf(K) / n
    s1 = (2 / mp.pi) * mp.log((1 + r) / (1 - r))
    step = 2 * mp.pi / n
    err = mp.mpf(0)
    kmax = n // 2
    # arcs far from 0 contribute O(n^-2 t^-2) each; sum them exactly up to a cutoff, then bound the tail
    cutoff = min(kmax, 4000)
    for k in range(cutoff):
        err += arc_err(k * step, (k + 1) * step, r)
    tail = mp.mpf(0)
    if cutoff < kmax:
        # |Q - avg| <= (step/2)|Q'| on an arc and |Q_r'(t)| <= 2/t^2 * 1.01 for t >= cutoff*step >> 1-r
        tail = sum(step * (step / 2) * 2.02 / (k * step) ** 2 for k in range(cutoff, kmax))
    err = 2 * (err + tail) / (2 * mp.pi)
    return float(s1 / (1 + err)), float(err)


if __name__ == "__main__":
    print("   n       best K   LB_poisson   err      (2/pi) log n   LB/log n")
    for e in [3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 20]:
        n = 2 ** e
        best = (0, None, None)
        for K in [0.5, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 256]:
            if K >= n / 2:
                continue
            v, er = lb_poisson(n, K)
            if v > best[0]:
                best = (v, K, er)
        print(f"{n:8d}  {str(best[1]):6s}  {best[0]:9.4f}  {best[2]:8.4f}   {2/np.pi*np.log(n):9.4f}    {best[0]/np.log(n):.4f}")
