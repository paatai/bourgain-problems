"""Audit (AI-generated): small search for polynomials P of degree n that make K/N^2 or K/N large (f = Re P, Gamma = {f = 0} in |z| < 1/2).

K is computed from the roots z_j(tau) of P(z) = i tau:  K = int sum_j |Re(P''/P'^2)(z_j)| 1_{|z_j|<1/2} d tau, with a mesh in tau that is graded
geometrically towards the imaginary parts of the critical values (there the integrand has peaks of width |Re v_c|).  This is a third method,
independent of contour tracing and of the line quadrature in local_examples.py.
"""
import sys, time
import numpy as np

GX, GW = np.polynomial.legendre.leggauss(4)
CIRC1 = np.exp(2j * np.pi * (np.arange(512) + 0.5) / 512)


def growth(c):
    p = c[::-1]
    a = np.abs(np.polyval(p, CIRC1).real).max(); b = np.abs(np.polyval(p, CIRC1 / 4).real).max()
    return 1 + np.log(a / b)


def curv(c, scales=26):
    c = np.asarray(c, complex); n = len(c) - 1
    p = c[::-1]; p1 = np.polyder(p); p2 = np.polyder(p1)
    cr = np.roots(p1); v = np.polyval(p, cr)
    tmax = np.abs(np.polyval(p, 0.5 * CIRC1)).max() * 1.0001
    keep = np.abs(cr) < 0.8
    br = [np.array([-tmax, tmax])]
    br.append(np.concatenate([[s * tmax * 2.0 ** (-k / 1.0) for k in range(scales)] for s in (1, -1)]))
    for vc in v[keep]:
        w = max(abs(vc.real), 1e-13 * tmax); K = int(np.ceil(np.log2(4 * tmax / w))) + 3
        g = w * 2.0 ** (np.arange(-2, K, 1.0))
        br.append(vc.imag + g); br.append(vc.imag - g); br.append(np.array([vc.imag]))
    t = np.unique(np.concatenate(br)); t = t[(t >= -tmax) & (t <= tmax)]
    a, b = t[:-1], t[1:]
    tau = (0.5 * (a + b)[:, None] + 0.5 * (b - a)[:, None] * GX[None, :]).ravel(); w = (0.5 * (b - a)[:, None] * GW[None, :]).ravel()
    lead = c[-1]
    A = np.zeros((len(tau), n, n), complex)
    A[:, np.arange(1, n), np.arange(n - 1)] = 1
    A[:, :, -1] = -(c[:-1] / lead)[None, :]
    A[:, 0, -1] += 1j * tau / lead
    z = np.linalg.eigvals(A)
    for _ in range(2):
        d1 = np.polyval(p1, z); d1 = np.where(np.abs(d1) < 1e-300, 1e-300, d1)
        st = (np.polyval(p, z) - 1j * tau[:, None]) / d1
        z = np.where(np.abs(st) < 1e-3, z - st, z)
    d1 = np.polyval(p1, z); d2 = np.polyval(p2, z)
    g = np.abs((d2 / d1 ** 2).real) * (np.abs(z) < 0.5)
    return float((g.sum(1) * w).sum())


def test():
    for n in (3, 5, 10, 20):
        c = np.zeros(n + 1); c[n] = 1; c[0] = 0.45 ** n
        print(f"test z^{n}+0.45^{n}: {curv(c):.3f}  exact {2*(n-1)*np.arccos(0.9**n):.3f}")


def search(n, obj, seconds, rng):
    best = (-1, None)
    t0 = time.time()
    while time.time() - t0 < seconds:
        kind = rng.integers(3)
        if kind == 0:
            c = np.zeros(n + 1, complex); c[n] = 1; c[0] = rng.uniform(0.3, 0.49) ** n
        elif kind == 1:
            c = (rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)) * rng.uniform(1.5, 4) ** np.arange(n + 1)
        else:
            r = 0.5 * np.sqrt(rng.uniform(size=n - 1)) * np.exp(2j * np.pi * rng.uniform(size=n - 1))
            c = np.polyint(np.poly(r))[::-1].astype(complex); c[0] = rng.normal() * 0.3 ** n
        c = c / np.abs(c * 0.5 ** np.arange(n + 1)).max()
        cur = obj(c); sig = 0.3
        t1 = time.time(); fails = 0
        while fails < 60 and time.time() - t0 < seconds:
            d = c * (1 + sig * (rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)) * (rng.uniform(size=n + 1) < 0.5))
            d = d + sig * 0.05 * 2.0 ** np.arange(n + 1) * (rng.normal(size=n + 1) + 1j * rng.normal(size=n + 1)) * (rng.uniform(size=n + 1) < 0.2)
            val = obj(d)
            if val > cur:
                c, cur, fails = d, val, 0; sig = min(sig * 1.3, 0.5)
            else:
                fails += 1; sig = max(sig * 0.93, 0.01)
        if cur > best[0]:
            best = (cur, c.copy())
    return best


if __name__ == "__main__":
    test()
    rng = np.random.default_rng(3)
    sec = float(sys.argv[1]) if len(sys.argv) > 1 else 40
    for n in (2, 3, 4, 5, 6, 8, 11):
        for name, obj in (("K/N^2", lambda c: curv(c) / growth(c) ** 2), ("K/N", lambda c: curv(c) / growth(c))):
            val, c = search(n, obj, sec, rng)
            print(f"degree {n:2d}: best {name:6s} found = {val:.3f}   (N = {growth(c):.2f}, K = {curv(c):.2f})", flush=True)
