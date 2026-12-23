# Own check of Sections 2 and 3: polynomial algebra in (theta,y,z,zbar), brackets, homological equation, one KAM step, norms.  One core.
import os
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import itertools, math, sys
import numpy as np
from collections import defaultdict
rng = np.random.default_rng(11)
b, n = 2, 3                                                             # two angles, three normal sites

# monomial = (k, l, al, be), tuples of integers
def add(*fs):
    r = defaultdict(complex)
    for c, f in fs:
        for m, v in f.items(): r[m] += c * v
    return {m: v for m, v in r.items() if v != 0}
def dth(f, i): return {m: 1j * m[0][i] * v for m, v in f.items() if m[0][i]}
def low(t, i): return t[:i] + (t[i] - 1,) + t[i + 1:]
def dy(f, i): return {(m[0], low(m[1], i), m[2], m[3]): m[1][i] * v for m, v in f.items() if m[1][i]}
def dz(f, x): return {(m[0], m[1], low(m[2], x), m[3]): m[2][x] * v for m, v in f.items() if m[2][x]}
def dzb(f, x): return {(m[0], m[1], m[2], low(m[3], x)): m[3][x] * v for m, v in f.items() if m[3][x]}
def mul(f, g, r=None, c=1):
    r = defaultdict(complex) if r is None else r
    for m, v in f.items():
        for q, w in g.items():
            r[tuple(tuple(a + b_ for a, b_ in zip(p1, p2)) for p1, p2 in zip(m, q))] += c * v * w
    return r
def br(f, g):
    r = defaultdict(complex)
    for i in range(b): mul(dth(f, i), dy(g, i), r); mul(dy(f, i), dth(g, i), r, -1)
    for x in range(n): mul(dz(f, x), dzb(g, x), r, -1j); mul(dzb(f, x), dz(g, x), r, 1j)
    return {m: v for m, v in r.items() if abs(v) > 1e-300}
def deg(m): return 2 * sum(m[1]) + sum(m[2]) + sum(m[3])
def ab(k): return sum(map(abs, k))
def nrm(f, s, r, w):
    t = 0.
    for m, v in f.items():
        a = abs(v) * math.exp(s * ab(m[0])) * r ** (2 * sum(m[1]))
        for x in range(n): a *= (r / w[x]) ** (m[2][x] + m[3][x])
        t += a
    return t
def Nrm(f, s, r, w):
    D = [dz(f, x) for x in range(n)] + [dzb(f, x) for x in range(n)]; W = list(w) * 2
    t = [nrm(dy(f, i), s, r, w) for i in range(b)] + [nrm(dth(f, i), s, r, w) / r ** 2 for i in range(b)]
    t += [W[x] * nrm(D[x], s, r, w) / r for x in range(2 * n)]
    t += [W[x] * W[u] * nrm(dz(D[u], x) if x < n else dzb(D[u], x - n), s, r, w) for x in range(2 * n) for u in range(2 * n)]
    return max(t)
def randP(maxdeg, kmax, size, s, r, w):
    # real, gauge invariant, real coefficients; normalized to |P| = size
    f = {}
    ks = [k for k in itertools.product(range(-kmax, kmax + 1), repeat=b) if ab(k) <= kmax]
    exps = [e for e in itertools.product(range(maxdeg + 1), repeat=b + 2 * n) if 2 * sum(e[:b]) + sum(e[b:]) <= maxdeg]
    for k in ks:
        for e in exps:
            l, al, be = e[:b], e[b:b + n], e[b + n:]
            if sum(k) != sum(al) - sum(be) or (k, l, al, be) in f: continue
            if rng.random() > .35: continue
            v = rng.normal() / math.exp(s * ab(k)) / r ** (deg((k, l, al, be)) - 2) * np.prod([w[x] ** (al[x] + be[x]) for x in range(n)])
            f[(k, l, al, be)] = f[(tuple(-a for a in k), l, be, al)] = v
    c = size / Nrm(f, s, r, w)
    return {m: c * v for m, v in f.items()}

