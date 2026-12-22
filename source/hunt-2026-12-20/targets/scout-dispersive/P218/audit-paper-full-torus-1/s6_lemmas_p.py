"""Lemmas 19, 20, 21 of v02.tex (Section 10), own script.

(1) Lemma 19 and (10.3): exact rational arithmetic, p = 1, 2, 3
(2) Lemma 20 (a), (b): random functions on random point sets, norm (starp) in one tau (all sub-tuples of points)
(3) Lemma 20 (c): exact suprema of the divided differences of t^i on [1,2]
(4) Lemma 20 (d): random sets E, functions with a p-th divided difference bounded from below
(5) Lemma 21: remainder of the first order expansion of mu_c, divided differences in tau up to the order p
"""
import itertools, math, random
from fractions import Fraction as F
import numpy as np
import mpmath as mp

random.seed(5)
rng = np.random.default_rng(5)

# ---------------------------------------------------------------- (1)
def comps(total, parts):
    if parts == 1:
        yield (total,); return
    for i in range(total + 1):
        for r in comps(total - i, parts - 1):
            yield (i,) + r

def lemma19(p, nm=3, ny=2):
    a = [[F(random.randint(-9, 9), random.randint(1, 5)) for _ in range(ny)] for _ in range(nm)]
    lam = F(random.randint(1, 5), 3)
    # full expansion of |sum a_n q_n|^{2p+2} by repeated multiplication (dict of exponents of q and qbar)
    Z = {}
    for x in range(ny):
        poly = {(0,) * (2 * nm): F(1)}
        for step in range(2 * p + 2):
            new = {}
            for e, c in poly.items():
                for n in range(nm):
                    i = n if step < p + 1 else nm + n
                    e2 = e[:i] + (e[i] + 1,) + e[i + 1:]
                    new[e2] = new.get(e2, 0) + c * a[n][x]
            poly = new
        for e, c in poly.items():
            if e[:nm] == e[nm:]:
                Z[e[:nm]] = Z.get(e[:nm], 0) + lam / (p + 1) * c
    for n in range(nm):
        for n0 in range(nm):
            i = [0] * nm; i[n0] += p; i[n] += 1
            got = Z.get(tuple(i), 0) * i[n]
            want = lam * (p + 1 - p * (n == n0)) * sum(a[n][x] ** 2 * a[n0][x] ** (2 * p) for x in range(ny))
            assert got == want
    c = [F(random.randint(-3, 3)) for _ in range(nm)]
    T = lambda n, n0: sum(a[n][x] ** 2 * a[n0][x] ** (2 * p) for x in range(ny))
    for n0 in range(nm):
        K = [sum(c[n] * a[n][x] ** 2 for n in range(nm)) for x in range(ny)]
        assert sum(c[n] * (p + 1 - p * (n == n0)) * T(n, n0) for n in range(nm)) == (p + 1) * sum(a[n0][x] ** (2 * p) * K[x] for x in range(ny)) - p * c[n0] * T(n0, n0)

for p in (1, 2, 3):
    for _ in range(4):
        lemma19(p)
print("(1) Lemma 19 and (identityp): exact for p = 1, 2, 3")

# ---------------------------------------------------------------- (2)
def dd(ts, fs):
    d = list(fs)
    out = [d[0]]
    for i in range(1, len(ts)):
        d = [(d[j + 1] - d[j]) / (ts[j + i] - ts[j]) for j in range(len(d) - 1)]
        out.append(d[0])
    return out

def norm(ts, fs, p):
    N = len(ts)
    s = 0
    for i in range(p + 1):
        s += max(abs(dd([ts[j] for j in c], [fs[j] for j in c])[i]) for c in itertools.combinations(range(N), i + 1))
    lip = max(abs(fs[i] - fs[j]) / abs(ts[i] - ts[j]) for i, j in itertools.combinations(range(N), 2))
    return max(s, max(map(abs, fs)) + lip)

wa = wb = 0
for p in (1, 2, 3, 4):
    for _ in range(60):
        N = 7
        ts = sorted(1 + rng.random(N))
        k = rng.integers(0, 3)
        def rnd():
            if k == 0: return rng.normal(size=N)
            if k == 1: return np.polyval(rng.normal(size=p + 2), np.array(ts))
            return np.exp(rng.normal() * np.array(ts)) * np.cos(5 * rng.random() * np.array(ts))
        f, g = rnd(), rnd()
        nf, ng, nfg = norm(ts, f, p), norm(ts, g, p), norm(ts, f * g, p)
        wa = max(wa, nfg / (nf * ng))
        h = np.abs(f) + 0.1 * rng.random() + 1e-3
        a = 1 / h.min()
        wb = max(wb, norm(ts, 1 / h, p) / (a * (1 + a * norm(ts, h, p)) ** p))
