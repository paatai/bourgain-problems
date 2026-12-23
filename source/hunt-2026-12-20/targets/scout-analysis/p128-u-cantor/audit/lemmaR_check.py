#!/usr/bin/env python3
"""Own numerical test for Lemma R and Section II.7 of AUDIT-SPARSE.md.  It supports the reading; it is not a proof.

(1) the pointwise inequality in (iii) => (i), certified with interval arithmetic:
      2 f(x) + min(x^2,1)/5 <= f(2x - 2 e D),  x = e Y, 0 < e <= 1/2, 0 <= D <= 1/4, Y >= 5,  f = log cosh.
    The right side decreases in D, so D = 1/4; and 2 e D = e/2 <= min(x/10, 1/4).
(2) the whole construction for random sequences e_i with errors delta_i: (S) holds, s_i and lam_i increase to infinity
    together with Y_i.
(3) sum R_i < infinity: the start s_0 = 1 + log 2 * sum_{m>=0} R_m gives R_i s_i >= 1 for all i.
(4) the backward continuation of a solution stays positive.
"""
import math
import random
from mpmath import iv, mp, mpf

ok_all = True


def cert(text, cond):
    global ok_all
    ok_all &= bool(cond)
    print(("  ok  " if cond else "  BAD ") + text)


iv.dps = 25


def fiv(x):                                   # log cosh on an interval of nonnegative numbers
    return x + iv.log((1 + iv.exp(-2 * x)) / 2)


print("(1) pointwise inequality")


def positive(a, b, depth=0):
    """f(2x - min(x/10,1/4)) - 2 f(x) - min(x^2,1)/5 > 0 on [a,b], 0 < a, by bisection with interval arithmetic"""
    x = iv.mpf([a, b])
    shift_hi = min(b / 10, 0.25)
    lo = iv.mpf(2 * a - shift_hi)             # f increases, so the smallest argument is enough
    val = fiv(lo) - 2 * fiv(iv.mpf(b)) - iv.mpf(min(b * b, 1.0)) / 5
    if val.a > 0:
        return True
    if depth > 40:
        return False
    m = (a + b) / 2
    return positive(a, m, depth + 1) and positive(m, b, depth + 1)


cert("on [0.05, 12] (interval arithmetic, bisection)", positive(0.05, 12.0))
# x <= 0.05: f(y) >= y^2/2 - y^4/12, f(x) <= x^2/2; y = 1.9 x: 1.805 - 1 - 0.2 = 0.605 > 1.9^4 x^2/12
cert("on (0, 0.05]: 1.9^2/2 - 1 - 1/5 > 1.9^4 * 0.05^2/12", 1.9 ** 2 / 2 - 1.2 > 1.9 ** 4 * 0.05 ** 2 / 12)
# x >= 12: f(y) >= y - log 2, f(x) <= x - log 2 + exp(-2x)
cert("on [12, oo): log 2 - 1/4 - 2 exp(-24) > 1/5", math.log(2) - 0.25 - 2 * math.exp(-24) > 0.2)
cert("log(1 + tanh(1)^2) = %.4f >= 0.45" % math.log(1 + math.tanh(1) ** 2), math.log(1 + math.tanh(1) ** 2) >= 0.45)


def f(x):
    return x + math.log1p(math.exp(-2 * x)) - math.log(2) if x > 1e-3 else x * x / 2 - x ** 4 / 12


def solve(prev, e):                           # the solution s of s - f(e s) = prev
    lo, hi = prev, 2 * prev + 2
    while hi - f(e * hi) < prev:
        hi *= 2
    s = prev
    for _ in range(80):
        g = s - f(e * s) - prev
        ds = g / (1 - e * math.tanh(e * s))
        s -= ds
        if abs(ds) <= 1e-15 * abs(s):
            break
    return s


print("(2) the construction (iii) => (i) for random sequences")
rnd = random.Random(5)
worst, runs, grown = 1e9, 0, 0
for trial in range(300):
    kind = trial % 5
    n = 4000
    if kind == 0:
        beta = rnd.uniform(1.05, 3)
        e = [min(0.5, beta / i) for i in range(1, n)]
    elif kind == 1:
        e = [min(0.5, rnd.uniform(0.2, 3) * i ** (-0.6)) for i in range(1, n)]
    elif kind == 2:
        e = [0.5 if rnd.random() < 0.05 else 10 ** rnd.uniform(-9, -3) for i in range(1, n)]
    elif kind == 3:
        e = [rnd.uniform(0.0, 0.5) for i in range(1, 400)]
    else:
        e = [min(0.5, 2 / (1 + math.log2(i))) if i & (i - 1) == 0 else 4.0 ** (-min(i, 300)) for i in range(1, n)]
    Y = rnd.uniform(5, 60)
    d = [0.25 * 2.0 ** (-k - 1) if kind != 3 else 0.25 / len(e) * 0.999 for k in range(len(e))]
    D, lam, s = 0.0, 0.0, 2 * Y
    for ei, di in zip(e, d):
        Yn = solve(Y + di, ei)                # equality in (iii): Y_i - f(e_i Y_i) = Y_{i-1} + delta_i
        if rnd.random() < 0.3:                # (iii) is an inequality: sometimes less growth, but Y_i >= 5
            Yn = max(5.0, Yn - rnd.uniform(0, 0.5) * (Yn - Y))
        D += di
        x = ei * Yn
        t = min(x * x, 1) / 5
        lam += t
        sn = 2 * (Yn - D) + lam
        inc = max(sn - s, 0.0)
        right = f(ei * (sn - lam))
        worst = min(worst, (right - inc + 1e-9 * max(1.0, abs(sn)) * 1e-3))
        Y, s = Yn, sn
    runs += 1
    grown += Y > 100
