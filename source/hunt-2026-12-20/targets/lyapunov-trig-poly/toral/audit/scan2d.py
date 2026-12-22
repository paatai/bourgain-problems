"""S8: direct attack on (a): scan of the whole (lambda, E) plane, 0.3 <= lambda <= 2 (auditor's own program).
Random potentials, scaled such that |c_ku| = 1. Then (a) allows a zero only at lambda = 1 (negative lambda follows from
L_{-lambda}(-E) = L_lambda(E)). For every lambda on a grid of step 0.025 the minimum of L over E (step 0.02) is computed. The three
lowest local minima of min_E L / min(1, lambda^2) are refined in both variables. Controls: potentials of Theorem 2 of the paper.
Because a zero can be a narrow cusp (dip_shape.py), the shape of L at the refined minima is printed too: D(h) = mean of L at the
four points (lambda +- h, E), (lambda, E +- h) minus L at the minimum, same orbits. Smooth minimum: D(.002) is about D(.02)/100."""
import cmath, math, random, sys, time
from itertools import product
import numpy as np
from crit import Aut, extremes
from critf import theorem2, zeros_f
from numerics import lyap

t0 = time.time()
rng = random.Random(2026)
MAPS = [(2, 1, 1, 1), (2, 1, 3, 2), (3, 1, 2, 1), (3, 2, 4, 3), (-2, -1, -1, -1), (-3, -1, -2, -1), (1, 1, 1, 2), (-2, -3, -1, -2)]
w = lambda lam: min(1.0, lam * lam)


def sup(f):
    return sum(abs(c) for c in f.values())


def scan(m, f, label):
    A = Aut(*m)
    ku, ks = extremes(A, f)
    r = 1.0 / abs(f[ku])
    f = {k: complex(c) * r if k != (0, 0) else float(complex(c).real) * r for k, c in f.items()}
    lams = [0.3 + 0.025 * i for i in range(69)]
    g = []
    for lam in lams:
        B = lam * sup(f) + 2.0
        a = lyap(m, f, lam, (int(2 * B / 0.02) + 1, -B, B), 40000, 1, 5)
        j = int(np.argmin(a[:, 1]))
        g.append((a[j, 1], a[j, 0]))
    q = [g[i][0] / w(lams[i]) for i in range(len(lams))]
    loc = [i for i in range(len(q)) if (i == 0 or q[i] <= q[i - 1]) and (i == len(q) - 1 or q[i] <= q[i + 1])]
    loc.sort(key=lambda i: q[i])
    fin = []
    for i in loc[:3]:
        lam, E, hl, hE = lams[i], g[i][1], 0.0125, 0.01
        for rd in range(4):
            best = None
            for dl in (-2, -1, 0, 1, 2):
                l2 = lam + dl * hl
                if l2 < 0.29:
                    continue
                a = lyap(m, f, l2, (21, E - 5 * hE, E + 5 * hE), 200000, 1, 31 + rd)
                j = int(np.argmin(a[:, 1]))
                if best is None or a[j, 1] / w(l2) < best[0]:
                    best = (a[j, 1] / w(l2), l2, a[j, 0])
            lam, E = best[1], best[2]
            hl, hE = hl / 2.5, hE / 2.5
        c = lyap(m, f, lam, [E - 0.02, E - 0.002, E, E + 0.002, E + 0.02], 4000000, 3, 77)
        up = [lyap(m, f, lam + d, [E], 4000000, 3, 77)[0, 1] for d in (-0.02, -0.002, 0.002, 0.02)]
        L0 = c[2, 1]
        d2 = (c[0, 1] + c[4, 1] + up[0] + up[3]) / 4 - L0       # shape: mean of L at distance 0.02 minus L at the minimum
        d3 = (c[1, 1] + c[3, 1] + up[1] + up[2]) / 4 - L0       # the same at distance 0.002; a cusp has d3 comparable to d2
        fin.append((L0, c[2, 2], lam, E, g[i][0], d2, d3))
    z = zeros_f(A, f, 1.0) if abs(abs(f[ks]) - 1) < 1e-9 else []
    fin.sort()
    print("%s A=%s cosines %d |c_ks|=%.3f (c) at lambda=1: %s | refined local minima (L; lambda, E): %s [%.0fs]" % (
        label, m, sum(1 for k in f if k > (0, 0)), abs(f[ks]), sorted({round(e, 5) for _, e in z}),
        "  ".join("%.5f (%.4f, %+.4f) grid %.3f D(.02)=%.4f D(.002)=%.4f" % (x[0], x[2], x[3], x[4], x[5], x[6]) for x in fin), time.time() - t0), flush=True)
    return fin, z


res = []
for m, v in (((2, 1, 1, 1), (1, 0)), ((-2, -1, -1, -1), (1, 0)), ((3, 1, 2, 1), (0, 1)), ((1, 1, 1, 2), (1, 0))):
    scan(m, {k: float(c) for k, c in theorem2(Aut(*m), v).items()}, "control")
ks_ = [k for k in product(range(-3, 4), repeat=2) if k > (0, 0)]
for n in range(40):
    m = MAPS[n % len(MAPS)]
    S = rng.sample(ks_, rng.choice((1, 2, 3, 3, 4, 5)))
    f = {}
    for k in S:
        c = rng.choice((1, -1)) * rng.uniform(0.3, 1.3)
        if n % 2:
            c = c * cmath.exp(2j * math.pi * rng.random())
        f[k] = complex(c)
        f[(-k[0], -k[1])] = complex(c).conjugate()
    if n % 4 == 0:                       # equal moduli at the two extremes, the most dangerous case
        A = Aut(*m)
        ku, ks = extremes(A, f)
        s = abs(f[ku]) / abs(f[ks])
        if ks not in (ku, (-ku[0], -ku[1])):
            f[ks] *= s
            f[(-ks[0], -ks[1])] *= s
    fin, z = scan(m, f, "random ")
    res.append((min(x[0] / w(x[2]) for x in fin), fin[0], m, z, max(x[6] / x[0] for x in fin)))
res.sort(key=lambda x: x[0])
print("random potentials: %d; smallest value of L / min(1, lambda^2) = %.4f, at (L, err, lambda, E) = %s, A = %s, (c): %s" % (len(res), res[0][0], res[0][1], res[0][2], res[0][3]))
print("number with a zero predicted by (c) at lambda = 1:", sum(1 for x in res if x[3]))
print("the ten smallest values:", " ".join("%.4f" % x[0] for x in res[:10]))
print("largest relative dip at distance 0.002, D(.002)/L: %.3f" % max(x[4] for x in res))
