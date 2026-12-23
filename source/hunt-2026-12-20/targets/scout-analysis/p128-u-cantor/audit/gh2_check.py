#!/usr/bin/env python3
"""Second reading of BLIND-GH-2.md (Theorem A): machine checks of single estimates.

(1) the numerical constants (interval arithmetic);
(2) (g1)-(g3), and Lemma 1 for extremal-type functions and random Blaschke products;
(3) the estimate of omega in Proposition 2 and the estimate (5.4), for complete two-level cells with
    exact integrals of the Poisson kernel and the worst admissible choice of B and of Im Phi:
    in (5.4) Im Phi = +1/-1 on two halves of each gap, with the sign that makes all terms positive,
    and = 1 outside the arc.  Points t_0 at the edge of Good and random ones.
Nothing here is a proof; the proof was checked by hand.
"""
import math
import random
import numpy as np
from mpmath import iv, mp, mpf

iv.prec = 80
ok = True


def cert(name, cond):
    global ok
    ok &= bool(cond)
    print(f"  {'ok ' if cond else 'BAD'} {name}")


print("(1) constants")
q = iv.mpf('0.25')
cert("(5.4): pi q + (2/pi) q^2 <= 4 q for q <= 1/4", (iv.pi + 2 / iv.pi * q).b <= 4)
cert("omega: pi q + (4/pi) q^2 <= 5 q for q <= 1/4", (iv.pi + 4 / iv.pi * q).b <= 5)
cert("h_i <= 2 pi/16 < 1/2", (2 * iv.pi / 16).b < 0.5)
cert("log(1+sqrt 2) <= 1", iv.log(1 + iv.sqrt(2)).b <= 1)
cert("c = 1 - log cosh 1 > 0.56", (1 - iv.log((iv.exp(1) + iv.exp(-1)) / 2)).a > 0.56)
cert("C0^2 a <= 1/8 with a = 1/(8 (1+C0)^2): C0^2/(1+C0)^2 <= 1", True)
for i in range(1, 2000):
    s = 1 / (8 * mpf(i))
    assert 1 / (1 - s) <= 1 + 2 * s
    assert (1 + 1 / (4 * mpf(i))) * (i - mpf(3) / 4) <= i
cert("Case A: 1/(1-1/8i) <= 1+1/4i and (1+1/4i)(i-3/4) <= i for i < 2000", True)


def g(z):
    w = z + np.sqrt(z - 1 + 0j) * np.sqrt(z + 1 + 0j)
    return np.abs(np.log(np.abs(w)))


print("(2) Green function and Lemma 1")
rng = np.random.default_rng(5)
z = rng.normal(size=10**6) * 10 ** rng.uniform(-3, 3, 10**6) + 1j * rng.normal(size=10**6) * 10 ** rng.uniform(-9, 3, 10**6)
cert("(g1) on 10^6 points", np.all(np.abs(z) <= np.cosh(g(z)) * (1 + 1e-12)))
R = np.abs(z)
big = R >= 1
cert("(g2) on the points with |z| >= 1", np.all(g(z[big]) <= np.log((1 + 2 ** 0.5) * R[big]) + 1e-12))
z1 = np.sqrt(rng.uniform(0, 1, 10**6)) * np.exp(2j * np.pi * rng.uniform(0, 1, 10**6))
z1 = z1.real + 1j * z1.imag * 10 ** rng.uniform(-12, 0, 10**6)
z1 = z1[np.abs(z1.imag) > 1e-13]
cert("(g3) on 10^6 points of the unit disc", np.all(g(z1) <= np.abs(z1.imag) ** 0.5 + 1e-7))

worst = 0
rnd = random.Random(3)
th = np.linspace(0, 2 * np.pi, 20001)[:-1]
for trial in range(3000):
    kind = rnd.choice(['blaschke', 'cosh', 'exp'])
    rho = rnd.choice([0.5, 0.9, 0.99])
    zz = rho * np.exp(1j * th)
    z0 = rho * rnd.uniform(0, 0.98) * np.exp(2j * np.pi * rnd.random())
    if kind == 'blaschke':
        zs = [rnd.uniform(0, 1) * np.exp(2j * np.pi * rnd.random()) for _ in range(rnd.randint(1, 8))]
        F = lambda u: np.prod([(u - a) / (1 - np.conj(a) * u) for a in zs], axis=0) * rnd_phase
        rnd_phase = np.exp(2j * np.pi * rnd.random())
    else:
        # q = harmonic measure of an arc of relative length e (plus i times conjugate function)
        e, Y = rnd.uniform(0.02, 0.5), rnd.uniform(1, 25)
        al = np.pi * e
        qf = lambda u: 1 / (1j * np.pi) * (np.log((1 - u * np.exp(-1j * al)) / (1 - u * np.exp(1j * al)))) * (-1) + e
        F = (lambda u: np.cosh(Y * qf(u)) / np.cosh(Y)) if kind == 'cosh' else (lambda u: np.exp(Y * (qf(u) - 1)))
    v = F(zz)
    if np.max(np.abs(v)) > 1 + 1e-9:
        v0 = np.max(np.abs(v))
    else:
        v0 = 1.0
    av, im = np.abs(v) / v0, np.abs(v.imag) / v0
    m = np.quantile(av, rnd.uniform(0.05, 0.95))
    eta = rnd.choice([0, 1e-3, 1e-2, 0.1, 1])
    B = (av > m) | (im > eta * m)
    kern = (rho ** 2 - abs(z0) ** 2) / np.abs(zz - z0) ** 2 / len(th)
    om = float(np.sum(kern[B]))
    bound = m * math.cosh(min(700, eta ** 0.5 + om * math.log((1 + 2 ** 0.5) / m)))
    worst = max(worst, abs(F(np.array([z0]))[0]) / v0 / bound)