cert(f"(S) holds at every step of {runs} runs ({grown} of them with Y_i > 100 at the end); smallest right - left = {worst:.1e}",
     worst >= -1e-10)

print("(3) sum R_i < infinity gives an unbounded solution")
bad = 0
for trial in range(200):
    kind = trial % 4
    if kind == 0:
        b = rnd.uniform(1.2, 4)
        e = [min(0.5, b / i) for i in range(1, 20000)]
        tail = None
    elif kind == 1:
        e = [min(0.5, 1 / i ** rnd.uniform(0.3, 0.9)) for i in range(1, 20000)]
    elif kind == 2:
        e = [rnd.choice([0.5, 0.1, 0.01]) for i in range(1, 3000)]
    else:
        e = [min(0.5, 2 / (i + 3)) for i in range(1, 20000)]
    R, S = 1.0, 1.0
    for ei in e:
        R *= 1 - ei
        S += R
    s, R, low, T = 1 + math.log(2) * S, 1.0, 1e9, 0.0
    for ei in e:
        T += R
        s = solve(s, ei)
        R *= 1 - ei
        low = min(low, R * s)
    bad += low < 1 - 1e-9
cert(f"R_i s_i >= 1 for all i in 200 sequences (failures: {bad})", bad == 0)

print("(4) backward continuation")
bad = 0
for trial in range(2000):
    s = 10 ** rnd.uniform(-6, 6)
    for _ in range(60):
        ei = rnd.uniform(0, 0.5)
        p = s - f(ei * s)
        bad += not (s / 2 * (1 - 1e-12) <= p <= s)
        s = p
cert(f"s_i/2 <= s_(i-1) <= s_i (failures: {bad})", bad == 0)
print("(5) short form: t_i an unbounded solution, lam_i = sum log(1 + tanh(e_k t_k)^2), s_i = 2 t_i + lam_i")
worst, bad, count = 0.0, 0, 0
for trial in range(200):
    kind = trial % 4
    n = 6000
    if kind == 0:
        b = rnd.uniform(1.2, 4)
        e = [min(0.5, b / i) for i in range(1, n)]
    elif kind == 1:
        e = [min(0.5, 1 / i ** rnd.uniform(0.3, 0.9)) for i in range(1, n)]
    elif kind == 2:
        e = [min(0.5, 2 / (1 + math.log2(i))) if i & (i - 1) == 0 else 1e-9 for i in range(1, n)]
    else:
        e = [rnd.uniform(0, 0.5) for i in range(1, 400)]
    t, lam, s = rnd.uniform(20, 80), 0.0, None
    s = 2 * t
    for ei in e:
        tn = solve(t, ei)
        lam += math.log1p(math.tanh(ei * tn) ** 2)
        sn = 2 * tn + lam
        # (S) with equality: log cosh(e_i (s_i - lam_i)) = s_i - s_(i-1), and s_i - lam_i = 2 t_i
        worst = max(worst, abs(f(ei * (sn - lam)) - (sn - s)) / max(1.0, abs(sn)))
        t, s = tn, sn
    count += 1
cert(f"equality in (S), relative error <= {worst:.1e} in {count} runs", worst < 1e-12)

print("(6) shift: T_i = Y_i + sum_{k>i} delta_k satisfies T_i <= T_(i-1) + f(e_i T_i), and T_i <= solution with the same start")
bad = 0
for trial in range(200):
    n = 1500
    b = rnd.uniform(0.3, 3)
    e = [min(0.5, b / i) for i in range(1, n)]
    d = [rnd.uniform(0, 1) / i ** 2 for i in range(1, n)]
    tail = [0.0] * (n)
    for k in range(n - 2, -1, -1):
        tail[k] = tail[k + 1] + d[k]          # tail[k] = sum of d[k], d[k+1], ...
    Y = rnd.uniform(0.1, 40)
    T, sol = Y + tail[0], Y + tail[0]
    for k, (ei, di) in enumerate(zip(e, d)):
        Yn = solve(Y + di, ei)
        if rnd.random() < 0.3:
            Yn = max(0.05, Yn - rnd.uniform(0, 1))
        Tn = Yn + tail[k + 1]
        sol = solve(sol, ei)
        bad += Tn > T + f(ei * Tn) + 1e-9 * max(1, Tn)
        bad += Tn > sol * (1 + 1e-10) + 1e-9
        Y, T = Yn, Tn
cert(f"no violation in 200 runs (violations: {bad})", bad == 0)
print("all checks passed" if ok_all else "SOME CHECK FAILED")