# ---- (2.1)-(2.3), Lemma 5 (ii), (iii): the constant
z0 = (0,) * n; o2 = (0,) * b
w = [1., 2., 5.]; r = .3; s = .9
q1 = q2 = q3 = 0.
for rep in range(12):
    F, G = randP(2, 2, 1, s, r, w), randP(4, 2, 1, s, r, w)
    assert all(sum(m[0]) == sum(m[2]) - sum(m[3]) for m in br(G, F))
    for et in (.5, .1):
        assert Nrm(G, s, et * r, w) <= et ** -2 * (1 + 1e-12) and Nrm({m: v for m, v in G.items() if deg(m) >= 3}, s, et * r, w) <= et * (1 + 1e-12)
    for t in (.3, .7): assert Nrm(G, s, r, [x ** t for x in w]) <= max(Nrm(G, s, r, [1.] * n), Nrm(G, s, r, w)) * (1 + 1e-12)
    N = 1 + b + 2 * n
    for sig, kap in ((.25, .125), (.25, .02), (.1, .05), (.1, .01)):
        ta = sig - kap
        lhs = Nrm(br(G, F), s - ta - kap, (1 - ta - kap) * r, w)
        q1 = max(q1, lhs / (N / (kap * sig) * Nrm(G, s - ta, (1 - ta) * r, w) * Nrm(F, s, r, w)))
print(f'(2.2), (2.3) hold in all cases; Lemma 5 (iii): largest quotient |{{G,F}}|_(tau+kap) / (N (kap sig)^-1 |G|_tau |F|_0) = {q1:.4f}')

# ---- one KAM step
def solve(om, A, R, K):
    F = {}; nf = {}
    idx = [x for x in range(n)]
    ev = np.linalg.eigvalsh(A); dmin = 1e9
    def unit(x, c=1): return tuple(c if u == x else 0 for u in range(n))
    byk = defaultdict(dict)
    for m, v in R.items(): byk[m[0]][m] = v
    for k, T in byk.items():
        if ab(k) == 0: nf.update(T); continue
        ko = float(np.dot(k, om)); dmin = min(dmin, abs(ko), min(abs(ko + s1 * e) for s1 in (1, -1) for e in ev), min(abs(ko + s1 * e + s2 * f) for s1 in (1, -1) for s2 in (1, -1) for e in ev for f in ev))
        for m, v in T.items():
            if deg(m) == 2 * sum(m[1]): F[m] = v / (1j * ko)            # -i k.om F + R = 0
        # linear terms: -i ko g + i s1 A g + Y = 0
        for s1 in (1, -1):
            Y = np.array([T.get((k, o2, unit(x), z0) if s1 == 1 else (k, o2, z0, unit(x)), 0) for x in range(n)])
            if np.any(Y):
                g = np.linalg.solve(1j * (ko * np.eye(n) - s1 * A), Y)
                for x in range(n): F[(k, o2, unit(x), z0) if s1 == 1 else (k, o2, z0, unit(x))] = g[x]
        # quadratic terms sum B_xy a_x c_y, a, c in {z, zb}: -i ko B + i(s1 A B + s2 B A) + Y = 0
        for s1, s2 in ((1, 1), (1, -1), (-1, -1)):
            Y = np.zeros((n, n), complex)
            for x in range(n):
                for y in range(n):
                    if s1 == s2:
                        e = tuple((u == x) + (u == y) for u in range(n)); v = T.get((k, o2, e, z0) if s1 == 1 else (k, o2, z0, e), 0)
                        Y[x, y] = v if x == y else v / 2
                    else: Y[x, y] = T.get((k, o2, unit(x), unit(y)), 0)
            if np.any(Y):
                L = 1j * (ko * np.eye(n * n) - s1 * np.kron(A, np.eye(n)) - s2 * np.kron(np.eye(n), A.T))
                B = np.linalg.solve(L, Y.reshape(-1)).reshape(n, n)
                for x in range(n):
                    for y in range(n):
                        if s1 == s2:
                            e = tuple((u == x) + (u == y) for u in range(n)); m = (k, o2, e, z0) if s1 == 1 else (k, o2, z0, e)
                            F[m] = F.get(m, 0) + B[x, y]
                        else: F[(k, o2, unit(x), unit(y))] = B[x, y]
    return {m: v for m, v in F.items() if abs(v) > 0}, nf, dmin