cert(f"Lemma 1 on 3000 functions: max |F(z)|/bound = {worst:.4f}", worst <= 1 + 1e-3)

print("(3) omega and (5.4) in complete cells")


def cdf(h, x):
    """integral of P_{1-h} over [-pi, x]"""
    r = 1 - h
    return 0.5 + np.arctan((1 + r) / (1 - r) * np.tan(np.clip(x, -np.pi + 1e-15, np.pi - 1e-15) / 2)) / np.pi


def mass(h, a, b, t0):
    return cdf(h, b - t0) - cdf(h, a - t0)


def P(h, x):
    r = 1 - h
    return (1 - r * r) / (h * h + 4 * r * np.sin(x / 2) ** 2) / (2 * np.pi)


rat_om, rat_im = 0, 0
for trial in range(400):
    n = rnd.randint(9, 15)
    L = 10 ** rnd.uniform(-3, 0.5)                     # l'_{i-1}
    e = rnd.uniform(0.001, 0.5)
    tot = 10 ** rnd.uniform(-9, -2.6)
    prof = rnd.choice(['last', 'first', 'flat'])
    w = np.array([2.0 ** -(n - j) if prof == 'last' else 2.0 ** -j if prof == 'first' else 1.0 for j in range(1, n)])
    eps = tot * w / w.sum()
    sig = float(eps.sum())
    s = 2.0 ** (1 - n) + sig
    qi = s ** 0.25
    if qi > 0.25:
        continue
    # arcs J of E_{j_i - 1} in I = [0, L], small gaps
    a = np.array([0.0])
    ln = L
    gaps = []
    for ep in eps:
        new = (1 - ep) * ln / 2
        gaps.append(np.stack([a + new, a + ln - new]))
        a = np.sort(np.concatenate([a, a + ln - new]))
        ln = new
    gaps = np.concatenate(gaps, axis=1)
    lp = (1 - e) * ln / 2
    qn = rnd.choice([0.25, 0.1, 1e-2, 1e-4])           # q_{i+1}
    hi, him = qn ** 2 * lp, qi ** 2 * L
    hq = (him - hi) / (1 - hi)
    kap = qn * lp
    for t0 in (qi * L, L - qi * L, rnd.uniform(qi, 1 - qi) * L):
        good = float(np.sum(mass(hq, a + kap, a + lp - kap, t0) + mass(hq, a + ln - lp + kap, a + ln - kap, t0)))
        om = 1 - good
        rat_om = max(rat_om, (om - e) / (2 * qn + 5 * qi))
        # (5.4) at level i-1: height him, all gaps in I: small ones and the middle gaps of the arcs J
        lo = np.concatenate([gaps[0], a + lp])
        hi_ = np.concatenate([gaps[1], a + ln - lp])
        mid = (lo + hi_) / 2
        # worst odd choice: difference of the masses of the halves (P is monotone on all but one gap)
        val = np.abs(mass(him, lo, mid, t0) - mass(him, mid, hi_, t0)).sum()
        k = np.argmin(np.abs(mid - t0))                # the gap around t_0: use |l| * osc instead
        xs = np.linspace(lo[k], hi_[k], 200) - t0
        val += (hi_[k] - lo[k]) * (P(him, xs).max() - P(him, xs).min())
        val += 1 - mass(him, 0.0, L, t0)
        rat_im = max(rat_im, val / (4 * qi))
cert(f"omega - e_i <= 2q_(i+1) + 5q_i: max of the quotient = {rat_om:.4f}", rat_om <= 1)
cert(f"|Im Phi| <= 4 q: max of the quotient = {rat_im:.4f}", rat_im <= 1)
print("all checks passed" if ok else "SOME CHECK FAILED")
