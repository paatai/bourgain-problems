"""S9: search for a counterexample to (a), (b) without use of the theorem (auditor's own program).
For a random set S of 3 to 5 frequencies and a random matrix A, L_1(E) is minimized over all coefficients c_k (k in S; real, or complex
for every second start) and E by Nelder-Mead, with the restriction sum_{k in S} |c_k|^2 >= 1 (small potentials have small L).
A fixed orbit is used in one minimization, so the function is smooth. The end point is recomputed with an independent long orbit.
(a) says: an end point with L = 0 must have |c_ku| = 1; (b) says |c_ks| = 1 too, and more."""
import cmath, math, random, sys, time
from itertools import product
import numpy as np
from scipy.optimize import minimize
from crit import Aut, extremes
from critf import zeros_f, theorem2
from numerics import lyap

t0 = time.time()
limit = float(sys.argv[1]) if len(sys.argv) > 1 else 1500.0
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 334)
MAPS = [(2, 1, 1, 1), (2, 1, 3, 2), (3, 1, 2, 1), (-2, -1, -1, -1), (-3, -1, -2, -1), (-2, -3, -1, -2)]
ks_ = [k for k in product(range(-3, 4), repeat=2) if k > (0, 0)]


def pot(S, p, cplx):
    c = [complex(p[2 * i], p[2 * i + 1]) for i in range(len(S))] if cplx else [complex(x) for x in p[:len(S)]]
    r = math.sqrt(sum(abs(z) ** 2 for z in c))
    if r < 1:
        c = [z / max(r, 1e-12) for z in c]
    f = {}
    for k, z in zip(S, c):
        f[k] = z
        f[(-k[0], -k[1])] = z.conjugate()
    return f


def run(m, S, cplx, x0):
    fun = lambda N, sd: (lambda p: lyap(m, pot(S, p, cplx), 1.0, [p[-1]], N, 1, sd)[0, 1])
    r = minimize(fun(60000, 3), x0, method="Nelder-Mead", options=dict(maxfev=350, xatol=1e-4, fatol=1e-5, adaptive=True))
    x = r.x
    if r.fun < 0.05:
        for N, sd in ((200000, 8), (800000, 9)):
            sim = np.vstack([x] + [x + 0.01 * np.eye(len(x))[i] for i in range(len(x))])
            r = minimize(fun(N, sd), x, method="Nelder-Mead", options=dict(maxfev=250, xatol=1e-6, fatol=1e-7, adaptive=True, initial_simplex=sim))
            x = r.x
    f = pot(S, x, cplx)
    return f, x[-1], lyap(m, f, 1.0, [x[-1]], 4000000, 3, 501)[0]


def report(tag, m, S, f, E, L):
    A = Aut(*m)
    g = {k: c for k, c in f.items() if abs(c) > 1e-6}
    ku, ks = extremes(A, g)
    print("%s A=%s L = %.6f +- %.0e at E = %+.5f |c_ku| = %.5f |c_ks| = %.5f norm %.3f f: %s [%.0fs]" % (
        tag, m, L[1], L[2], E, abs(g[ku]), abs(g[ks]), math.sqrt(sum(abs(c) ** 2 for c in g.values()) / 2),
        " ".join("%s:%.4f%s" % (k, abs(f[k]) if abs(f[k].imag) > 1e-9 else f[k].real, "" if abs(f[k].imag) <= 1e-9 else "@%.3f" % (cmath.phase(f[k]) / 2 / math.pi)) for k in S),
        time.time() - t0), flush=True)
    return abs(g[ku]), abs(g[ks])


# controls: frequencies of a potential with a zero, start at a distance
for m, v in (((2, 1, 1, 1), (1, 0)), ((-2, -1, -1, -1), (1, 0))):
    f0 = theorem2(Aut(*m), v)
    S = [k for k in f0 if k > (0, 0)]
    for s in range(3):
        x0 = np.array([float(f0[k]) * rng.uniform(0.6, 1.4) for k in S] + [float(-f0.get((0, 0), 0)) + rng.uniform(-0.3, 0.3)])
        f, E, L = run(m, S, False, x0)
        report("control", m, S, f, E, L)

out = []
n = 0
while time.time() - t0 < limit:
    m = MAPS[n % len(MAPS)]
    S = rng.sample(ks_, rng.choice((3, 4, 4, 5)))
    cplx = n % 2 == 1
    d = len(S) * (2 if cplx else 1)
    x0 = np.array([rng.gauss(0, 0.8) for _ in range(d)] + [rng.uniform(-2, 2)])
    f, E, L = run(m, S, cplx, x0)
    a, b = report("start %3d" % n, m, S, f, E, L)
    out.append((L[1], L[2], a, b))
    n += 1
out.sort()
low = [x for x in out if x[0] < 0.003]
print("starts %d; end points with L < 0.003: %d; among them largest | |c_ku|-1 | = %s, largest | |c_ks|-1 | = %s" % (
    len(out), len(low), max((abs(x[2] - 1) for x in low), default=None), max((abs(x[3] - 1) for x in low), default=None)))
print("smallest L among the other end points: %s" % (min((x for x in out if x[0] >= 0.003), default=None),))
