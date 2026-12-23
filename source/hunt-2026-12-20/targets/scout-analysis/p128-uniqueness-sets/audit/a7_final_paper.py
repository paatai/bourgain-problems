"""Audit check A7 (P128, final paper of 13:26 UTC, tex sha256 6ff48ad1...): the passages that are new in the paper.
Own code, one core. None of this is a part of a proof.
  A  Lemma 9 (selection with rho(V,W) = |V|+|W|+dist(V,W)), exact rational arithmetic on the circle of length 1
  B  (2.2), (2.3), (2.4), sign in Lemma 7
  C  (6.2), (6.3), (6.6)
  D  Section 8.2, Step 1: |S_k| >= 3/4 |E_k|, (8.3), (8.4), exact
  E  Section 8.3: the identity and the two bounds; Example 21
  F  Section 6.4: int_{G_2} |kappa_b - kappa_b*| <= pi^2/i
  G  Section 5.1: the constant kappa_i and the images of Y_i and T \\ Y_i
  H  symmetric Cantor sets with sum eps_j^2 < infinity are not in S_3 (observation of the audit): exact check of the two
     distance estimates and size of the bound for eps_j = 1/(j+1)
"""
import math
import random
from fractions import Fraction as Q

import numpy as np

random.seed(1222)
rng = np.random.default_rng(1222)


# ---------------------------------------------------------------- A
def gap_dist(a, b):
    """distance of two disjoint (or equal) arcs (s, L) of R/Z"""
    (s, L), (t, M) = a, b
    if a == b:
        return Q(0)
    d1 = (t - (s + L)) % 1
    d2 = (s - (t + M)) % 1
    return min(d1, d2)


def pdist(x, a):
    s, L = a
    if (x - s) % 1 <= L:
        return Q(0)
    return min((s - x) % 1, (x - s - L) % 1)


def rho2(a, b):
    return a[1] + b[1] + gap_dist(a, b)


def rho1(x, a):
    return a[1] + pdist(x, a)


def random_family(n):
    kind = random.randrange(3)
    if kind == 0:
        w = [Q(random.randrange(1, 1000)) for _ in range(n)]
    elif kind == 1:
        w = [Q(1, 2 ** random.randrange(0, 14)) for _ in range(n)]
    else:
        w = [Q(random.randrange(1, 9), 3 ** random.randrange(0, 9)) for _ in range(n)]
    tot, s, arcs = sum(w), Q(0), []
    for x in w:
        L = x / tot
        if random.random() < 0.8 and L <= Q(1, 2):
            arcs.append((s, L))
        s += L
    return arcs


def whitney(gaps, depth):
    out = []
    for s, L in gaps:
        for j in range(1, depth):
            out.append((s + L / 2 ** (j + 1), L / 2 ** (j + 1)))
            out.append((s + L - L / 2 ** j, L / 2 ** (j + 1)))
    return out


def cantor_gaps(eps, s=Q(1, 10), L=Q(7, 10)):
    parts, gaps = [(s, L)], []
    for e in eps:
        new = []
        for a, l in parts:
            h = l * (1 - e) / 2
            gaps.append((a + h, l * e))
            new += [(a, h), (a + h + l * e, h)]
        parts = new
    return gaps, [p[0] for p in parts]


statA = dict(fam=0, pts=0, S=Q(0), eleven=Q(0), ten=Q(0), ratio=Q(0))


