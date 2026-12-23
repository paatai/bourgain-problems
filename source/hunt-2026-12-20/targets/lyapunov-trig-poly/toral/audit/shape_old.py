"""Shape test for the potentials of randtest.py and randtest2.py for which the theorem says: no zero (auditor's own program).
At a zero L has a cusp (see dip_shape.py). For every potential the minimum over E is located again near the value printed before, and
D(h) = mean of L at (lambda +- h, E), (lambda, E +- h) minus L(lambda, E) is computed with the same orbits for h = .02, .002, .0002.
Smooth minimum: D is negligible against L at h = .002. Cusp: D(.002)/L is of order 0.1 or larger."""
import cmath, math, re, sys, time
from fractions import Fraction as Fr
import numpy as np
from numerics import lyap

t0 = time.time()
TERM = re.compile(r"\((-?\d+), (-?\d+)\):(-?\d+(?:/\d+)?)")
jobs = []


def real(terms):
    f = {}
    for k, c in terms:
        f[k] = float(c)
        if k != (0, 0):
            f[(-k[0], -k[1])] = float(c)
    return f


m = None
for l in open("out_randtest_1.txt"):
    if l.startswith("### A ="):
        m = tuple(int(x) for x in re.search(r"\(([^)]*)\)", l).group(1).split(","))
    elif l.startswith("NONE"):
        a, b = l.split("| min over E:")
        jobs.append(("rand", m, real([((int(x), int(y)), Fr(c)) for x, y, c in TERM.findall(a.split("f:")[1])]), float(b.split(" at ")[1])))
cat = (2, 1, 1, 1)
for l in open("out_randtest2.txt"):
    if "signs" in l and "(c): []" in l:
        s = [int(x) for x in re.search(r"signs \(([^)]*)\)", l).group(1).split(",")]
        jobs.append(("S1", cat, real(zip(((1, 0), (0, 1), (2, 1), (3, 2)), s)), float(l.split("at E =")[1])))
    elif "v with c_ku" in l:
        cu, cs = re.search(r"c_ku = (\S+)  c_ks = (\S+)", l).groups()
        jobs.append(("S2", cat, real([((1, 0), 1), ((0, 1), Fr(cs)), ((2, 1), 1), ((3, 2), Fr(cu))]), float(l.split("at E =")[1])))
    elif re.match(r"\s+(ineq|latt|pos)\s+A=", l):
        q = tuple(int(x) for x in re.search(r"A=\(([^)]*)\)", l).group(1).split(","))
        a, b = l.split("min L =")
        jobs.append(("S3", q, real([((int(x), int(y)), Fr(c)) for x, y, c in TERM.findall(a.split("f:")[1])]), float(b.split("at E =")[1])))
    elif "phases [" in l:
        p = [cmath.exp(2j * math.pi * float(x)) for x in re.findall(r"'(-?[\d.]+)'", l)]
        f = {}
        for k, c in zip(((1, 0), (0, 1), (2, 1), (3, 2)), p):
            f[k], f[(-k[0], -k[1])] = c, c.conjugate()
        jobs.append(("S4", cat, f, float(l.split("at E =")[1])))
jobs.append(("cos", cat, {(1, 0): 1.0, (-1, 0): 1.0}, 0.2475))
print("potentials:", len(jobs), {t: sum(1 for j in jobs if j[0] == t) for t in ("rand", "S1", "S2", "S3", "S4", "cos")}, flush=True)
worst = []
for tag, m, f, E in jobs:
    for h, n in ((0.02, 41), (0.002, 21), (0.0002, 11)):
        r = lyap(m, f, 1.0, (n, E - h, E + h), 400000, 1, 21)
        E = r[int(np.argmin(r[:, 1])), 0]
    H = (0.02, 0.002, 0.0002)
    c = lyap(m, f, 1.0, [E] + [E + s * h for h in H for s in (1, -1)], 1500000, 2, 33)[:, 1]
    D = []
    for i, h in enumerate(H):
        u = [lyap(m, f, 1 + s * h, [E], 1500000, 2, 33)[0, 1] for s in (1, -1)]
        D.append((c[1 + 2 * i] + c[2 + 2 * i] + sum(u)) / 4 - c[0])
    worst.append((max(D[1], D[2]) / c[0], c[0], tag, m, E))
    print("%-4s A=%s L = %.4f at E = %+.5f  D(.02) = %.5f D(.002) = %.5f D(.0002) = %.5f [%.0fs]" % (tag, m, c[0], E, D[0], D[1], D[2], time.time() - t0), flush=True)
worst.sort(reverse=True)
print("largest max(D(.002), D(.0002))/L:", ["%.4f" % w[0] for w in worst[:5]], worst[0])
print("smallest L: %.4f" % min(w[1] for w in worst))
