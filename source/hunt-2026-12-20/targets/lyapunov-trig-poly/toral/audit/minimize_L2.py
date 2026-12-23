"""S9b: search for a counterexample to (a), (b), scale-free version of S9 (auditor's own program).
In S9 almost all random starts ran to the bound sum |c_k|^2 = 1, because L decreases with the size of f. Here the objective is
J = L / phi(r), r^2 = sum_{k in S} |c_k|^2, phi(r) = log(1 + 0.45 r^2)/2 (about the typical minimum of L for a potential of norm r), r >= 0.7.
So the search goes to potentials with an unusually small exponent. Frequencies: type R: random sets of 2 to 5 frequencies;
type B: sets whose extreme frequencies satisfy the conditions on k_u, k_s in (b), with 0 to 3 inner frequencies."""
import cmath, math, random, sys, time
from itertools import product
import numpy as np
from scipy.optimize import minimize
from crit import Aut, extremes
from randtest import pairs, inner
from numerics import lyap

t0 = time.time()
limit = float(sys.argv[1]) if len(sys.argv) > 1 else 1200.0
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 2027)
MAPS = [(2, 1, 1, 1), (-2, -1, -1, -1), (2, 1, 3, 2), (-2, -3, -1, -2), (3, 1, 2, 1), (-3, -1, -2, -1)]
ks_ = [k for k in product(range(-3, 4), repeat=2) if k > (0, 0)]
PA = {m: pairs(Aut(*m)) for m in MAPS}


def pot(S, p, cplx):
    c = [complex(p[2 * i], p[2 * i + 1]) for i in range(len(S))] if cplx else [complex(x) for x in p[:len(S)]]
    r = math.sqrt(sum(abs(z) ** 2 for z in c))
    if r < 0.7:
        c = [z * 0.7 / max(r, 1e-12) for z in c]
        r = 0.7
    f = {}
    for k, z in zip(S, c):
        f[k], f[(-k[0], -k[1])] = z, z.conjugate()
    return f, 0.5 * math.log(1 + 0.45 * r * r), r


def J(m, S, cplx, N, sd):
    def g(p):
        f, ph, _ = pot(S, p, cplx)
        return lyap(m, f, 1.0, [p[-1]], N, 1, sd)[0, 1] / ph
    return g


out = []
n = 0
while time.time() - t0 < limit:
    m = MAPS[n % len(MAPS)]
    A = Aut(*m)
    typ = "RB"[(n // len(MAPS)) % 2]
    if typ == "R":
        S = rng.sample(ks_, rng.choice((2, 3, 4, 5)))
    else:
        ku, ks = rng.choice(PA[m])
        S = [ku] if ks in (ku, (-ku[0], -ku[1])) else [ku, ks]
        I = [k for k in inner(A, ku, ks, 3) if k not in S and (-k[0], -k[1]) not in S]
        S += rng.sample(I, min(len(I), rng.choice((0, 1, 2, 2, 3))))
    cplx = rng.random() < 0.4
    d = len(S) * (2 if cplx else 1)
    x = np.array([rng.gauss(0, 1.0 / (1.4 if cplx else 1)) for _ in range(d)] + [rng.uniform(-2, 2)])
    r = minimize(J(m, S, cplx, 40000, 3), x, method="Nelder-Mead", options=dict(maxfev=400, xatol=1e-4, fatol=1e-5, adaptive=True))
    x = r.x
    if r.fun < 0.4:
        for N, sd in ((200000, 8), (800000, 9)):
            sim = np.vstack([x] + [x + 0.01 * np.eye(len(x))[i] for i in range(len(x))])
            r = minimize(J(m, S, cplx, N, sd), x, method="Nelder-Mead", options=dict(maxfev=250, xatol=1e-6, fatol=1e-7, adaptive=True, initial_simplex=sim))
            x = r.x
    f, ph, rr = pot(S, x, cplx)
    L = lyap(m, f, 1.0, [x[-1]], 3000000, 2, 501)[0]
    g = {k: c for k, c in f.items() if abs(c) > 1e-3}
    ku, ks = extremes(A, g)
    out.append((L[1] / ph, L[1], abs(g[ku]), abs(g[ks]), typ, m, n))
    print("%3d %s A=%s J = %.4f L = %.6f E = %+.4f |c_ku| = %.4f |c_ks| = %.4f norm %.3f f: %s [%.0fs]" % (
        n, typ, m, L[1] / ph, L[1], x[-1], abs(g[ku]), abs(g[ks]), rr,
        " ".join("%s:%s" % (k, "%.4f" % f[k].real if abs(f[k].imag) < 1e-9 else "%.4f@%.3f" % (abs(f[k]), cmath.phase(f[k]) / 2 / math.pi)) for k in S),
        time.time() - t0), flush=True)
    n += 1
out.sort()
low = [x for x in out if x[1] < 0.02]
print("starts %d; end points with L < 0.02: %d; their | |c_ku|-1 |, | |c_ks|-1 |: %s" % (n, len(low), [("%.4f" % abs(x[2] - 1), "%.4f" % abs(x[3] - 1), x[4], x[6]) for x in low]))
print("smallest J among the others:", ["%.3f" % x[0] for x in out if x[1] >= 0.02][:8])
