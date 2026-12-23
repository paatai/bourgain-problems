"""Auditor A: independent check of Section 2 and of the paired terms in Step 3 of Lemma 1. 60 digits; positions of resonances in exact fractions.
(a) (2.2), |beta_j| = q^{-1/2}, (2.3);  (b) W_n rebuilt from (2.1) against a direct solution of the difference equation;
(c) brute force list of all resonances in one cell (exact), compared with the list in 2.5;  (d) phases z^+, z^-, and (2.6);
(e) paired part of Q_n W_n = i d_n sigma_3 with d_n real and independent of y, tau, x, K."""
import random
from fractions import Fraction as Fr
from math import gcd
import mpmath as mp
mp.mp.dps = 60
random.seed(11)
pi2i = 2j * mp.pi
def F(x): return mp.mpf(x.numerator) / x.denominator if isinstance(x, Fr) else mp.mpf(x)
def e(x):
    if isinstance(x, Fr): x = x - (x.numerator // x.denominator)
    return mp.expjpi(2 * F(x))
def rf(a, b, den=10**6): return Fr(random.randint(int(a * den), int(b * den)), den)
def beta(p, q, j): return sum(e(Fr(p * n * (n - q), 2 * q) - Fr(n * j, q)) for n in range(q)) / q
def ang(z): return mp.arg(z)
def mod2pi(x): return abs(mp.expj(x) - 1)
worst = dict(a=mp.mpf(0), abs=mp.mpf(0), b=mp.mpf(0), c23=mp.mpf(0), d=mp.mpf(0), c26=mp.mpf(0), e=mp.mpf(0), imd=mp.mpf(0), W=mp.mpf(0))
nres = 0; ncase = 0; maxres = 0
for q in range(1, 10):
    for p in range(-q, q + 1):
        if gcd(p, q) != 1 or (q == 1 and p not in (0, 1)): continue
        B = [beta(p, q, j) for j in range(q)]
        for b in B: worst['abs'] = max(worst['abs'], abs(abs(b) - 1 / mp.sqrt(q)))
        hs = range(q)
        for h in hs:
            r = next(r for r in range(q) if (p * r - h) % q == 0)
            for j in range(q):
                worst['c23'] = max(worst['c23'], mod2pi(ang(B[(j + h) % q]) + ang(B[(j - h) % q]) - 2 * ang(B[j]) + 2 * mp.pi * r * h / q))
        for h in (hs if q <= 5 else random.sample(range(q), 3)):
            ncase += 1
            r = next(r for r in range(q) if (p * r - h) % q == 0)
            eps = Fr(1, random.randint(300, 900)) + Fr(1, random.randint(10**5, 10**6)); ell = 1 / (q * eps)
            vr = rf(0.03, 0.47); th = (h + vr) / q; kap = mp.pi * F(th)          # kappa/pi = theta (exact fraction)
            x, y = rf(0, 1), rf(0, 1); tau = F(rf(-1, 1)); al = Fr(p, q) + eps; lam = mp.mpf('0.7')
            xi = q * x + Fr((q - 1) * p, 2)
            J = [j for j in range(-q, q + 1) if -q < 2 * j <= q]; assert len(J) == q
            K = random.randint(-3, 3) - int(xi); cK = Fr(1, 2) - (xi + K) / (q * eps)
            theta = lambda n: y + n * x + Fr(n * (n - 1), 2) * al
            psi = lambda j, n: eps / 2 * (n - cK)**2 + Fr(n * j, q)
            cell = [n for n in range(int(cK - ell / 2) - 2, int(cK + ell / 2) + 3) if cK - ell / 2 < n <= cK + ell / 2]
            for n in random.sample(cell, 5) + [random.randint(-9999, 9999)]:
                worst['a'] = max(worst['a'], abs(e(theta(n)) - e(y - eps / 2 * cK**2) * sum(B[(K + j) % q] * e(psi(j, n)) for j in J)))
            # (b) interaction picture against the difference equation
            for n in random.sample(cell, 3):
                V = lam * mp.cos(2 * mp.pi * F(theta(n) % 1) + 1j * tau); vn = V / (2 * mp.sin(kap))
                a0, b0 = mp.mpc(random.random(), random.random()), mp.mpc(random.random(), random.random())
                E1 = lambda m: e(th * m / 2)
                psm, ps0 = a0 * E1(n - 1) + b0 * E1(-(n - 1)), a0 * E1(n) + b0 * E1(-n)
                psp = 2 * mp.cos(kap) * ps0 - psm - V * ps0
                a1 = a0 + 1j * vn * (a0 + e(-th * n) * b0); b1 = b0 + 1j * vn * (-e(th * n) * a0 - b0)
                worst['b'] = max(worst['b'], abs(a1 * E1(n) + b1 * E1(-n) - ps0), abs(a1 * E1(n + 1) + b1 * E1(-n - 1) - psp))
            # (c) exact brute force list of resonances: f = eps(u - c_K), u = n - 1/2 real, in the cell
            found = []
            for s in (1, -1):
                for v in (0, 1, -1):
                    for j in J:
                        for m in range(-4, 5):            # s(f + j/q) + v theta = m
                            f = s * (m - v * th) - Fr(j, q)
                            if -Fr(1, 2 * q) < f <= Fr(1, 2 * q): found.append((f, s, v, j % q))
            want = [(Fr(0), 1, 0, 0), (Fr(0), -1, 0, 0), (-vr / q, 1, 1, (-h) % q), (-vr / q, -1, -1, (-h) % q), (vr / q, 1, -1, h % q), (vr / q, -1, 1, h % q)]
            assert sorted(found) == sorted(want), (q, p, h, found, want)
            nres += len(found); maxres = max(maxres, len(set(f for f, *_ in found)))
            # (d) phases
            zK = 2 * mp.pi * F((y - eps / 2 * cK**2) % 1) + ang(B[K % q]) + 1j * tau
            zp = zK + ang(B[(K - h) % q]) - ang(B[K % q]) + 2 * mp.pi * F((vr / q * cK - vr**2 * ell / (2 * q)) % 1)
            zm = zK + ang(B[(K + h) % q]) - ang(B[K % q]) - 2 * mp.pi * F((vr / q * cK + vr**2 * ell / (2 * q)) % 1)
            chi = -2 * mp.pi * F((Fr(r * h, q) + vr**2 * ell / q) % 1)
            worst['c26'] = max(worst['c26'], abs(mp.expj((zp + zm - 2 * zK - chi)) - 1))
            np_, nm_ = cK - vr * ell, cK + vr * ell
            jp = next(j for j in J if (j + h) % q == 0); jm = next(j for j in J if (j - h) % q == 0)
            for n in random.sample(cell, 3):
                t1 = mp.expj(zK + ang(B[(K + jp) % q]) - ang(B[K % q])) * e(psi(jp, n) + th * n); t2 = mp.expj(zp) * e(eps / 2 * (n - np_)**2)
                t3 = mp.expj(zK + ang(B[(K + jm) % q]) - ang(B[K % q])) * e(psi(jm, n) - th * n); t4 = mp.expj(zm) * e(eps / 2 * (n - nm_)**2)
                worst['d'] = max(worst['d'], abs(t1 - t2), abs(t3 - t4))
            # W_n from (2.4) with lambda = 4 sin(kappa) (s/2) sqrt(q eps), here s = 1
            s1 = mp.mpf(1); sq = mp.sqrt(F(eps))
            terms = lambda n: [(sg, j, s1 * sq / 2 * mp.expj(sg * (zK + ang(B[(K + j) % q]) - ang(B[K % q])))) for sg in (1, -1) for j in J]
            g = lambda f: 1 / (1 - e(-f))
            for n in random.sample(cell, 3):
                lam1 = 4 * mp.sin(kap) * s1 / 2 * mp.sqrt(q * F(eps)); vn = lam1 * mp.cos(2 * mp.pi * F(theta(n) % 1) + 1j * tau) / (2 * mp.sin(kap))
                worst['W'] = max(worst['W'], abs(vn - sum(c * e(sg * psi(j, n)) for sg, j, c in terms(n))))
                f = eps * (n - Fr(1, 2) - cK); T = terms(n)
                P = mp.matrix(2, 2)                         # paired part, collected by brute force from the definition of Q_n and W_n
                sign = {(0, 0): 1j, (0, 1): 1j, (1, 0): -1j, (1, 1): -1j}; vs = {(0, 0): 0, (0, 1): -1, (1, 0): 1, (1, 1): 0}
                for a in (0, 1):
                    for b in (0, 1):
                        for m in (0, 1):
                            for sg, j, c in T:
                                for sg2, j2, c2 in T:
                                    if j == j2 and sg2 == -sg and vs[a, m] + vs[m, b] == 0:
                                        P[a, b] += sign[a, m] * c * g(sg * (f + Fr(j, q)) + vs[a, m] * th) * sign[m, b] * c2
                cot = lambda u: mp.cot(mp.pi * F(u))
                dn = s1**2 * F(eps) / 8 * sum(cot(th - f - Fr(j, q)) + cot(th + f + Fr(j, q)) for j in J)
                worst['e'] = max(worst['e'], abs(P[0, 0] - 1j * dn), abs(P[1, 1] + 1j * dn), abs(P[0, 1]), abs(P[1, 0]))
print("cases (q,p,h):", ncase, " q = 1..9, all reduced p; resonances listed:", nres, "; different points per cell:", maxres)
for k, t in (('a', '(2.2)'), ('abs', '|beta_j| - q^{-1/2}'), ('c23', '(2.3)'), ('b', '(2.1) against the difference equation'), ('W', '(2.4)'), ('d', 'phases at n_+ and n_-'), ('c26', '(2.6)'), ('e', 'paired part = i d_n sigma_3, off-diagonal 0')):
    print("  largest error  %-48s %s" % (t, mp.nstr(worst[k], 3)))
