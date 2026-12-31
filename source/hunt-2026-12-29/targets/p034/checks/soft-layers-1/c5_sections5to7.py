"""Sections 5-7 (not my part; quick sanity checks).
Lemma 4: greedy set S for random T in Z: sigma^>=7/8 on T, >=1/2 on T-T, |S|<=exp(5q) (q by brute force), number of steps < 40 q.
Prop. 1: theta(z)>0 and rho_Y = transform of J_Y in Z_N, density <= S(Y).
Constants: u log(9/8) > 1+log u at u=40 and derivative positive; 48e/256<1; tau^3/(25600 sqrt2) >= tau^3/40000; Gamma(1+l)<=l^l."""
import itertools, math, numpy as np
rng = np.random.default_rng(3)

def q_of(T):
    T = [t for t in T if t]
    best = 0
    for r in range(len(T), 0, -1):
        for Q in itertools.combinations(T, r):
            sums = {0: 0}
            ok = True; S = set([0])
            for t in Q:                                  # all 2^r subset sums distinct <=> quasi-independent
                N = {s + t for s in S}
                if N & S: ok = False; break
                S |= N
            if ok: return r
    return best

worstT = 9; worstD = 9; ms = 0; mj = 0
for trial in range(60):
    k = int(rng.integers(1, 9)); T = sorted(set(int(v) for v in rng.integers(-30, 31, k)))
    if set(T) <= {0}: continue
    q = q_of(T); S = {0}; J = 0
    while True:
        y = next((y for y in T if len(S | {s + y for s in S}) > 9 / 8 * len(S)), None)
        if y is None: break
        S |= {s + y for s in S}; J += 1
    f = lambda c: len(S & {s + c for s in S}) / len(S)
    worstT = min(worstT, min(f(t) for t in T)); worstD = min(worstD, min(f(a - b) for a in T for b in T))
    ms = max(ms, math.log(len(S)) / (5 * q)); mj = max(mj, J / (40 * q))
print('Lemma 4: min on T', worstT, '(>=.875)  min on T-T', worstD, '(>=.5)  max log|S|/(5q)', ms, ' max J/(40q)', mj)

mx = 0; mr = 0
for trial in range(40):
    N = int(rng.integers(5, 30)); m = int(rng.integers(1, 5)); Y = rng.integers(0, N, m); b = float(rng.uniform(.1, 2))
    j = np.arange(-60, 61); th = lambda s: (np.exp(-b * j ** 2)[None, :] * np.exp(1j * np.outer(s, j))).sum(axis=1)
    g = np.arange(N); dens = np.ones(N, complex)
    for y in Y: dens = dens * th(2 * np.pi * y * g / N)
    assert np.abs(dens.imag).max() < 1e-8 and dens.real.min() > 0
    f = np.zeros(N); f[0] = 1                             # law by convolution
    for y in Y:
        h = np.zeros(N)
        for jj in range(-60, 61): h += np.exp(-b * jj * jj) * np.roll(f, (jj * y) % N)
        f = h
    dens = dens.real / f[0]
    hat = np.array([(np.exp(-2j * np.pi * c * g / N) * dens).mean() for c in range(N)])
    mx = max(mx, np.abs(hat - f / f[0]).max()); mr = max(mr, dens.max() / (f.sum() / f[0]))
print('Prop 1: max |J_Y^ - rho_Y|', mx, ' max density/S(Y)', mr)
print('u=40:', 40 * math.log(9 / 8), '>', 1 + math.log(40), '; log(40e)=', math.log(40 * math.e), '<=5')
print('48e/256=', 48 * math.e / 256, ' 25600 sqrt2=', 25600 * math.sqrt(2), ' 256*4*6=', 256 * 24, ' 2^13=', 2 ** 13)
l = np.linspace(1, 50, 20001); print('max log Gamma(1+l)-l log l:', max(math.lgamma(1 + v) - v * math.log(v) for v in l))
