#!/usr/bin/env python3
"""AUDIT8-KAM, script b.  Independent tests of the elementary statements of Section 13:
 (1) (13.2), (13.3) in exact arithmetic, by brute force expansion of |sum a_n q_n|^{2p+2};
 (2) Lemma 36 (a), (b), (d) on random finite parameter sets (exact divided differences);
 (3) Lemma 37: coefficientwise majorization {F,G}^sp <= {F^sp,G^sp}_+ for random polynomials in (theta,y,q,qbar);
 (4) Lemma 23': eigenvectors and eigenvalues of B0+D(tau), divided differences up to order p in one tau, scaling with del;
 (5) (13.6): the factor e^{sp+g} against e^{4 Sig} for random positions."""
import itertools, math, random
from collections import defaultdict
from fractions import Fraction as Fr
import numpy as np
random.seed(1); rng = np.random.default_rng(1)

def multi(n, d):
    if n == 1: yield (d,); return
    for i in range(d + 1):
        for r in multi(n - 1, d - i): yield (i,) + r

print("(1) identity (13.2), (13.3)")
for p in (1, 2, 3, 4):
    N, X = 3, 4
    psi = [[Fr(random.randint(-9, 9), random.randint(1, 9)) for x in range(X)] for n in range(N)]; lam = Fr(-7, 3); c = [Fr(random.randint(-5, 5)) for n in range(N)]
    Z = defaultdict(Fr)                                           # terms I^gam of (lam/(p+1)) sum_x |sum_n psi_n(x) q_n|^{2p+2}
    for x in range(X):
        # (sum a_n q_n)^{p+1} by p+1 multiplications, no multinomial formula used
        P = {(0,) * N: Fr(1)}
        for _ in range(p + 1):
            Q = defaultdict(Fr)
            for g, v in P.items():
                for n in range(N): h = list(g); h[n] += 1; Q[tuple(h)] += v * psi[n][x]
            P = Q
        for g, v in P.items(): Z[g] += lam / (p + 1) * v * v      # alpha = beta
    ok = True
    for n in range(N):
        for n0 in range(N):
            g = [0] * N; g[n0] += p; g[n] += 1; coef = Z[tuple(g)] * g[n]     # d/dI_n of the monomial, coefficient of I_{n0}^p
            T = sum(psi[n][x] ** 2 * psi[n0][x] ** (2 * p) for x in range(X)); ok &= coef == lam * (p + 1 - p * (n == n0)) * T
    for n0 in range(N):
        tot = Fr(0)
        for n in range(N): g = [0] * N; g[n0] += p; g[n] += 1; tot += c[n] * Z[tuple(g)] * g[n]
        D = [sum(c[n] * psi[n][x] ** 2 for n in range(N)) for x in range(X)]
        rhs = lam * ((p + 1) * sum(psi[n0][x] ** (2 * p) * D[x] for x in range(X)) - p * c[n0] * sum(psi[n0][x] ** (2 * p + 2) for x in range(X))); ok &= tot == rhs
    print("   p = %d: exact equality for all n, n_0: %s" % (p, ok))

def dd(f, t):                                                      # divided differences f[t_0..t_i], i = 0..len-1
    a = list(f); out = [a[0]]
    for k in range(1, len(t)): a = [(a[i + 1] - a[i]) / (t[i + k] - t[i]) for i in range(len(a) - 1)]; out.append(a[0])
    return out
def star(f, t, p):                                                  # sum_i sup |f[t_0..t_i]| over all (i+1)-subsets of the finite set t
    s = 0
    for i in range(p + 1): s += max(abs(dd([f[j] for j in J], [t[j] for j in J])[-1]) for J in itertools.combinations(range(len(t)), i + 1))
    return s
print("(2) Lemma 36 (norm with divided differences) on random sets of 6 points in [1,2], values random (rough functions)")
for p in (1, 2, 3):
    w1 = w2 = 0
    for _ in range(200):
        t = sorted(Fr(random.randint(1000, 2000), 1000) for _ in range(6))
        if len(set(t)) < 6: continue
        f = [Fr(random.randint(-9, 9), 7) for _ in t]; g = [Fr(random.randint(-9, 9), 7) for _ in t]
        sf, sg = star(f, t, p), star(g, t, p); fg = star([a * b for a, b in zip(f, g)], t, p)
        if sf * sg: w1 = max(w1, float(fg / (sf * sg)))
        h = [Fr(1) + Fr(random.randint(0, 9), 7) if random.random() < .5 else -Fr(1) - Fr(random.randint(0, 9), 7) for _ in t]; a = 1 / min(abs(v) for v in h); sh = star(h, t, p)
        w2 = max(w2, float(star([1 / v for v in h], t, p) / (a * (1 + a * sh) ** p)))
    print("   p = %d: max |FG|*/(|F|*|G|*) = %.4f,  max |1/F|*/(a(1+a|F|*)^p) = %.4f   (both must be <= 1)" % (p, w1, w2))
print("    (d): F = product of (t-c_i) (p-th divided difference 1), E = {|F| <= delta}: |E| against (2p+1)((p+1)delta)^{1/p}")
def meas(c, d):                                                     # exact measure of {t in [1,2] : |prod(t-c_i)| <= d} from the real roots of F = d, F = -d
    P = np.poly(c); e = [1., 2.]
    for q in (d, -d):
        R = P.copy(); R[-1] -= q; r = np.roots(R); e += [v.real for v in r if abs(v.imag) < 1e-7 and 1 < v.real < 2]
    e = np.sort(e); mid = (e[1:] + e[:-1]) / 2; return sum((b - a) for a, b, m in zip(e[:-1], e[1:], mid) if abs(np.prod(m - c)) <= d)
