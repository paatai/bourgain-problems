"""Audit, part 5: Section 3 of the claim, tested on actual analytic maps.

H(zeta) = (h_1(zeta), ..., h_n(zeta), s), u = P_delta(H), 0 < delta <= s^2.
Checked for random polynomial maps h with h(0) = 0 and prescribed zeros (simple, multiple, common to several
coordinates, on the unit circle, some h_j identically zero):
 (a) u(0) = 4000 sqrt(delta) - s;
 (b) circle means of u around a centre c are >= u(c) and are nondecreasing in the radius, for c = 0, random c, and
     c = every zero of every h_j (there u is only C^1 or less, and this is the place where Section 3 needs an argument);
 (c) the final inequality int |h| <= 8000 int dist(h, R_+^n); the largest ratio seen is printed.
The means are computed with the trapezoidal rule on 4096 points and compared with 8192 points for the error.
Usage: python3 a5_subharmonic.py SEED TRIALS
"""
import sys
import numpy as np

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 400
rng = np.random.default_rng(seed)


def P(Z, delta):
    """Z has shape (N, points)"""
    ab = np.abs(Z)
    m = (ab ** 2).sum(0)
    phi = np.where(Z.real > 0, ab * Z.imag ** 2 / np.where(ab + np.abs(Z.real) > 0, ab + np.abs(Z.real), 1), ab * (ab - Z.real))
    A = phi.sum(0)
    E = (Z.real ** 2 - Z.imag ** 2).sum(0) + 8 * A ** 2 / m
    return 4000 * np.sqrt(A + delta) - np.sqrt(E)


def make(n):
    """list of (constant, zeros); every h_j has a zero at 0"""
    out, zeros = [], []
    common = [(rng.normal() + 1j * rng.normal()) * 0.4 for _ in range(rng.integers(0, 3))]
    for j in range(n):
        if rng.random() < 0.1 and n > 1:
            out.append((0.0, []))
            continue
        z = [0.0] * int(rng.integers(1, 4))
        z += list(common)
        for _ in range(int(rng.integers(0, 5))):
            kind = rng.integers(0, 4)
            if kind == 0:
                w = np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
                z += [w]
            elif kind == 1:
                w = np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random())
                z += [w] * int(rng.integers(2, 4))
            elif kind == 2:
                w = np.exp(2j * np.pi * rng.random())       # zero on the unit circle
                z += [w] * int(rng.integers(1, 3))
            else:
                z += [(1 + rng.random()) * np.exp(2j * np.pi * rng.random())]
        out.append(((rng.normal() + 1j * rng.normal()) * 10.0 ** rng.uniform(-3, 1), z))
        zeros += z
    return out, zeros


def ev(h, x):
    Z = np.empty((len(h), x.size), complex)
    for j, (c, zz) in enumerate(h):
        y = np.full(x.size, c, complex)
        for w in zz:
            y = y * (x - w)
        Z[j] = y
    return Z


def circ(M):
    return np.exp(2j * np.pi * (np.arange(M) + 0.5) / M)


C1, C2 = circ(4096), circ(8192)
worst_u0, best_ratio = 0.0, 0.0
rec = {"centre": [], "mono": []}       # rows (difference / scale, quadrature error / scale)
for tr in range(trials):
    n = int(rng.integers(1, 9))
    h, zeros = make(n)
    if all(c == 0 for c, _ in h):
        continue
    size = np.sqrt((np.abs(ev(h, C1)) ** 2).sum(0)).mean()
    s = size * 10.0 ** rng.uniform(-6, 0)
    delta = s ** 2 * 10.0 ** rng.uniform(-8, 0)

    def u(x):
        Z = ev(h, x)
        return P(np.vstack([Z, np.full(x.size, s, complex)]), delta)
    u0 = u(np.array([0j]))[0]
    worst_u0 = max(worst_u0, abs(u0 - (4000 * np.sqrt(delta) - s)) / (4000 * np.sqrt(delta) + s))
    centres = [0j] + [w for w in zeros if abs(w) <= 1.0000001][:12] + [np.sqrt(rng.random()) * np.exp(2j * np.pi * rng.random()) for _ in range(3)]
    for c in centres:
        prev = u(np.array([c]))[0]
        for rad in (1e-6, 1e-4, 1e-2, 0.05, 0.2, 0.5, 1.0):
            a, b = u(c + rad * C1).mean(), u(c + rad * C2).mean()
            scale = 4000 * size + abs(b)
            rec["centre" if rad == 1e-6 else "mono"].append(((b - prev) / scale, abs(a - b) / scale))
            prev = b
    Z = ev(h, C2)
    ab = np.sqrt((np.abs(Z) ** 2).sum(0)).mean()
    di = np.sqrt((np.where(Z.real > 0, np.abs(Z.imag), np.abs(Z)) ** 2).sum(0)).mean()
    best_ratio = max(best_ratio, ab / di)
print("seed %d, %d random maps, %d circle comparisons" % (seed, trials, len(rec["centre"]) + len(rec["mono"])))
print("(a) max relative error of u(0) = 4000 sqrt(delta) - s        : %.2e" % worst_u0)
for key, text in (("centre", "(b) mean over smallest circle - u(centre)"), ("mono", "(b) mean over larger circle - mean over smaller")):
    d, e = np.array(rec[key]).T
    k = d.argmin()
    print("%s, divided by the scale:" % text)
    print("      most negative value %.2e (quadrature error there %.2e), median %.2e, share above 1e-12: %.3f" % (d[k], e[k], np.median(d), (d > 1e-12).mean()))
    print("      cases with difference < -(5 * quadrature error + 1e-13): %d" % (d < -(5 * e + 1e-13)).sum())
print("(c) largest int|h| / int dist(h, R_+^n)                       : %.4f" % best_ratio)
