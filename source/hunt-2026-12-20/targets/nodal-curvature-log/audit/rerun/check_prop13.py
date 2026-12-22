"""Test of Proposition 13 (necessity of the logarithm) for f = e^{lam z} prod (z - xi_j).

Part A.  The identity  int_0^pi K_theta dtheta = int_{D_1} |Im(L'' conj(L')/L')| dA,  L = log f,
         is compared with the average over theta of the curvature found by the tracer trace.c
         (nodal lines of Re(e^{i theta} f), quadruple precision).
Part B.  The right side is computed for xi = grid in D_{1/4}, lam = C n, n up to several thousand,
         and compared with 1+N and with n log n.

Run: python3 check_prop13.py          (needs /tmp/trace, see trace.c)
"""
import math, subprocess, sys, time
import numpy as np

rng = np.random.default_rng(13)


def integrand(z, xi, lam):
    d = 1.0 / (z[:, None] - xi[None, :])
    L1 = lam + d.sum(1)
    L2 = -(d * d).sum(1)
    return np.abs((L2 * np.conj(L1) / L1).imag)


def chunked(z, xi, lam):
    step = max(1, 4_000_000 // max(1, len(xi)))
    return np.concatenate([integrand(z[i:i + step], xi, lam) for i in range(0, len(z), step)])


def cell_integral(c, s, xi, lam, nr=120, na=96):
    """Integral over the square of side s centred at c = one of the xi, polar coordinates, log radii."""
    al = 2 * math.pi * (np.arange(na) + .5) / na
    R = (s / 2) / np.maximum(np.abs(np.cos(al)), np.abs(np.sin(al)))
    x, w = np.polynomial.legendre.leggauss(nr)
    t0 = math.log(1e-3 / (lam + len(xi) + 1))
    tot = 0.0
    lo, hi = t0, np.log(R)
    t = lo + (hi[:, None] - lo) * (x[None, :] + 1) / 2
    rad = np.exp(t)
    z = (c + rad * np.exp(1j * al)[:, None]).ravel()
    v = chunked(z, xi, lam).reshape(na, nr)
    tot = (v * rad ** 2 * w[None, :] * (hi[:, None] - lo) / 2).sum() * 2 * math.pi / na
    return tot


def grid_points(s, rad, off=(.5, .5)):
    k = np.arange(-int(rad / s) - 2, int(rad / s) + 3)
    z = (s * (k[:, None] + off[0]) + 1j * s * (k[None, :] + off[1])).ravel()
    return z[np.abs(z) < rad]


def area_integral(xi, lam, s, sample=None, M=700):
    """Squares around the xi_j (all, or a random sample) plus the rest of D_1 by the midpoint rule."""
    idx = np.arange(len(xi)) if sample is None or sample >= len(xi) else rng.choice(len(xi), sample, replace=False)
    cells = np.array([cell_integral(xi[j], s, xi, lam) for j in idx])
    part1 = cells.mean() * len(xi)
    h = 2.0 / M
    g = -1 + h * (np.arange(M) + .5)
    z = (g[:, None] + 1j * g[None, :]).ravel()
    z = z[np.abs(z) < 1]
    zz = z / s - .5 * (1 + 1j)                       # remove the squares of the grid
    near = s * (np.round(zz.real) + .5) + 1j * s * (np.round(zz.imag) + .5)
    inside = np.isin(np.round(near / s * 2), np.round(xi / s * 2))
    z = z[~inside]
    part2 = chunked(z, xi, lam).sum() * h * h
    return part1, part2


def logmax(xi, lam, rad):
    z = rad * np.exp(2j * np.pi * np.arange(1440) / 1440)
    return (lam * z.real + np.log(np.abs(z[:, None] - xi[None, :])).sum(1)).max()


def tracer(xi, lam, thetas, eps=0.08):
    """K_theta by trace.c.  f' = e^{lam z} (lam Q + Q'), Q = prod (z - xi_j)."""
    Q = np.poly(xi)
    q = np.polyadd(lam * Q, np.polyder(Q))
    zeta = np.roots(q)
    lead = q[0]
    inp = ""
    for th in thetas:
        inp += f"{len(zeta)} {float(lam)!r} {float(th + np.angle(lead))!r} {float(xi[0].real)!r} {float(xi[0].imag)!r}\n"
        inp += "".join(f"{float(w.real)!r} {float(w.imag)!r}\n" for w in zeta)
    out = subprocess.run(["timeout", "900", "/tmp/aud257/bin/trace", str(eps)], input=inp, capture_output=True, text=True).stdout
    return np.array([list(map(float, l.split())) for l in out.splitlines()])


if __name__ == "__main__":
    print("Part A: tracer against the area identity")
    print("  n  lam | (1/pi) area integral | mean over theta of K_theta (tracer) | bad arcs | max viol of (5.5)")
    for s, rad, lam in ((.45, .8, 6.), (.4, .75, 10.), (.35, .8, 12.), (.3, .8, 16.)):
        xi = grid_points(s, rad)
        a = sum(area_integral(xi, lam, s)) / math.pi
        nth = 24
        rows = tracer(xi, lam, math.pi * (np.arange(nth) + .37) / nth)
        print(f"{len(xi):3d} {lam:4.0f} | {a:10.4f} | {rows[:,4].mean():10.4f} ({len(rows)} values of theta) | {int(rows[:,10].sum())} | {rows[:,8].max():.3g}", flush=True)
    print("Part B: xi = grid in D_{1/4}")
    print("    n     lam |  mean K_theta |       N | mean K/(1+N) | mean K/(n log n) | (4/pi) n log(lam s) ")
    for C in (1.0, 3.0):
        for s in (.12, .06, .03, .015, .0075):
            t = time.time()
            xi = grid_points(s, .25)
            n = len(xi); lam = C * n
            p1, p2 = area_integral(xi, lam, s, sample=40 if n > 60 else None, M=500 if n < 1000 else 250)
            K = (p1 + p2) / math.pi
            N = logmax(xi, lam, 8) - logmax(xi, lam, 1)
            print(f"{n:5d} {lam:7.0f} | {K:12.2f} | {N:9.1f} | {K/(1+N):8.4f} | {K/(n*math.log(n)):8.4f} | {4/math.pi*n*math.log(lam*s):10.1f}   ({time.time()-t:.0f} s)", flush=True)
