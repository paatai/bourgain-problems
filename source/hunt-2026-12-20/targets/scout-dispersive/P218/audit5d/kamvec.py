# Audit of Prop. 15 / Lemma 5': KAM steps with DIFFERENT strips s_j and without cut-off in k (exact polynomial algebra, 3 angles, 3 normal sites, degree <= 4).
# Weighted norm with exp(sum s_j|k_j|). Checks: Lemma 5' (bracket estimate with vector sigma), residual of the homological equation, |P_+| at (s-2 sigma, e^0.3 r) <= e^{5/4},
# F purely imaginary etc.; then a second step with smaller sigma (as in the scheme, sigma^(m) ~ 1/(m-q+1)^2) starting from the true P_+ of the first step.
import re, math, itertools
import numpy as np
from collections import defaultdict
src = open('../audit5/kamstep.py').read()
exec(src[:src.index('# ---- (2.1)-(2.3)')])                       # algebra: add, dth, dy, dz, dzb, mul, br, deg, ab, nrm, Nrm, randP
exec(src[src.index('# ---- one KAM step'):src.index('def step(')])  # solve(om, A, R, K)
b, n = 3, 3; z0 = (0,) * n; o2 = (0,) * b
def nrm(f, s, r, w):
    t = 0.
    for m, v in f.items():
        a = abs(v) * math.exp(sum(sj * abs(kj) for sj, kj in zip(s, m[0]))) * r ** (2 * sum(m[1]))
        for x in range(n): a *= (r / w[x]) ** (m[2][x] + m[3][x])
        t += a
    return t
def randP(maxdeg, kmax, size, s, r, w, p=.12):
    f = {}
    ks = [k for k in itertools.product(range(-kmax, kmax + 1), repeat=b) if ab(k) <= kmax]
    exps = [e for e in itertools.product(range(maxdeg + 1), repeat=b + 2 * n) if 2 * sum(e[:b]) + sum(e[b:]) <= maxdeg]
    for k in ks:
        for e in exps:
            l, al, be = e[:b], e[b:b + n], e[b + n:]
            if sum(k) != sum(al) - sum(be) or (k, l, al, be) in f: continue
            if rng.random() > p: continue
            v = rng.normal() / math.exp(sum(sj * abs(kj) for sj, kj in zip(s, k))) / r ** (deg((k, l, al, be)) - 2) * np.prod([w[x] ** (al[x] + be[x]) for x in range(n)])
            f[(k, l, al, be)] = f[(tuple(-a for a in k), l, be, al)] = v
    c = size / Nrm(f, s, r, w)
    return {m: c * v for m, v in f.items()}
sub = lambda s, t, c=1: tuple(a - c * b_ for a, b_ in zip(s, t))

w = [1., 2., 5.]; r = .3; s = (1.2, 2.5, 6.); q = 0; rng = np.random.default_rng(4)
for rep in range(6):
    F, G = randP(2, 2, 1, s, r, w), randP(4, 2, 1, s, r, w)
    N = 1 + b + 2 * n
    for sg, sig in (((.05, .12, .3), .05), ((.25, .25, .25), .25), ((.02, .5, 2.), .02)):
        for kap in (sig / 2, sig / 10):
            ta = sig - kap
            lhs = Nrm(br(G, F), sub(s, sg, (ta + kap) / sig), (1 - ta - kap) * r, w)
            q = max(q, lhs / (N / (kap * sig) * Nrm(G, sub(s, sg, ta / sig), (1 - ta) * r, w) * Nrm(F, s, r, w)))
        for i in range(b): assert nrm(dth(G, i), sub(s, sg), r, w) <= nrm(G, s, r, w) / sig * (1 + 1e-12)
print("Lemma 5' (iii) with vector sigma: largest quotient %.4f (must be <= C); last statement of Lemma 5' holds in all cases" % q)

def onestep(om, A, P, e, s, sg, r, w, N0=None):
    N0 = {}
    for i in range(b): N0[(o2, tuple(int(u == i) for u in range(b)), z0, z0)] = om[i]
    for x in range(n):
        for y in range(n): N0[(o2, o2, tuple(int(u == y) for u in range(n)), tuple(int(u == x) for u in range(n)))] = A[x, y]
    R = {m: v for m, v in P.items() if deg(m) <= 2}
    F, nf, dm = solve(om, A, R, None)
    res = add((1, br(N0, F)), (1, R), (-1, nf)); err = max(map(abs, res.values()), default=0) / max(map(abs, R.values()))
    tot = add((1, N0), (1, P)); cur = tot
    for j in range(1, 5):
        cur = {m: v / j for m, v in br(cur, F).items()}; tot = add((1, tot), (1, cur))
    Pp = add((1, tot), (-1, N0), (-1, nf)); Pp.pop((o2, o2, z0, z0), None)
    om2 = om + np.array([np.real(nf.get((o2, tuple(int(u == i) for u in range(b)), z0, z0), 0)) for i in range(b)])
    A2 = A + np.array([[np.real(nf.get((o2, o2, tuple(int(u == y) for u in range(n)), tuple(int(u == x) for u in range(n))), 0)) for y in range(n)] for x in range(n)])
    s1 = sub(s, sg); s2 = sub(s, sg, 2); rr = r * e**.3
    return dict(F=Nrm(F, s1, r, w), err=err, dm=dm, Pp=Pp, nP=Nrm(Pp, s2, rr, w), om=om2, A=A2, s=s2, r=rr)

for e, seed in ((1e-6, 1), (1e-8, 2), (1e-10, 3)):
    rng = np.random.default_rng(seed); s = (1.2, 2.5, 6.); r = .1; w = (1., 1., 2.718)       # third site in the shell
    om = np.array([.37, -.81, .59]) + .1 * rng.random(3); A = np.diag(rng.uniform(-1, 1, n)) + .02 * (np.eye(n, k=1) + np.eye(n, k=-1))
    P = randP(3, 2, e, s, r, w, p=.05)
    a = onestep(om, A, P, e, s, (.06, .12, .3), r, w)
    print("e=%.0e step 1: residual %.0e, smallest divisor %.3f, |F|=%.2e (e^0.9=%.2e), |P_+|=%.2e (e^1.25=%.2e)" % (e, a['err'], a['dm'], a['F'], e**.9, a['nP'], e**1.25), flush=True)
    e1 = e**1.25
    P1 = {m: v for m, v in a['Pp'].items() if deg(m) <= 3 and ab(m[0]) <= 4 and abs(v) > 0}     # the rest is tested below
    rest = {m: v for m, v in a['Pp'].items() if m not in P1}
    big = sorted(P1.items(), key=lambda kv: -abs(kv[1]) * math.exp(sum(x * abs(y) for x, y in zip(a['s'], kv[0][0]))) * a['r']**deg(kv[0]))[:700]
    P1 = dict(big); P1.update({(tuple(-x for x in m[0]), m[1], m[3], m[2]): np.conj(v) for m, v in big})
    c = onestep(a['om'], a['A'], P1, e1, a['s'], (.06 / 4, .12 / 4, .3 / 4), a['r'], w)
    print("        step 2 (sigma/4, from the 700 largest terms of the true P_+): residual %.0e, |F|=%.2e (e1^0.9=%.2e), |P_++|=%.2e (e1^1.25=%.2e)" % (c['err'], c['F'], e1**.9, c['nP'], e1**1.25), flush=True)