def checkA(arcs, extra=()):
    arcs = sorted(arcs, key=lambda a: -a[1])
    sel = []
    for a in arcs:
        if sum((v[1] ** 2 / rho2(a, v) ** 2 for v in sel), Q(0)) <= 1:
            sel.append(a)
    for v in arcs:
        t = sum((w[1] ** 2 / rho2(v, w) ** 2 for w in arcs if w[1] <= v[1]), Q(0))
        assert t <= 10
        statA["ten"] = max(statA["ten"], t)
    for w in sel:
        t = sum((v[1] ** 2 / rho2(w, v) ** 2 for v in sel), Q(0))
        assert t <= 11
        statA["eleven"] = max(statA["eleven"], t)
    xs = [a[0] for a in arcs] + [a[0] + a[1] / 2 for a in arcs] + list(extra) + [Q(random.randrange(4096), 4096) for _ in range(8)]
    for x in xs:
        S = sum((v[1] ** 2 / rho1(x, v) ** 2 for v in sel), Q(0))
        T = sum((v[1] ** 2 / rho1(x, v) ** 2 for v in arcs), Q(0))
        assert S <= 44
        if S < Q(1, 8):
            assert T <= 81 * S
            statA["ratio"] = max(statA["ratio"], T / S)
        statA["S"] = max(statA["S"], S)
        statA["pts"] += 1
    statA["fam"] += 1
    for _ in range(20):
        v, w = random.choice(arcs), random.choice(arcs)
        x = random.choice(xs)
        assert rho2(v, w) <= rho1(x, v) + rho1(x, w) or v == w
        assert rho1(x, v) <= rho1(x, w) + rho2(v, w)


for _ in range(60):
    f = random_family(random.randrange(8, 40))
    if len(f) > 1:
        checkA(f)
for eps in ([Q(1, 3)] * 4, [Q(1, 20)] * 4, [Q(1, 2), Q(1, 50), Q(1, 50), Q(1, 2)]):
    g, ends = cantor_gaps(eps)
    checkA(whitney(g, 6), ends)
for m in (8, 32):
    checkA([(Q(0), Q(1, 8)), (Q(1, 8), Q(1, 8))] + [(Q(1, 4) + Q(i, 8 * m), Q(1, 8 * m)) for i in range(m)])
    L = Q(1, 64)
    checkA([(Q(0), L), (2 * L, L)] + [(L + L * Q(i, m), L * Q(1, m)) for i in range(m)], [Q(j, 32) for j in range(32)])
print("A  Lemma 9: %d families, %d points, no violation; max S = %.3f (44), max in (i) = %.3f (11), max of (3.3) = %.3f (10), max T/S where S < 1/8: %.3f (81)"
      % (statA["fam"], statA["pts"], statA["S"], statA["eleven"], statA["ten"], statA["ratio"]))