def step(e, seed, K, sig=.25, s=1., r=.1, w=(1., 2., 4.)):
    global rng
    rng = np.random.default_rng(seed)
    om = np.array([.37, -.81]) + .1 * rng.random(2)
    A = np.diag(rng.uniform(-1, 1, n)) + .05 * (np.eye(n, k=1) + np.eye(n, k=-1)); Mm = .01 * rng.normal(size=(n, n)); A = A + (Mm + Mm.T) / np.outer(w, w)
    P = randP(4, 3, e, s, r, w)
    N0 = {}
    for i in range(b): N0[(o2, tuple(int(u == i) for u in range(b)), z0, z0)] = om[i]
    for x in range(n):
        for y in range(n): N0[(o2, o2, tuple(int(u == y) for u in range(n)), tuple(int(u == x) for u in range(n)))] = A[x, y]
    R = {m: v for m, v in P.items() if deg(m) <= 2 and ab(m[0]) <= K}
    F, nf, dm = solve(om, A, R, K)
    res = add((1, br(N0, F)), (1, R), (-1, nf))
    err = max(map(abs, res.values()), default=0) / max(map(abs, R.values()))
    # F real: conj(F[k,l,al,be]) = F[-k,l,be,al]; purely imaginary coefficients; gauge invariant
    for m, v in F.items():
        assert abs(np.conj(v) - F[(tuple(-a for a in m[0]), m[1], m[3], m[2])]) < 1e-12 * max(1, abs(v)) and abs(v.real) < 1e-12 * max(1, abs(v)) and sum(m[0]) == sum(m[2]) - sum(m[3])
    # (N0+P) o X_F^1 = sum ad^j/j!
    tot = add((1, N0), (1, P)); cur = tot
    for j in range(1, 6):
        cur = {m: v / j for m, v in br(cur, F).items()}; tot = add((1, tot), (1, cur))
        last = Nrm(cur, s - sig, r * e ** .3, w)
    Pp = add((1, tot), (-1, N0), (-1, nf)); Pp.pop((o2, o2, z0, z0), None)
    # formula: P_+ = int {(1-t)[R]+tR,F} o X^t + (P-R) o X^1, first order in F: {[R]+R,F}/2 + (P-R) + {P-R,F}
    PR = add((1, P), (-1, R)); first = add((.5, br(add((1, nf), (1, R)), F)), (1, PR), (1, br(PR, F)))
    et = e ** .3; a = Nrm(Pp, s - sig, et * r, w); dif = add((1, Pp), (-1, first)); dif.pop((o2, o2, z0, z0), None)
    im = max(abs(v.imag) for v in Pp.values()) / max(abs(v) for v in Pp.values())
    return err, dm, Nrm(F, s, r, w), a, Nrm(dif, s - sig, et * r, w), last, im
for e in (1e-6, 1e-8, 1e-10):
    for seed in (1, 2):
        err, dm, f, a, d, last, im = step(e, seed, 3)
        print(f'KAM step e={e:g} seed {seed}: residual of the homological equation {err:.1e}; smallest divisor {dm:.3f}; |F|={f:.2e} (e^0.9={e ** .9:.2e}); |P_+| at (s-sig, e^0.3 r) = {a:.2e}, e^1.25={e ** 1.25:.2e}, e^1.3={e ** 1.3:.2e}; second order in F {d:.1e}; last term {last:.0e}; imaginary part {im:.0e}')