for p in (1, 2, 3, 4, 6):
    w = 0
    for tr in range(400):
        c = 1 + rng.random(p) if tr else 1.5 + 0.5 * np.cos(np.pi * (np.arange(p) + .5) / p)
        for d in 10. ** -rng.integers(1, 7, 3): w = max(w, meas(c, d) / ((2 * p + 1) * ((p + 1) * d) ** (1 / p)))
    print("   p = %d: max ratio %.3f (must be <= 1)" % (p, w))

print("(3) Lemma 37")
B, X = 2, 4; h = [0, 0, 1.3, 2.9]                                  # h = 0 for theta, y and the first two q's
def rnd(nm):
    f = defaultdict(float)
    for _ in range(nm): f[(tuple(rng.integers(-2, 3, B)), tuple(rng.integers(0, 2, B)), tuple(rng.integers(0, 3, X) * (rng.random(X) < .5)), tuple(rng.integers(0, 3, X) * (rng.random(X) < .5)))] += rng.normal()
    return f
def sp(M):
    k, l, a, b = M; v = ([0] if any(k) or any(l) else []) + [h[x] for x in range(X) if a[x] or b[x]]; return max(v) - min(v) if v else 0
def br(F, G, plus):
    o = defaultdict(float)
    for (k, l, a, b), u in F.items():
        for (k2, l2, a2, b2), v in G.items():
            K = tuple(map(sum, zip(k, k2))); L = tuple(map(sum, zip(l, l2))); A = tuple(map(sum, zip(a, a2))); Bb = tuple(map(sum, zip(b, b2)))
            for i in range(B):
                for w in ((k[i] * l2[i], -l[i] * k2[i]) if not plus else (abs(k[i]) * l2[i], l[i] * abs(k2[i]))):
                    if w: q = list(L); q[i] -= 1; o[(K, tuple(q), A, Bb)] += w * u * v
            for x in range(X):
                for w in ((a[x] * b2[x], -b[x] * a2[x]) if not plus else (a[x] * b2[x], b[x] * a2[x])):
                    if w: q = list(A); q2 = list(Bb); q[x] -= 1; q2[x] -= 1; o[(K, L, tuple(q), tuple(q2))] += w * u * v
    return o
bad = tot = 0
for _ in range(200):
    F, G = rnd(6), rnd(6); R = br(F, G, False); P = br({M: abs(c) * math.exp(sp(M)) for M, c in F.items()}, {M: abs(c) * math.exp(sp(M)) for M, c in G.items()}, True)
    for M, c in R.items(): tot += 1; bad += abs(c) * math.exp(sp(M)) > P[M] * (1 + 1e-12) + 1e-14
print("   monomials checked: %d, violations: %d" % (tot, bad))

print("(4) Lemma 23' with p = 3: B = B0+diag(D(tau)), D_a = del*(smooth function of tau); norm sup + divided differences on 6 points")
n = 5; A0 = rng.normal(size=(n, n)); B0 = np.diag([0., .31, .72, 1.1, 1.62]) + 0.02 * (A0 + A0.T); w0, Q0 = np.linalg.eigh(B0); t = np.linspace(1, 2, 6); co = rng.normal(size=(n, 4))
for de in (1e-1, 1e-2, 1e-3):
    M_, V_ = [], []
    for s in t:
        w, Q = np.linalg.eigh(B0 + de * np.diag(co @ np.array([1, s, s ** 2, np.sin(3 * s)]))); Q = Q * np.sign((Q * Q0).sum(0)); M_.append(w); V_.append(Q)
    M_, V_ = np.array(M_), np.array(V_); D = de * np.array([co @ np.array([1, s, s ** 2, np.sin(3 * s)]) for s in t]); lin = M_ - w0 - D @ (Q0 ** 2)
    e1 = max(star(list(V_[:, a, c] - Q0[a, c]), list(t), 3) for a in range(n) for c in range(n)); e2 = max(star(list(lin[:, c]), list(t), 3) for c in range(n)); dl = max(star(list(D[:, a]), list(t), 3) for a in range(n))
    print("   del = |D|* = %.2e: |eta-eta0|*/del = %.3f, |mu-mu0-sum eta0^2 D|*/del^2 = %.3f" % (dl, e1 / dl, e2 / dl ** 2))

print("(5) (13.6): sites on a line, boundary layer of width ell; h(n) = max(ell-d(n),0); no factor in the shell block")
w = -9
for _ in range(20000):
    ell = 20.; i2 = 2 * rng.integers(2, 5); x = rng.uniform(0, 60); xn = x + rng.laplace(scale=rng.choice([1, 5, 20]), size=i2); xn = np.maximum(xn, 0); hh = np.maximum(ell - xn, 0); Sig = np.abs(xn - x).sum()
    s = hh.max() - hh.min(); srt = np.sort(hh)[::-1]; g = max(srt[0] + srt[1] - srt[2:].sum(), srt[0] - srt[1:].sum()); w = max(w, s + g - 2 * Sig)
print("   max of sp+g-2Sig = %.3g (the text needs sp+g <= 4 Sig)" % w)
