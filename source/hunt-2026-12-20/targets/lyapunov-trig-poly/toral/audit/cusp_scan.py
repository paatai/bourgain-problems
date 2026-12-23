"""S10: search for cusps of L in the whole (lambda, E) plane, 0.3 <= lambda <= 2 (auditor's own program).
A zero of L can be a cusp so narrow that L is not small at the nearest grid point (dip_shape.py: Bjerkloev's function). But it is always a
local minimum that is clearly lower than the values two grid steps away. So: L on a grid (lambda step .02, E step .02, the same orbit for
all points), all local minima in the 3x3 neighbourhood, index = mean of L two steps away in the four directions minus L. The points with
the largest index are refined to a resolution of 1e-5, and D(h) (see shape_old.py) is computed there. Scaling: |c_ku| = 1, so (a) allows
a zero only at lambda = 1."""
import cmath, math, random, sys, time
from itertools import product
import numpy as np
from crit import Aut, extremes
from critf import theorem2, zeros_f
from numerics import lyap

t0 = time.time()
limit = float(sys.argv[1]) if len(sys.argv) > 1 else 1200.0
rng = random.Random(77)
MAPS = [(2, 1, 1, 1), (-2, -1, -1, -1), (2, 1, 3, 2), (-2, -3, -1, -2), (3, 1, 2, 1), (-3, -1, -2, -1), (3, 2, 4, 3)]
lams = np.array([0.3 + 0.02 * i for i in range(86)])


def refine(m, f, lam, E):
    hl, hE = 0.01, 0.01
    for rd in range(6):
        best = None
        for d in (-1, -0.5, 0, 0.5, 1):
            a = lyap(m, f, lam + d * hl, (17, E - hE, E + hE), 300000, 1, 60 + rd)
            j = int(np.argmin(a[:, 1]))
            if best is None or a[j, 1] < best[0]:
                best = (a[j, 1], lam + d * hl, a[j, 0])
        lam, E = best[1], best[2]
        hl, hE = hl / 4, hE / 4
    c = lyap(m, f, lam, [E] + [E + s * h for h in (0.02, 0.002, 0.0002) for s in (1, -1)], 1500000, 2, 33)[:, 1]
    D = []
    for i, h in enumerate((0.02, 0.002, 0.0002)):
        u = [lyap(m, f, lam + s * h, [E], 1500000, 2, 33)[0, 1] for s in (1, -1)]
        D.append((c[1 + 2 * i] + c[2 + 2 * i] + sum(u)) / 4 - c[0])
    return c[0], lam, E, D


def scan(m, f, label):
    A = Aut(*m)
    ku, ks = extremes(A, f)
    r = 1.0 / abs(f[ku])
    f = {k: complex(c) * r if k != (0, 0) else float(complex(c).real) * r for k, c in f.items()}
    B = 2 * sum(abs(c) for c in f.values()) + 2.0
    n = int(2 * B / 0.02) + 1
    L = np.array([lyap(m, f, lam, (n, -B, B), 40000, 1, 5)[:, 1] for lam in lams])
    es = np.linspace(-B, B, n)
    c = L[2:-2, 2:-2]
    idx = (L[:-4, 2:-2] + L[4:, 2:-2] + L[2:-2, :-4] + L[2:-2, 4:]) / 4 - c
    mn = np.ones_like(c, bool)
    for i, j in product((-1, 0, 1), repeat=2):
        if (i, j) != (0, 0):
            mn &= c <= L[2 + i:L.shape[0] - 2 + i, 2 + j:L.shape[1] - 2 + j]
    pts = sorted(((idx[i, j], i, j) for i, j in zip(*np.nonzero(mn))), reverse=True)
    out = []
    for q, i, j in pts[:3]:
        L0, lam, E, D = refine(m, f, lams[i + 2], es[j + 2])
        out.append((D[1] / L0, q, L[i + 2, j + 2], L0, lam, E, D))
    z = sorted({round(e, 4) for _, e in zeros_f(A, f, 1.0)}) if abs(abs(f[ks]) - 1) < 1e-9 else []
    print("%s A=%s cosines %d |c_ks|=%.3f (c): %s local minima %d | %s [%.0fs]" % (
        label, m, sum(1 for k in f if k > (0, 0)), abs(f[ks]), z, len(pts),
        " ; ".join("index %.4f grid L %.4f -> L %.5f at (%.5f, %+.5f), D(.02)=%.4f D(.002)=%.4f D(.0002)=%.4f" % (o[1], o[2], o[3], o[4], o[5], *o[6]) for o in out), time.time() - t0), flush=True)
    return out


for m, v in (((2, 1, 1, 1), (1, 0)), ((3, 1, 2, 1), (0, 1))):
    scan(m, {k: float(c) for k, c in theorem2(Aut(*m), v).items()}, "control")
ks_ = [k for k in product(range(-3, 4), repeat=2) if k > (0, 0)]
worst = []
n = 0
while time.time() - t0 < limit:
    m = MAPS[n % len(MAPS)]
    S = rng.sample(ks_, rng.choice((1, 2, 3, 3, 4)))
    f = {}
    for k in S:
        c = rng.choice((1, -1)) * rng.uniform(0.3, 1.2)
        if rng.random() < 0.5:
            c = c * cmath.exp(2j * math.pi * rng.random())
        f[k], f[(-k[0], -k[1])] = complex(c), complex(c).conjugate()
    if n % 3 == 0:
        A = Aut(*m)
        ku, ks = extremes(A, f)
        if ks not in (ku, (-ku[0], -ku[1])):
            s = abs(f[ku]) / abs(f[ks])
            f[ks] *= s
            f[(-ks[0], -ks[1])] *= s
    for o in scan(m, f, "random "):
        worst.append((o[0], o[3], o[4], o[5], m, n))
    n += 1
worst.sort(reverse=True)
print("random potentials %d, refined points %d; five largest D(.002)/L (value, L, lambda, E, A, number):" % (n, len(worst)))
for x in worst[:5]:
    print("  ", x)
print("smallest L at a refined point:", min(worst, key=lambda x: x[1]))