# ---------------------------------------------------------------- B
worst = [0.0, 0.0]
for _ in range(200000 // 1000):
    r = 1 - 10 ** rng.uniform(-6, -0.01, 1000)
    s = rng.uniform(1e-4, math.pi, 1000) * rng.choice([-1, 1], 1000)
    al = (1 + r * r) / (2 * r)
    q = np.sin(s) / (al - np.cos(s))
    dq = (al * np.cos(s) - 1) / (al - np.cos(s)) ** 2
    worst[0] = max(worst[0], np.max(np.abs(q) / np.maximum(np.abs(1 / np.tan(s / 2)), 1e-300)))
    worst[1] = max(worst[1], np.max(np.abs(dq) * 2 * np.sin(s / 2) ** 2))
print("B  (2.2): max |q_r|/|cot| = %.6f, max |q_r'| 2 sin^2 = %.6f (both must be <= 1)" % tuple(worst))
N = 4096
th = 2 * np.pi * np.arange(N) / N
coef = [(n, rng.normal(), rng.normal()) for n in range(1, 8)]
h = sum(a * np.cos(n * th) + b * np.sin(n * th) for n, a, b in coef) + 0.7
htil = lambda x: sum(a * np.sin(n * x) - b * np.cos(n * x) for n, a, b in coef)  # conjugate function
hh = lambda x: sum(a * np.cos(n * x) + b * np.sin(n * x) for n, a, b in coef) + 0.7
x0 = 1.2345
t = (np.arange(N) + 0.5) * 2 * np.pi / N + x0
val = np.sum((hh(t) - hh(x0)) / np.tan((x0 - t) / 2)) / N
print("   (2.3): conjugate function %.10f, integral %.10f" % (htil(x0), val))
# (2.4) and Lemma 7: Phi = iH[g], Re Phi(x) = -(1/2pi) int g kappa_x, here with g = v', v a bump away from x
bump = lambda y: np.where(np.abs(y) < 1, np.exp(-1 / np.maximum(1 - y * y, 1e-300)), 0.0)
c0, w0 = 2.5, 0.6
v = bump((th - c0) / w0)
V = np.fft.fft(v) / N
k = np.fft.fftfreq(N, 1.0 / N)
dv = 1j * k * V
# analytic function iH[v'] : H[g] = g_0 + 2 sum_{n>0} g_n z^n
val1 = (1j * (dv[0] + 2 * np.sum(dv[1:N // 2] * np.exp(1j * k[1:N // 2] * x0)))).real
val2 = np.sum(v / np.sin((x0 - th) / 2) ** 2) / N / 2
g = np.fft.ifft(dv * N).real
val3 = -np.sum(g / np.tan((x0 - th) / 2)) / N
print("   (2.4)/Lemma 5(c): Re Phi_v(x) = %.10f, (1/4pi) int v/sin^2 = %.10f, -(1/2pi) int g kappa_x = %.10f" % (val1, val2, val3))

# ---------------------------------------------------------------- C
bad, tight = 0, 0.0
for _ in range(400):
    zeta = 10 ** rng.uniform(-2.5, 0)
    d = 10 ** rng.uniform(-3, 0)
    tau = d / 2
    tt, s, n = tau, 0.0, 0
    while n < 200000 and tt > 1e-7 * tau:
        step = min(tt / 2, zeta * tt * tt / 4)
        s += step * math.log(1 / step)
        # dist estimate (6.3): at theta = b + t, t in [t_{i+1}, t_i]: dist <= step/2 <= zeta t^2
        assert step / 2 <= zeta * (tt - step) ** 2 * (1 + 1e-12)
        tt -= step
        n += 1
    rhs = d * (2 + math.log(16 / (zeta * d * d)))
    # the terms that are left out are positive, so this tests 2*(partial sum) <= rhs
    if 2 * s > rhs * (1 + 1e-9):
        bad += 1
    tight = max(tight, 2 * s / rhs)
print("C  (6.3) and (6.6): 400 random (zeta, d), violations %d, largest quotient left/right = %.4f" % (bad, tight))

# ---------------------------------------------------------------- D
def cantor_arcs(eps, gens, L0=Q(1)):
    """list of generations; generation j = list of left end points, and the length L_j"""
    lev, L = [[Q(0)]], [L0]
    for j in range(gens):
        e = eps(j + 1)
        l = L[-1] * (1 - e) / 2
        lev.append([y for a in lev[-1] for y in (a, a + L[-1] - l)])
        L.append(l)
    return lev, L


def check_step1(eps, eta, label):
    """k = 0: E_0 is one arc of length 1; eps(j) <= 1/8; eta = sum eps_j^2 (an upper bound is allowed)"""
    q = math.ceil(math.log2(1 / eta))
    assert q >= 1 and q * eta <= 1 / 64
    vt = Q(1, 16 * (q + 1))
    lev, L = cantor_arcs(eps, q)
    # S_k: remove from every arc of generation q the points that are too close to the gaps of its ancestors and to the ends
    total = Q(0)
    good = []
    for idx, a in enumerate(lev[q]):
        lo, hi = a, a + L[q]
        lo = max(lo, vt * L[0])
        hi = min(hi, L[0] - vt * L[0])
        for j in range(1, q + 1):
            anc = lev[j - 1][idx >> (q - j + 1)]
            g0, g1 = anc + L[j], anc + L[j - 1] - L[j]
            m = vt * L[j - 1]
            if a + L[q] <= g0:
                hi = min(hi, g0 - m)
            else:
                assert a >= g1
                lo = max(lo, g1 + m)
        if hi > lo:
            total += hi - lo
            good.append((idx, lo, hi))
    frac = total / L[0]
    assert frac >= Q(3, 4)
    # the points b(x)
    vt1 = vt / 24
    worst24, worst12 = None, None
    for idx, lo, hi in random.sample(good, min(60, len(good))):
        a, l = lev[q][idx], L[q]
        chain = [(a, l)]
        for i in range(1, 26):
            e = eps(q + i)
            l2 = chain[-1][1] * (1 - e) / 2
            a2 = chain[-1][0] if i % 2 == 1 else chain[-1][0] + chain[-1][1] - l2
            chain.append((a2, l2))
        b = chain[-1][0] + chain[-1][1] / 2      # error at most half the last length
        err = chain[-1][1] / 2
        for i in range(0, 20):                   # (8.4)
            Qa, Ql = chain[i]
            e = eps(q + i + 1)
            h = Ql * (1 - e) / 2
            g0, g1 = Qa + h, Qa + Ql - h
            dg = min(abs(b - g0), abs(b - g1)) - err
            de = min(b - Qa, Qa + Ql - b) - err
            assert dg >= Ql / 12 and de >= Ql / 12
            worst12 = min(x for x in (worst12, dg / Ql, de / Ql) if x is not None)
        assert min(b, 1 - b) - err >= vt1        # (8.3)
        for j in range(1, q + 1):
            anc = lev[j - 1][idx >> (q - j + 1)]
            g0, g1 = anc + L[j], anc + L[j - 1] - L[j]
            dg = min(abs(b - g0), abs(b - g1)) - err
            assert dg >= vt1 * L[j - 1]
            worst24 = min(x for x in (worst24, dg / (vt1 * L[j - 1])) if x is not None)
    print("D  Step 1, %s: q = %d, |S_k|/|E_k| = %.4f (>= 0.75), min in (8.4) = %.4f (>= 1/12 = 0.0833), min in (8.3) / vartheta_1 = %.2f (>= 1)"
          % (label, q, float(frac), float(worst12), float(worst24)))


check_step1(lambda j: Q(1, 80) if j <= 8 else Q(1, 8) if j > 10 ** 6 else Q(1, 200 * j), 8 / 6400 + sum(1 / (200 * j) ** 2 for j in range(9, 4000)), "eps = 1/80 (8 times), then 1/(200j)")
check_step1(lambda j: Q(1, 40 * (j + 1)), sum(1 / (40 * (j + 1)) ** 2 for j in range(1, 100000)), "eps_j = 1/(40(j+1))")
check_step1(lambda j: Q(1, 26) if j == 3 else Q(1, 10 ** 4), 1 / 676 + 1e-6, "one larger eps_3 = 1/26")
print("   2 sum (m - 9/16)^-2 = %.4f (<= 16)" % (2 * sum((m - 9 / 16) ** -2 for m in range(1, 200000))))

# ---------------------------------------------------------------- E
for name, eps in (("1/(j+1)", lambda j: Q(1, j + 1)), ("1/2", lambda j: Q(1, 2)), ("random", None)):
    e = [Q(random.randrange(1, 99), 100) for _ in range(40)] if eps is None else [eps(j) for j in range(1, 41)]
    P = [Q(1)]
    for x in e:
        P.append(P[-1] * (1 - x))
    n = 40
    assert sum((j - 1) * (P[j - 1] - P[j]) for j in range(1, n + 1)) == sum(P[j] - P[n] for j in range(1, n))
    second = sum(float(P[j - 1] - P[j]) * math.log(1 / P[j - 1]) for j in range(1, n + 1))
    third = sum(float(P[j - 1] - P[j]) * math.log(1 / e[j - 1]) for j in range(2, n + 1))
    bound3 = sum(j * float(P[j - 1] - P[j]) * math.log(2) + j * 2.0 ** -j * math.log(2) for j in range(2, n + 1))
    assert second <= 1 and third <= bound3
print("E  8.3: identity exact, second part <= 1, third part below its bound")
logP, tail = 0.0, None
J = 2 ** 20
ej = 1 / (2 * np.arange(2, J + 2) * np.log(np.arange(2, J + 2)))
cum = np.cumsum(np.log1p(-ej))
tails = np.cumsum((ej ** 2)[::-1])[::-1]
rest = 1 / (4 * (J + 1) * math.log(J + 1) ** 2)
out = []
for p in (4, 8, 12, 16, 19):
    kk = 2 ** p
    out.append("%.2f" % (math.exp(cum[kk - 1]) * math.log(1 / (tails[kk] + rest))))
print("   Example 21: P_k log(1/eta_k) for k = 2^4, 2^8, 2^12, 2^16, 2^19: " + ", ".join(out))

# ---------------------------------------------------------------- F
mx = 0.0
for i in (1, 2, 5, 20, 100):
    for bs in (0.9, 0.2, 0.01):
        d = bs / (8 * i)
        b = bs + d
        th = np.concatenate([b + i * d + np.geomspace(1e-9, 2 * np.pi - (b + i * d) - 1e-12 + (bs - i * d), 400001)])
        f = np.abs(1 / np.tan((b - th) / 2) - 1 / np.tan((bs - th) / 2))
        val = np.sum((f[1:] + f[:-1]) / 2 * np.diff(th))
        mx = max(mx, val * i / math.pi ** 2)
print("F  6.4: largest int_{G_2}|kappa_b-kappa_b*| / (pi^2/i) = %.4f (<= 1)" % mx)

# ---------------------------------------------------------------- G
ok = True
for _ in range(200):
    a, L = rng.uniform(0, 2 * np.pi), rng.uniform(0.01, 3)
    sg = rng.choice([-1, 1])
    ast = a + sg * L
    vk = np.exp(-1j * (a - ast) / 2)
    m = lambda z: vk * (z - np.exp(1j * a)) / (z - np.exp(1j * ast))
    inside = np.exp(1j * (a + sg * L * rng.uniform(0.01, 0.99, 50)))
    outside = np.exp(1j * (a - sg * (2 * np.pi - L) * rng.uniform(0.01, 0.99, 50)))
    A, B = m(inside), m(outside)
    ok &= bool(np.all(np.abs(A.imag) < 1e-6 * np.abs(A)) and np.all(np.abs(B.imag) < 1e-6 * np.abs(B)) and np.all(A.real < 0) and np.all(B.real > 0))
print("G  5.1: m_i(Y_i) < 0 < m_i(T minus Y_i) with varkappa_i = exp(-i(a_i-a_i*)/2):", ok)

# ---------------------------------------------------------------- H
def two_points(eps, k, N, extra=24):
    """arc of generation k = [0,1]; letters of b: LRLR..., of b*: 2N letters as b, then RLRL...; returns chains"""
    res = []
    for flip in (False, True):
        chain = [(Q(0), Q(1))]
        for i in range(1, 2 * N + extra + 1):
            left = (i % 2 == 1)
            if flip and i > 2 * N:
                left = not left
            e = eps(k + i)
            l = chain[-1][1] * (1 - e) / 2
            chain.append((chain[-1][0] if left else chain[-1][0] + chain[-1][1] - l, l))
        res.append(chain)
    return res


mn = [Q(1), Q(1)]
for trial in range(300):
    tab = [Q(random.randrange(1, 126), 1000) if random.random() < 0.7 else Q(1, 8) for _ in range(80)]
    for chain in two_points(lambda j: tab[j], 0, random.randrange(1, 9)):
        b = chain[-1][0] + chain[-1][1] / 2
        err = chain[-1][1] / 2
        assert min(b, 1 - b) - err >= Q(1, 24)
        mn[1] = min(mn[1], min(b, 1 - b) - err)
        for i in range(len(chain) - 6):
            Qa, Ql = chain[i]
            h = Ql * (1 - tab[i + 1]) / 2
            dg = min(abs(b - Qa - h), abs(b - Qa - Ql + h)) - err
            assert dg >= Ql / 24
            mn[0] = min(mn[0], dg / Ql)
print("H  distances of b, b* from the gaps l_j: min / L_{j-1} = %.5f, from the end points of I: min / L_k = %.5f (>= 1/24 = 0.04167; limit value (7/16)^3/2 = 0.04187)"
      % (float(mn[0]), float(mn[1])))


def bound(k, N, gens, L0=1.0):
    """(1/2pi) int_{T minus E_k} |kappa_b - kappa_b*| + (1/4pi)(M^k(b) + M^k(b*)), eps_j = 1/(j+1); arc of generation k in the middle"""
    ep = lambda j: 1.0 / (j + 1)
    # all left end points of generation k + gens inside E_k would be too many: only the arc I of generation k is resolved,
    # the other arcs of generation k are treated in the same way with fewer generations
    L = [L0]
    for j in range(1, k + gens + 1):
        L.append(L[-1] * (1 - ep(j)) / 2)
    left = np.array([0.0])
    gaps = []
    for j in range(1, k + 1):
        gaps.append((left + L[j], L[j - 1] * ep(j)))
        left = np.concatenate([left, left + L[j - 1] - L[j]])
    big = [(g, ln) for g, ln in gaps]
    I0 = np.sort(left)[2 ** k // 3]
    pts = []
    for flip in (False, True):
        a = I0
        for i in range(1, gens + 1):
            lf = (i % 2 == 1)
            if flip and i > 2 * N:
                lf = not lf
            if not lf:
                a += L[k + i - 1] - L[k + i]
        pts.append(a + L[k + gens] / 2)
    b, bs = pts
    # outside part
    out = 0.0
    segs = [(g, g + ln) for gg, ln in big for g in gg] + [(L0, 2 * math.pi)]
    for lo, hi in segs:
        F = lambda x: abs(math.log(abs(math.sin((b - x) / 2) / math.sin((bs - x) / 2))))
        # kappa_b - kappa_b* has constant sign outside [b, b*]
        f1 = math.log(abs(math.sin((b - hi) / 2) / math.sin((bs - hi) / 2)))
        f0 = math.log(abs(math.sin((b - lo) / 2) / math.sin((bs - lo) / 2)))
        out += 2 * abs(f1 - f0)
    # inside part
    M = 0.0
    lev = left.copy()
    for i in range(1, gens + 1):
        j = k + i
        g0 = lev + L[j]
        ln = L[j - 1] * ep(j)
        for x in pts:
            near = np.maximum(np.maximum(g0 - x, x - g0 - ln), 1e-300)
            far = near + ln
            # dist <= half the length, sin^2 >= at the nearest point: upper bound (|l|^2/4)/sin^2(near/2)
            M += np.sum((ln * ln / 4) / np.sin(near / 2) ** 2)
        lev = np.concatenate([lev, lev + L[j - 1] - L[j]])
    # the generations that are left out: at most (144 + 4) * 4 * 1.1 sum eps^2 for both points together (rough), reported separately
    rest = 2 * (144 + 4) * 1.1 * sum(ep(j) ** 2 for j in range(k + gens + 1, 10 ** 6))
    return out / (2 * math.pi), M / (4 * math.pi), rest / (4 * math.pi)


for k, N in ((8, 3), (10, 4), (12, 4), (14, 5)):
    a, m, r = bound(k, N, 20 - k if k > 8 else 13)
    print("   eps_j = 1/(j+1), k = %2d, N = %d: far part %.4f, near part %.4f (+ at most %.3f for the generations left out)" % (k, N, a, m, r))
