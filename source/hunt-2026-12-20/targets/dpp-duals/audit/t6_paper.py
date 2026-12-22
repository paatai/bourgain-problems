#!/usr/bin/env python3
"""Tests of the six shortened steps of papers/p014-dunford-pettis-property-duals.tex
(version with SHA-256 62299dc7...756433).  Independent code of the referee; it imports
nothing from the constructor or from the author of the paper.

  A  Lemma 4 (2-estimate)                         D  Section 7, one full induction step
  B  Lemma 5 and Proposition 6 (random leaves)    E  Lemma 12 (counting), Lemma 11 (9/16)
  C  Lemma 7, (4.4), Lemma 8                      F  Section 7 with the true weights and m = 46
                                                  G  reading of the abstract (level l from the root)
"""
import itertools, math, os, sys
from fractions import Fraction as Fr
import numpy as np

SEED = int(os.environ.get("SEED", "20261222"))
rng = np.random.default_rng(SEED)
FAILS = []


def check(name, ok, info=""):
    print(("  ok    " if ok else "  FAIL  ") + name + (("   " + info) if info else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------- trees
def eta(l, c=0.25):
    return c / l


def V_levels(f, L, c=0.25):
    """list V[0..L]; V[m] = array of V_s(f) over the words s of length m"""
    V = [None] * (L + 1)
    V[L] = np.abs(np.asarray(f, float))
    for l in range(L, 0, -1):
        a, b = V[l][0::2], V[l][1::2]
        V[l - 1] = 0.5 * (a + b) + 0.5 * eta(l, c) * np.abs(a - b)
    return V


def norm(f, L, c=0.25):
    return V_levels(f, L, c)[0][0]


def delta(m, c=0.25):
    """2 (sum_{l>m} eta_l^2)^(1/2) for eta_l = c/l"""
    return 2 * c * math.sqrt(math.pi ** 2 / 6 - sum(1.0 / l ** 2 for l in range(1, m + 1)))


def optimal_weights(f, L, c=0.25):
    """conditional weights Q([s0])/Q([s]) of an optimal measure; ties are broken at random"""
    V = V_levels(f, L, c)
    q = []
    for l in range(1, L + 1):
        a, b = V[l][0::2], V[l][1::2]
        sg = np.sign(a - b)
        tie = np.abs(a - b) <= 1e-15 * (a + b)
        sg = np.where(tie, rng.uniform(-1, 1, a.shape), sg)
        q.append(0.5 * (1 + eta(l, c) * sg))
    return q


def cond(u, q, L, m):
    """E_Q[u | s] for all |s| = m"""
    x = np.asarray(u, float)
    for l in range(L, m, -1):
        w = q[l - 1]
        x = w * x[0::2] + (1 - w) * x[1::2]
    return x


def rand_nonneg(L):
    """different kinds of nonnegative functions, some of them very uneven"""
    k = rng.integers(6)
    n = 2 ** L
    if k == 0:
        return rng.random(n)
    if k == 1:
        return np.exp(3 * rng.standard_normal(n))
    if k == 2:
        f = np.zeros(n)
        f[rng.integers(n, size=max(1, n // 8))] = rng.random(max(1, n // 8))
        return f + 0.0
    if k == 3:                                   # multiplicative cascade
        f = np.ones(1)
        for _ in range(L):
            f = np.repeat(f, 2) * rng.choice([0.05, 0.5, 1, 2], 2 * len(f))
        return f
    if k == 4:                                   # depends only on a few letters
        t = np.arange(n)
        f = np.ones(n)
        for _ in range(2):
            b = rng.integers(L)
            f = f * np.where((t >> b) & 1, rng.random(), 1.0)
        return f
    f = np.zeros(n)                              # comb along a random branch
    t = rng.integers(n)
    for l in range(L):
        f[t ^ (1 << l)] = rng.random() * 2.0 ** (-l)
    return f + 1e-12


# ================================================================= A
def part_A():
    print("A. Lemma 4 (lower 2-estimate)")
    worst = min(
        ((1 + x) + e * (1 - x)) ** 2 / ((1 + e) ** 2 * (1 + x * x))
        for e in [Fr(i, 400) for i in range(0, 101)] for x in [Fr(j, 200) for j in range(0, 201)])
    check("one step, exact grid: F_eta(1,x)^2 >= (1+eta)^2(1+x^2)/4", worst >= 1, f"min ratio {float(worst):.6f}")

    bad = 0
    top = Fr(0)
    for _ in range(1500):
        L = int(rng.integers(1, 7))
        kind = rng.integers(3)
        if kind == 0:
            f = [Fr(int(v)) for v in rng.integers(-9, 10, 2 ** L)]
        elif kind == 1:
            f = [Fr(int(v)) * (rng.random() < 0.3) for v in rng.integers(-9, 10, 2 ** L)]
        else:
            f = [Fr(int(rng.choice([1, 10, 1000, 10 ** 5]))) for _ in range(2 ** L)]
        if not any(f):
            continue
        V, tau = [abs(v) for v in f], Fr(1)
        for l in range(L, 0, -1):
            e = Fr(1, 4 * l)
            V = [(V[2 * i] + V[2 * i + 1]) / 2 + e * abs(V[2 * i] - V[2 * i + 1]) / 2 for i in range(len(V) // 2)]
            tau *= (1 + e) / 2
        r = tau ** 2 * sum(v * v for v in f) / V[0] ** 2
        top = max(top, r)
        bad += r > 1
    check("sum_t w_t(f)^2 <= ||f||^2, exact, 1500 functions, L <= 6", bad == 0, f"max ratio {float(top):.6f} (1 for a single leaf)")

    # dual norm by its own recursion: V*_s = max(V*_{s0}+V*_{s1}, 2/(1+eta) max(V*_{s0},V*_{s1}))
    def dual(phi, L):
        x = np.abs(np.asarray(phi, float))
        for l in range(L, 0, -1):
            a, b = x[0::2], x[1::2]
            x = np.maximum(a + b, 2 / (1 + eta(l)) * np.maximum(a, b))
        return x[0]

    from scipy.optimize import linprog
    err = 0.0
    for _ in range(60):                          # recursion against a linear program
        L = int(rng.integers(1, 4))
        n = 2 ** L
        phi = rng.random(n) * rng.choice([0.05, 1, 3], n)
        # max phi.f  subject to  E_Q f <= 1 for all extreme admissible Q, f >= 0
        rows = []
        for sg in itertools.product([-1, 1], repeat=n - 1):
            w = np.ones(1)
            p = 0
            for l in range(1, L + 1):
                s = np.array(sg[p:p + 2 ** (l - 1)])
                p += 2 ** (l - 1)
                w = np.stack([w * 0.5 * (1 + eta(l) * s), w * 0.5 * (1 - eta(l) * s)], 1).ravel()
            rows.append(w)
        res = linprog(-phi, A_ub=np.array(rows), b_ub=np.ones(len(rows)), bounds=[(0, None)] * n, method="highs")
        err = max(err, abs(-res.fun - dual(phi, L)))
    check("dual norm: recursion = linear program (L <= 3)", err < 1e-9, f"max error {err:.1e}")
    top = 0.0
    for _ in range(4000):
        L = int(rng.integers(1, 13))
        tau = np.prod([0.5 * (1 + eta(l)) for l in range(1, L + 1)])
        b = rng.standard_normal(2 ** L) * (rng.random(2 ** L) < rng.choice([1.0, 0.3, 0.02]))
        if not b.any():
            continue
        top = max(top, dual(tau * b, L) / np.linalg.norm(b))
    check("||sum b_t w_t|| <= |b|_2, 4000 vectors, L <= 12", top <= 1 + 1e-12, f"max ratio {top:.6f}")
    e = 0.25
    check("dual one-step proof: (1+eta)^2 <= 2, so (x+y)^2 <= (2/(1+eta))^2 (x^2+y^2)", (1 + e) ** 2 <= 2)


# ================================================================= B
def Pi(m):
    return math.prod(1 + eta(l) for l in range(1, m + 1))


def part_B():
    print("B. Lemma 5 and Proposition 6")
    low = Fr(1)
    for N in range(1, 61):
        p = Fr(1)
        for i in range(N):
            p *= 1 - Fr(i, 4 ** N)
        low = min(low, p)
        assert p >= 1 - Fr(N * N, 4 ** N) >= Fr(1, 2)
    check("P(t_1..t_N pairwise different in T_2N) >= 1-N^2 4^-N >= 1/2, N <= 60, exact", low >= Fr(1, 2), f"min P = {float(low):.4f}")

    def exact_mean(n, L):
        """E || (1/n) sum y_{t_i} ||_L by summation over all count vectors"""
        tau = math.prod(0.5 * (1 + eta(l)) for l in range(1, L + 1))
        N = 2 ** L
        tot = 0.0
        for cuts in itertools.combinations(range(n + N - 1), N - 1):
            c = np.diff((-1,) + cuts + (n + N - 1,)) - 1
            p = math.factorial(n)
            for v in c:
                p //= math.factorial(int(v))
            tot += p / N ** n * norm(c, L) / (n * tau)
        return tot

    worst = 0.0
    for n, L in [(1, 1), (4, 1), (4, 2), (9, 2), (16, 2), (25, 2), (5, 3), (8, 3)]:
        ex = exact_mean(n, L)
        for m in range(1, L + 1):
            worst = max(worst, ex * Pi(m) / (1 + 2 ** m / math.sqrt(n)))
    check("E||(1/n) sum y_{t_i}|| <= (1+2^m n^(-1/2))/Pi_m, exact, all m <= L", worst <= 1, f"max ratio {worst:.4f}")

    worst = 0.0
    for L, n in [(6, 4 ** 3), (8, 4 ** 4), (10, 4 ** 5), (12, 4 ** 6), (14, 4 ** 7), (16, 4 ** 8)]:
        tau = math.prod(0.5 * (1 + eta(l)) for l in range(1, L + 1))
        v = np.mean([norm(np.bincount(rng.integers(2 ** L, size=n), minlength=2 ** L), L) / (n * tau) for _ in range(40)])
        for m in range(1, L + 1):
            worst = max(worst, v * Pi(m) / (1 + 2 ** m / math.sqrt(n)))
        print(f"        L={L:2d} n=4^{int(round(math.log(n, 4)))}: mean norm {v:.4f}, bound at the best m {min((1 + 2 ** m / math.sqrt(n)) / Pi(m) for m in range(1, L + 1)):.4f}")
    check("the same by simulation, L <= 16, n <= 4^8", worst <= 1.0, f"max ratio {worst:.4f}")

    # conditional average over pairwise different tuples, exact for N = 2, 3
    ok, info = True, []
    for N in (2, 3):
        L = 2 * N
        tau = math.prod(0.5 * (1 + eta(l)) for l in range(1, L + 1))
        su, sa, ku = 0.0, 0.0, 0
        for t in itertools.product(range(2 ** L), repeat=N):
            f = np.zeros(2 ** L)
            for x in t:
                f[x] += 1
            v = norm(f, L) / (N * tau)
            sa += v
            if len(set(t)) == N:
                su += v
                ku += 1
        eo, ea = su / ku, sa / 2 ** (L * N)
        ok &= eo <= 2 * ea
        info.append(f"N={N}: {eo:.4f} <= 2*{ea:.4f}")
    check("(3.2): average over Omega_N <= 2 * average over independent leaves", ok, "; ".join(info))
    m = 1
    while Pi(m) <= 4:
        m += 1
    print(f"        (4/Pi_m < 1 only for m >= {m}, that is n >= 4^{m}: the statement is asymptotic, as it should be)")


# ================================================================= C
def Phi(a, b, d):
    s = a + b
    return s - d * np.where(s > 0, a * b / np.where(s > 0, s, 1), 0)


def F(a, b, e):
    return 0.5 * (a + b) + 0.5 * e * np.abs(a - b)


def part_C():
    print("C. Lemma 7, (4.4), Lemma 8")
    bad = 0
    for _ in range(3000):                        # exact identities of the proof
        e = Fr(int(rng.integers(1, 26)), 100)
        d = Fr(int(rng.integers(1, 101)), 100)
        a = [Fr(int(v)) for v in rng.integers(0, 12, 2)]
        b = [Fr(int(v)) for v in rng.integers(0, 12, 2)]
        if rng.random() < 0.2:
            a[0] = b[0] = Fr(0)
        if not any(a + b):
            continue
        ph = lambda x, y: x + y - (d * x * y / (x + y) if x + y else 0)
        lo, hi = (1 - e) / 2, (1 + e) / 2
        p0 = hi if a[0] >= a[1] else lo
        q0 = hi if b[0] >= b[1] else lo
        p, q = (p0, 1 - p0), (q0, 1 - q0)
        aa, bb = p[0] * a[0] + p[1] * a[1], q[0] * b[0] + q[1] * b[1]
        FF = lambda x, y: (x + y) / 2 + e * abs(x - y) / 2
        A = aa + bb
        lam = aa / A
        Ai = [a[i] + b[i] for i in (0, 1)]
        li = [a[i] / Ai[i] if Ai[i] else lam for i in (0, 1)]
        r = [lam * p[i] + (1 - lam) * q[i] for i in (0, 1)]
        ca, cb = 1 - d * (1 - lam) ** 2, 1 - d * lam ** 2
        Da, Db = aa - sum(r[i] * a[i] for i in (0, 1)), bb - sum(r[i] * b[i] for i in (0, 1))
        quad = sum(r[i] * Ai[i] * (li[i] - lam) ** 2 for i in (0, 1))
        lin = sum(r[i] * Ai[i] * abs(li[i] - lam) for i in (0, 1))
        good = (aa == FF(*a) and bb == FF(*b)
                and all(ph(a[i], b[i]) == ca * a[i] + cb * b[i] + d * Ai[i] * (li[i] - lam) ** 2 for i in (0, 1))
                and ph(aa, bb) == ca * aa + cb * bb
                and all(lo <= x <= hi for x in r) and sum(r) == 1 and Da >= 0 and Db >= 0
                and Da == (1 - lam) * sum((p[i] - q[i]) * a[i] for i in (0, 1))
                and Db == lam * sum((q[i] - p[i]) * b[i] for i in (0, 1))
                and Da + Db == sum((p[i] - q[i]) * Ai[i] * (li[i] - lam) for i in (0, 1))
                and Da + Db <= Fr(8, 3) * e * lin
                and FF(ph(a[0], b[0]), ph(a[1], b[1])) >= sum(r[i] * ph(a[i], b[i]) for i in (0, 1))
                and sum(r[i] * ph(a[i], b[i]) for i in (0, 1)) >= ph(aa, bb) - (Da + Db) + d * quad
                and sum(r[i] * Ai[i] for i in (0, 1)) <= A <= Fr(4, 3) * ph(aa, bb)
                and FF(ph(a[0], b[0]), ph(a[1], b[1])) >= (1 - Fr(64, 27) * e * e / d) * ph(aa, bb))
        bad += not good
    check("identity (4.3) and every line of the proof of (4.2), exact, 3000 points", bad == 0)

    # worst constant in (4.2): sup (1 - LHS/Phi(a,b)) delta/eta^2 over the 3-dimensional parameter set
    from scipy.optimize import minimize
    best = (0, None)
    for e in (0.25, 0.2, 0.125, 0.08, 0.05, 0.02, 0.005):
        for d in sorted({min(1.0, x) for x in (2 * e, 3 * e, 5 * e, 0.25, 0.5, 0.64, 0.8, 1.0, 3.2 * e * e)}):
            x = rng.random((60000, 4)) ** rng.choice([1, 3, 8], (60000, 1))
            k = rng.integers(4, size=60000)
            x[np.arange(60000), k] *= rng.random(60000) < 0.7
            f = lambda x: (1 - F(Phi(x[..., 0], x[..., 2], d), Phi(x[..., 1], x[..., 3], d), e)
                           / Phi(F(x[..., 0], x[..., 1], e), F(x[..., 2], x[..., 3], e), d)) * d / e ** 2
            v = f(x)
            for j in np.argsort(-v)[:6]:
                res = minimize(lambda z: -float(f(np.abs(z))), x[j], method="Nelder-Mead",
                               options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
                if -res.fun > best[0]:
                    best = (-res.fun, (e, round(d, 5), np.round(np.abs(res.x) / np.abs(res.x).sum(), 4)))
    check("(4.2): worst constant found is below 64/27 = 2.370 < 3", best[0] <= 64 / 27, f"found {best[0]:.4f} at (eta, delta, (a0,a1,b0,b1)) = {best[1]}")

    check("delta_0 = pi/sqrt(24) < 1", abs(delta(0) - math.pi / math.sqrt(24)) < 1e-12, f"{delta(0):.5f}")

    # adversarial search for the loss in Lemma 7, all m at once
    L = 9
    worst = {}
    def ratio(f, g, m):
        a, b, s = V_levels(f, L), V_levels(g, L), V_levels(f + g, L)
        t = a[m] + b[m]
        ok = t > 0
        return np.max(1 - s[m][ok] / t[ok])
    for m in range(0, L):
        top = 0.0
        for _ in range(12):
            f, g = rand_nonneg(L)[: 2 ** L], rand_nonneg(L)[: 2 ** L]
            # work in one subtree [s] only and climb
            sz = 2 ** (L - m)
            f, g = f[:sz] / f[:sz].max().clip(1e-30), g[:sz] / g[:sz].max().clip(1e-30)
            def loss(f, g):
                a, b, s = np.abs(f), np.abs(g), np.abs(f + g)
                for l in range(L, m, -1):
                    a, b, s = (F(x[0::2], x[1::2], eta(l)) for x in (a, b, s))
                return 1 - s[0] / (a[0] + b[0])
            cur = loss(f, g)
            step = 1.0
            for it in range(1500):
                w = rng.integers(3)
                f2, g2 = f.copy(), g.copy()
                lev = rng.integers(0, L - m + 1)
                blk = 2 ** lev
                i = rng.integers(sz // blk) * blk
                fac = math.exp(step * rng.standard_normal())
                if w == 0:
                    f2[i:i + blk] *= fac
                elif w == 1:
                    g2[i:i + blk] *= fac
                else:
                    f2[i:i + blk] *= fac
                    g2[i:i + blk] /= fac
                new = loss(f2, g2)
                if new >= cur:
                    f, g, cur = f2, g2, new
            top = max(top, cur)
        worst[m] = top
    ok = all(worst[m] <= delta(m) for m in worst)
    check("Lemma 7, adversarial climbing, L = 9", ok, "loss/delta_m: " + " ".join(f"{m}:{worst[m]:.3f}/{delta(m):.3f}" for m in worst))

    # intermediate inequality with the product and with Phi, on random trees, all nodes
    low, low2 = np.inf, np.inf
    for _ in range(3000):
        L = int(rng.integers(1, 11))
        f, g = rand_nonneg(L), rand_nonneg(L)
        a, b, s = V_levels(f, L), V_levels(g, L), V_levels(f + g, L)
        m = int(rng.integers(0, L + 1))
        d = delta(m)
        P = math.prod(1 - 3 * eta(l) ** 2 / d for l in range(m + 1, L + 1))
        rhs = P * Phi(a[m], b[m], d)
        ok = rhs > 0
        low = min(low, np.min(s[m][ok] / rhs[ok])) if ok.any() else low
        low2 = min(low2, np.min(s[m][ok] / ((1 - d) * (a[m] + b[m])[ok]))) if ok.any() else low2
        assert P * (1 - d / 4) >= 1 - d - 1e-15
    check("V_s(f+g) >= prod(1-3eta_l^2/delta) Phi(V_s f, V_s g), 3000 trees, all nodes", low >= 1 - 1e-12, f"min ratio {low:.5f}; for (1-delta_m): {low2:.5f}")

    low = np.inf                                 # (4.4)
    for _ in range(3000):
        L = int(rng.integers(1, 11))
        m = int(rng.integers(0, L + 1))
        k = int(rng.integers(1, 9))
        lab = rng.integers(k, size=2 ** L)
        if rng.random() < 0.5:                   # alternating labels, the worst case for additivity
            lab = np.arange(2 ** L) % k
        f = rand_nonneg(L)
        tot = V_levels(f, L)[m]
        parts = sum(V_levels(f * (lab == i), L)[m] for i in range(k))
        ok = parts > 0
        if ok.any():
            low = min(low, np.min(tot[ok] / ((1 - delta(m)) ** k * parts[ok])))
    check("(4.4) for partitions into k <= 8 pieces, 3000 trees", low >= 1 - 1e-12, f"min ratio {low:.5f}")

    top, cnt = 0.0, 0                            # Lemma 8
    rec = {}
    for _ in range(6000):
        L = int(rng.integers(1, 11))
        m = int(rng.integers(0, L))
        th = rand_nonneg(L) * (rng.random(2 ** L) < rng.choice([1.0, 0.5]))
        q = optimal_weights(th, L)
        f = np.sign(rng.standard_normal(2 ** L)) if rng.random() < 0.5 else rng.uniform(-1, 1, 2 ** L)
        if rng.random() < 0.3:
            f = np.where(np.arange(2 ** L) & (1 << int(rng.integers(L))), 1.0, -1.0)
        base = cond(th, q, L, m)
        for _ in range(60):                      # make the conditional mean of theta f equal to 0, keep |f| <= 1
            mean = np.where(base > 0, cond(th * f, q, L, m) / np.where(base > 0, base, 1), 0)
            M = np.repeat(mean, 2 ** (L - m))
            f = np.where(M > 0, f - M * (1 + f) / (1 + np.abs(M)), f - M * (1 - f) / (1 + np.abs(M)))
        assert np.max(np.abs(f)) <= 1 + 1e-12 and np.max(np.abs(cond(th * f, q, L, m))) < 1e-9 * max(1, th.max())
        V0, V1 = V_levels(th, L)[m], V_levels(th * (1 + f), L)[m]
        ok = V0 > 0
        if ok.any():
            r = np.max(V1[ok] / V0[ok]) / ((1 + delta(m)) / (1 - delta(m)))
            rec[m] = max(rec.get(m, 0), np.max(V1[ok] / V0[ok]))
            top = max(top, r)
            cnt += 1
    check("Lemma 8, 6000 trees", top <= 1 + 1e-9, f"{cnt} cases, max of V_s(theta(1+f))/V_s(theta) for m=0..3: " +
          " ".join(f"{rec[m]:.3f}<={(1 + delta(m)) / (1 - delta(m)):.3f}" for m in range(4)))

    # Lemma 8 by climbing: L = 8, node s = root (m = 0), ties of Q broken at random
    L, top, uni = 8, 0.0, 0.0
    def centred(th, f):
        q = optimal_weights(th, L)
        base = cond(th, q, L, 0)[0]
        for _ in range(12):
            M = cond(th * f, q, L, 0)[0] / base
            f = f - M * ((1 + f) if M > 0 else (1 - f)) / (1 + abs(M))
        return f, norm(th * (1 + f), L) / norm(th, L), abs(cond(th * f, q, L, 0)[0]) / base
    for run in range(10):
        th = rand_nonneg(L) + 1e-9 if run % 2 else np.ones(2 ** L)
        f, cur, _ = centred(th, np.sign(rng.standard_normal(2 ** L)))
        for it in range(2500):
            blk = 2 ** int(rng.integers(0, L + 1))
            i = int(rng.integers(2 ** L // blk)) * blk
            th2, f2 = th.copy(), f.copy()
            if run % 2 and rng.random() < 0.5:
                th2[i:i + blk] *= math.exp(rng.standard_normal())
            else:
                f2[i:i + blk] = np.clip(f2[i:i + blk] + rng.standard_normal(), -1, 1)
            f2, new, z = centred(th2, f2)
            if new >= cur and z < 1e-9:
                th, f, cur = th2, f2, new
        top = max(top, cur)
        if run % 2 == 0:
            uni = max(uni, cur)
    lim = (1 + delta(0)) / (1 - delta(0))
    check("Lemma 8 by climbing, L = 8, m = 0", top <= lim, f"max growth {top:.3f} (theta = 1: {uni:.3f}), allowed {lim:.3f}")


# ================================================================= D
def one_step(n, m, theta, xi, F_part, f_old, eps, C, c, dj, eps_signs):
    """the construction of Section 7 for one n; returns new functions and the quantities to test"""
    mn = min(m, n)
    N = 2 ** n
    s_of = np.arange(N) >> (n - mn)
    keys = F_part.astype(np.int64) * 2 ** mn + s_of
    uniq, G = np.unique(keys, return_inverse=True)
    lz = np.where(np.abs(xi) <= theta, xi, 0) / theta
    g = np.sign(lz) * np.floor(np.abs(lz) * C / eps + 1e-12) * eps / C
    dlt = delta(m, c)
    out = dict(count=len(uniq), err=[])
    Kxi, Kg, avg = np.zeros(N), np.zeros(N), np.zeros(N)
    sumV = np.zeros(2 ** mn)
    zero = 0.0
    ell = []
    for k in range(len(uniq)):
        I = G == k
        s = s_of[np.argmax(I)]
        thI = theta * I
        q = optimal_weights(thI, n, c)
        v = V_levels(thI, n, c)[mn][s]
        ell_xi = cond(xi * I, q, n, mn)[s] / v
        ell_g = cond(g * theta * I, q, n, mn)[s] / v
        one = cond(theta * I, q, n, mn)[s] / v
        assert abs(one - 1) < 1e-9
        assert abs(ell_xi) * v <= V_levels(xi * I, n, c)[mn][s] * (1 + 1e-9) + 1e-15
        assert abs(ell_g) <= 1 + 1e-12
        assert norm(thI / v, n, c) <= 1 + 1e-9
        Kxi += ell_xi * thI
        Kg += ell_g * thI
        avg += ell_g * I
        ell.append((I, q, s, v))
    f = 0.5 * (g - avg)
    for I, q, s, v in ell:
        zero = max(zero, abs(cond(theta * I * f, q, n, mn)[s]) / v)
    out["zero"] = zero
    out["absf"] = np.max(np.abs(f))
    # number of pieces in one [s]
    out["per_s"] = max(np.bincount([s for _, _, s, _ in ell]))
    # K bound
    Vx, VK = V_levels(xi, n, c)[mn], V_levels(Kxi, n, c)[mn]
    ok = Vx > 1e-300
    out["K"] = np.max(VK[ok] / Vx[ok]) if ok.any() else 0
    # (a)
    R = theta.copy()
    for e_, fo in zip(eps_signs, f_old):
        R = R * (1 + e_ * fo)
    worst = 0.0
    for e_ in (1, -1):
        A, B = V_levels(R * (1 + e_ * f), n, c)[mn], V_levels(R, n, c)[mn]
        ok = B > 1e-300
        worst = max(worst, np.max(A[ok] / B[ok]))
        assert np.all(A[~ok] < 1e-290)
    out["a"] = worst
    # identity in (b)
    u = xi - g * theta
    Ku = Kxi - Kg
    out["ident"] = np.max(np.abs(2 * f * theta - ((xi - Kxi) - (u - Ku))))
    # new partition
    vals, gi = np.unique(np.round(g * C / eps).astype(np.int64), return_inverse=True)
    new = np.unique(G * len(vals) + gi, return_inverse=True)[1]
    out["values"] = len(vals)
    out["newcount"] = len(np.unique(new))
    return f, new, out


def part_D():
    print("D. Section 7: the whole induction step on explicit trees")
    # (i) true weights 1/(4l), small m: test the inequalities with the constants (1+d)/(1-d) (1-d)^(-d_j)
    # (ii) weights c/l with small c: then (7.3) really holds and the paper's constants are tested literally
    for label, c, trials in (("weights 1/(4l)", 0.25, 60), ("weights 1/(400 l), (7.3) holds", 0.0025, 60)):
        stats = dict(K=0, a=0, zero=0, absf=0, ident=0, lit_a=0)
        ok = True
        for tr in range(trials):
            n = int(rng.integers(2, 10))
            m = int(rng.integers(1, 5))
            eps = float(rng.choice([0.05, 0.02]))
            theta = 1 + rand_nonneg(n)
            C = max(1.0, norm(theta, n, c)) * float(rng.uniform(1, 1.5))
            P, dj, fs, sg = np.zeros(2 ** n, dtype=np.int64), 1, [], []
            for j in range(3):
                xi = rng.standard_normal(2 ** n) * theta * rng.random()
                if rng.random() < 0.5:
                    xi = np.where(np.arange(2 ** n) & 1, 1, -1) * theta * rng.random()
                xi = xi / max(1.0, norm(xi, n, c))
                if len(np.unique(P)) * 2 ** min(m, n) > 700:
                    break
                dlt = delta(m, c)
                f, P2, o = one_step(n, m, theta, xi, P, fs, eps, C, c, dj, sg)
                pc = o["per_s"]                  # actual number of pieces per [s]; the bound with d_j >= pc is weaker
                bK = (1 - dlt) ** (-pc)
                bA = (1 + dlt) / (1 - dlt) * bK
                ok &= pc <= dj and o["count"] <= 2 ** m * dj
                ok &= o["K"] <= bK * (1 + 1e-9) and o["a"] <= bA * (1 + 1e-9)
                ok &= o["zero"] < 1e-9 and o["absf"] <= 1 + 1e-12 and o["ident"] < 1e-9 * (1 + np.abs(theta).max())
                ok &= o["values"] <= 2 * C / eps + 1 and o["newcount"] <= math.floor(2 ** m * dj * (2 * C / eps + 1))
                if n <= m:
                    ok &= np.max(np.abs(f)) < 1e-12 and abs(o["K"] - 1) < 1e-9
                if math.log((1 + dlt) / (1 - dlt)) - dj * math.log(1 - dlt) <= math.log(1 + 2.0 ** (-j - 2)):
                    stats["lit_a"] += 1
                    ok &= o["a"] <= 1 + 2.0 ** (-j - 2) and o["K"] <= 2
                stats["K"] = max(stats["K"], o["K"])
                stats["a"] = max(stats["a"], o["a"])
                fs.append(f)
                sg.append(int(rng.choice([-1, 1])))
                P = P2
                dj = math.floor(2 ** m * dj * (2 * C / eps + 1))
        check(f"{label}: ell_I, K_n, f^(j+1), (7.5), (a), identity in (b), counts", ok,
              f"max ||K|| {stats['K']:.4f}, max growth in (a) {stats['a']:.4f}, steps with (7.3) literally true: {stats['lit_a']}")
    # climbing for step (a) and for ||K_n||: n = 7, node s with |s| = m, k pieces in [s], true weights
    n = 7
    ok, txt = True, []
    for m, k in ((0, 2), (0, 4), (1, 3), (2, 4)):
        N = 2 ** (n - m)                          # work inside one [s]; levels m+1..n
        def V1(x):
            x = np.abs(x)
            for l in range(n, m, -1):
                x = F(x[0::2], x[1::2], eta(l))
            return float(x[0])
        def E1(u, th):
            x, y = np.abs(th), np.array(u, float)
            for l in range(n, m, -1):
                a, b = x[0::2], x[1::2]
                w = 0.5 * (1 + eta(l) * np.sign(a - b))
                y, x = w * y[0::2] + (1 - w) * y[1::2], w * a + (1 - w) * b
            return float(y[0]), float(x[0])
        def growth(th, g, lab, cI):
            f, R, Kg = np.zeros(N), np.zeros(N), np.zeros(N)
            for q in range(k):
                I = lab == q
                if not I.any():
                    continue
                e_, v = E1(g * th * I, th * I)
                f += 0.5 * (g - e_ / v) * I
                Kg += e_ / v * th * I
                R += cI[q] * th * I
            return V1(R * (1 + f)) / V1(R), V1(Kg) / max(V1(g * th), 1e-300)
        ta = tk = 0.0
        for run in range(6):
            th = 1 + rand_nonneg(n)[:N]
            g = rng.uniform(-1, 1, N)
            lab = rng.integers(k, size=N)
            cI = rng.random(k) * 2
            which = run % 2
            cur = growth(th, g, lab, cI)[which]
            for it in range(2500):
                blk = 2 ** int(rng.integers(0, n - m + 1))
                i = int(rng.integers(N // blk)) * blk
                th2, g2, lab2, c2 = th.copy(), g.copy(), lab.copy(), cI.copy()
                r = rng.integers(4)
                if r == 0:
                    th2[i:i + blk] = np.maximum(1, th2[i:i + blk] * math.exp(rng.standard_normal()))
                elif r == 1:
                    g2[i:i + blk] = np.clip(g2[i:i + blk] + rng.standard_normal(), -1, 1)
                elif r == 2:
                    lab2[i:i + blk] = rng.integers(k)
                else:
                    c2[rng.integers(k)] = rng.random() * 2
                new = growth(th2, g2, lab2, c2)[which]
                if new >= cur:
                    th, g, lab, cI, cur = th2, g2, lab2, c2, new
            if which == 0:
                ta = max(ta, cur)
            else:
                tk = max(tk, cur)
        d = delta(m)
        bK = (1 - d) ** (-k)
        bA = (1 + d) / (1 - d) * bK
        ok &= ta <= bA and tk <= bK
        txt.append(f"m={m},k={k}: (a) {ta:.3f}<={bA:.2f}, K {tk:.3f}<={bK:.2f}")
    check("climbing for (a) and ||K_n|| with k pieces in [s]", ok, "; ".join(txt))
    # Riesz product: norms stay bounded when all constants are the paper's
    v = math.prod(1 + 2.0 ** (-k - 1) for k in range(1, 60))
    check("prod(1+2^(-k-1)) <= e^(1/2) <= 2", v <= math.exp(0.5) <= 2, f"{v:.4f}")
    rho = Fr(1)
    e = rho / 20
    check("constants: rho - eps - 3eps - 6eps = rho/2; rho/16C * 2C = rho/8 < rho/4", rho - 10 * e == rho / 2)


# ================================================================= E
def part_E():
    print("E. Lemma 12 (counting) and Lemma 11 (constant 9/16)")
    ok = True
    for _ in range(4000):
        pts = int(rng.integers(3, 40))
        w = rng.random(pts)
        K = int(rng.integers(2, 12))
        A = rng.random((K, pts)) < rng.random()
        un = w[A.any(0)].sum()
        s1 = (A * w).sum()
        s2 = sum(w[A[p] & A[q]].sum() for p in range(K) for q in range(p + 1, K))
        ok &= un >= s1 - s2 - 1e-9
    check("nu(union) >= sum nu(N_p) - sum nu(N_p & N_q), 4000 random cases", ok)
    ok = True
    for _ in range(3000):                        # K kappa >= 2c, kappa' = c/K^2: some pair must meet in measure >= kappa'
        c, ka = 1.0, rng.uniform(0.05, 1)
        K = math.ceil(2 * c / ka)
        pts = 400
        w = np.full(pts, c / pts)
        sz = math.ceil(ka * pts - 1e-9)
        A = np.zeros((K, pts), bool)
        for p in range(K):                       # try to avoid intersections: fill the least used points first
            use = A.sum(0) + 1e-3 * rng.random(pts)
            A[p, np.argsort(use)[:sz]] = True
        mx = max(w[A[p] & A[q]].sum() for p in range(K) for q in range(p + 1, K))
        ok &= mx >= c / K ** 2 - 1e-12
    check("counting claim against sets that avoid each other as far as possible", ok)
    ok = True
    for _ in range(3000):
        k = int(rng.integers(1, 9))
        a = rng.standard_normal(k) * rng.choice([0.1, 1, 5], k)
        S = np.array(list(itertools.product([-1, 1], repeat=k)))
        ok &= np.mean(np.abs(S @ a)) >= np.max(np.abs(a)) - 1e-12
    check("E|sum c_k e_k| >= max |c_k|", ok)
    s = sum(Fr(1, 3 ** j) for j in range(2, 60))
    check("sum_{j>=2} 3^-j = 1/6, 1/4 + 1/6 = 5/12 < 1/2", s < Fr(1, 6) and Fr(1, 4) + Fr(1, 6) == Fr(5, 12) < Fr(1, 2))

    c = 0.02                                     # weights c/l, so that prod(1-delta_{m_j}) >= 3/4 with small m_j
    L = 15
    ms = [1, 3, 6, 10]
    pr = math.prod(1 - delta(m, c) for m in ms)
    low = np.inf
    for _ in range(300):
        # h^k = random density in the letters after position m_j, so V_s(h^k) = H(s) for |s| = m_j
        H = rng.random(2 ** ms[-1]) ** 2 + 1e-3
        base = np.repeat(H, 2 ** (L - ms[-1]))
        Hs = V_levels(base, L, c)
        gs = []
        for j, m in enumerate(ms):
            h = rand_nonneg(L)
            V = V_levels(h, L, c)[m]
            h = h * np.repeat(np.where(V > 0, Hs[m] / np.where(V > 0, V, 1), 0), 2 ** (L - m))
            gs.append(h * rng.uniform(0.75, 1))
        b = rng.random(len(ms))
        g = sum(x * y for x, y in zip(b, gs))
        low = min(low, norm(g, L, c) / (9 / 16 * b.sum() * Hs[0][0]))
    check(f"Lemma 11 on trees of depth {L}, m_j = {ms}, prod(1-delta) = {pr:.3f}", pr >= 0.75 and low >= 1, f"min ratio to 9/16: {low:.3f}")


# ================================================================= F
class Node:
    """function on a deep tree, constant on large subtrees"""
    __slots__ = ("v", "l", "r")

    def __init__(s, v=None, l=None, r=None):
        s.v, s.l, s.r = v, l, r


def Vd(x, depth):
    if x.v is not None:
        return abs(x.v)
    a, b = Vd(x.l, depth + 1), Vd(x.r, depth + 1)
    return 0.5 * (a + b) + 0.5 * eta(depth + 1) * abs(a - b)


def part_F():
    print("F. Section 7, first step with the true weights and the true m")
    m = 1
    while (1 + delta(m)) / (1 - delta(m)) ** 2 > 1.25:
        m += 1
    print(f"        j = 0, d_0 = 1: smallest admissible m = {m}, delta_m = {delta(m):.4f}")
    n, D = m + 9, 9
    ok = True
    mxa = mxk = 0.0
    for tr in range(200):
        eps, C = 0.05, None
        # some words s of length m with a rich function below, everything else constant
        words = {tuple(rng.integers(0, 2, m)) for _ in range(6)}
        base = tuple(rng.integers(0, 2, m))
        words |= {base[:-1] + (1 - base[-1],), base, base[:m // 2] + tuple(1 - np.array(base[m // 2:]))}
        words = sorted({tuple(int(z) for z in w) for w in words})
        data = {}
        for w in words:
            th = 1 + rand_nonneg(D) * 2.0 ** float(rng.uniform(0, m)) * rng.random()
            xi = rng.choice([-1, 1], 2 ** D) * th * rng.random(2 ** D)
            data[w] = (th, xi)

        def build(k, depth=0, pre=(), ws=None):
            ws = words if ws is None else ws
            if not ws:
                return Node(v=const[k])
            if depth == m:
                return Node(v=vals[k][pre])
            return Node(l=build(k, depth + 1, pre + (0,), [w for w in ws if w[depth] == 0]),
                        r=build(k, depth + 1, pre + (1,), [w for w in ws if w[depth] == 1]))

        def Vs(f):
            x = np.abs(f)
            for l in range(n, m, -1):
                x = F(x[0::2], x[1::2], eta(l))
            return float(x[0])

        def Eq(u, th):
            """E_Q[u|s] and V_s(th) for Q optimal for th"""
            x, y = np.abs(th), np.array(u, float)
            for l in range(n, m, -1):
                a, b = x[0::2], x[1::2]
                w = 0.5 * (1 + eta(l) * np.sign(a - b))
                y = w * y[0::2] + (1 - w) * y[1::2]
                x = w * a + (1 - w) * b
            return float(y[0]), float(x[0])

        vals = {"th": {}, "xi": {}, "K": {}, "R+": {}, "R-": {}}
        const = {"th": 1.0, "xi": 0.3, "K": 0.3, "R+": 1.0, "R-": 1.0}
        for w, (th, xi) in data.items():
            vals["th"][w] = Vs(th)
            vals["xi"][w] = Vs(xi)
        C = Vd(build("th"), 0)
        nx = max(1.0, Vd(build("xi"), 0))
        const["xi"] /= nx
        const["K"] /= nx
        for w, (th, xi) in data.items():
            xi = xi / nx
            vals["xi"][w] = Vs(xi)
            lz = np.where(np.abs(xi) <= th, xi, 0) / th
            g = np.sign(lz) * np.floor(np.abs(lz) * C / eps + 1e-12) * eps / C
            ex, v = Eq(xi, th)
            eg, _ = Eq(g * th, th)
            f = 0.5 * (g - eg / v)
            ez, _ = Eq(f * th, th)
            ok &= abs(ez) <= 1e-9 * v and np.max(np.abs(f)) <= 1 and abs(ex) <= Vs(xi) * (1 + 1e-12)
            vals["K"][w] = Vs(ex / v * th)
            vals["R+"][w], vals["R-"][w] = Vs(th * (1 + f)), Vs(th * (1 - f))
        R0 = C
        for k in ("R+", "R-"):
            r = Vd(build(k), 0) / R0
            mxa = max(mxa, r)
            ok &= r <= 1.25
        k = Vd(build("K"), 0) / Vd(build("xi"), 0)
        mxk = max(mxk, k)
        ok &= k <= 2
    check(f"trees of depth {n}, pieces [s] with |s| = {m}: (a) with 1+2^-2 and ||K|| <= 2, 200 cases", ok, f"max growth {mxa:.4f}, max ||K xi||/||xi|| {mxk:.4f}")
    d1 = math.floor(2.0 ** m * (2 / 0.05 + 1))
    print(f"        (then d_1 >= {d1:.3e}: the next m is of size d_1^2; only the independence of n matters)")


# ================================================================= G
def part_G():
    print("G. The abstract does not say from which end the levels are counted; does it matter?")
    # exact value of E || (1/n) sum y_{t_i} || is not needed: compare the simulated means for growing L, n = 4^4 fixed
    n = 4 ** 4
    rows = []
    for L in (8, 12, 16, 20):
        res = []
        for rev in (False, True):
            e = [None] + [eta(L + 1 - l) if rev else eta(l) for l in range(1, L + 1)]
            tau = math.prod(0.5 * (1 + e[l]) for l in range(1, L + 1))
            tot = 0.0
            for _ in range(20):
                # sparse evaluation: dictionary node -> V
                x = {}
                for t in rng.integers(2 ** L, size=n):
                    x[int(t)] = x.get(int(t), 0) + 1.0
                for l in range(L, 0, -1):
                    y = {}
                    for k in {k >> 1 for k in x}:
                        a, b = x.get(2 * k, 0.0), x.get(2 * k + 1, 0.0)
                        y[k] = 0.5 * (a + b) + 0.5 * e[l] * abs(a - b)
                    x = y
                tot += x[0] / (n * tau)
            res.append(tot / 20)
        rows.append((L, *res))
        print(f"        L={L:2d}, n=4^4: mean norm {res[0]:.4f} (l counted from the root), {res[1]:.4f} (l counted from the leaves)")
    check("the two readings give different norms; only the first one has small averages for L -> infinity",
          abs(rows[-1][1] - rows[1][1]) < 0.02 and rows[-1][2] > rows[-1][1] + 0.2)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ABCDEFG"
    for p in which:
        globals()["part_" + p]()
        sys.stdout.flush()
    print("ALL CHECKS PASSED" if not FAILS else f"FAILED: {FAILS}")