print(f"(2) max |FG|*/(|F|*|G|*) = {wa:.3f} (<=1), max |1/F|*/(a(1+a|F|*)^p) = {wb:.3f} (<=1)")

# ---------------------------------------------------------------- (3)
ok = True
for i in range(1, 12):
    # f[t_0..t_h] = f^(h)(xi)/h!, maximal at t = 2: binom(i,h) 2^(i-h)
    tot = sum(math.comb(i, h) * 2 ** (i - h) for h in range(i + 1))
    ok &= (tot == 3 ** i) and 2 ** i + i * 2 ** (i - 1) <= 3 ** i
print("(3) sum of the suprema for t^i equals 3^i, Lipschitz part smaller:", ok)

# ---------------------------------------------------------------- (4)
worst = 0
for p in (1, 2, 3, 4):
    for _ in range(300):
        # F = c * prod (t - z_i) + small function with |p-th derivative|/p! <= c/4
        grid = np.linspace(1, 2, 4001)
        z = 1 + rng.random(p) if rng.random() < .5 else 1.5 + 0.5 * rng.random() * np.cos((2 * np.arange(p) + 1) * np.pi / (2 * p))
        fr = 3 * rng.random()
        pert = 0.25 * np.sin(fr * grid + rng.random()) * (math.factorial(p) / max(fr, 1) ** p)
        Fv = np.prod([grid - zi for zi in z], axis=0) + pert
        c = 0.75
        delta = 10 ** rng.uniform(-6, -0.5)
        E = grid[(np.abs(Fv) <= delta) & (rng.random(grid.size) < 1.0)]
        meas = len(E) / 4000
        bound = (2 * p + 1) * ((p + 1) * delta / c) ** (1 / p) + 2 * p / 4000
        worst = max(worst, meas / bound)
print(f"(4) max measure/bound of Lemma 20(d) = {worst:.3f} (<=1)")

# ---------------------------------------------------------------- (5)
mp.mp.dps = 50
def rem(p, delta, B0, funcs, ts, c):
    n = B0.rows
    e0, U0 = mp.eigsy(B0)
    vals, vec = [], []
    for t in ts:
        b = [delta * f(t) for f in funcs]
        B = B0.copy()
        for a in range(n):
            B[a, a] += b[a]
        e, U = mp.eigsy(B)
        vals.append(e[c] - e0[c] - sum(U0[a, c] ** 2 * b[a] for a in range(n)))
        s = 1 if sum(U[a, c] * U0[a, c] for a in range(n)) > 0 else -1
        vec.append([s * U[a, c] - U0[a, c] for a in range(n)])
    r = max(abs(x) for x in dd(ts, vals))
    r1 = max(abs(x) for a in range(n) for x in dd(ts, [v[a] for v in vec]))
    return r, r1

for p in (1, 2, 3):
    n = 5
    M = rng.normal(size=(n, n)); M = (M + M.T) / 2
    B0 = mp.matrix(M.tolist())
    e0 = mp.eigsy(B0, eigvals_only=True)
    gap = min(e0[i + 1] - e0[i] for i in range(n - 1))
    fr = rng.uniform(0.5, 2, n)
    funcs = [(lambda t, w=w: mp.sin(w * t) + t ** p) for w in fr]
    ts = [mp.mpf(1) + mp.mpf(j) / (p + 1) + mp.mpf(1) / 10 for j in range(p + 1)]
    out = []
    for k in (2, 3, 4, 5):
        d = mp.mpf(10) ** (-k)
        r, r1 = rem(p, d, B0, funcs, ts, 2)
        out.append((float(r / d ** 2), float(r1 / d)))
    print(f"(5) p={p}, gap {float(gap):.2f}: max divided difference (orders 0..p) of the remainder / delta^2 = "
          + ", ".join(f"{a:.3f}" for a, _ in out) + ";  of eta-eta^0 / delta = " + ", ".join(f"{b:.3f}" for _, b in out))
