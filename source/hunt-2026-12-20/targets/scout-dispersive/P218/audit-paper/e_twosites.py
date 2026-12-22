"""Lemma 9, Lemma 10 and Step 3 of Lemma 16, exact arithmetic (Fractions, polynomials in e as coefficient lists).
(a) formula (2.5) for psi(z+l b_1) and the degrees/leading coefficients of A_l, B_l, for d = 1, 2, 3.
(b) Lemma 10: kappa_1 prod_{j>=2}(e_1-e_j) as a linear combination of the k_{l,0}, k_{l,1}: solved exactly.
(c) Step 3 of Lemma 16: the coefficient of p_1^2 in Phi(z+l b_1) is K_l(p_2) = k_{l,0}+k_{l,1}p_2+k_{l,2}p_2^2.
(d) the quadratic estimate (3.10): for |p| <= P0 and a polynomial of degree <= 2 with a coefficient of modulus >= kap,
    |{|P| <= t}| <= C (t/kap)^{1/2}; the smallest constant that is needed in random tests.
Fixed seed.
"""
from fractions import Fraction as F
from itertools import product
import random

random.seed(5)


def rf():
    return F(random.randint(-9, 9), random.randint(1, 7))


def padd(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def pmul(a, b):
    if not a or not b:
        return []
    r = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def ev(a, x):
    s = F(0)
    for c in reversed(a):
        s = s * x + c
    return s


def recursion(d, r0, v, layer_m1, layer_0, e, zero=F(0), one=F(1), poly=False, src=None):
    """values psi(z+k b_1+(0,w)), 1<=k<=r0, |w|_1<=r0-k, from the layers -1 and 0 (v = V/eps)."""
    dd = d - 1
    W = {k: [w for w in product(range(-r0, r0 + 1), repeat=dd) if sum(map(abs, w)) <= r0 - max(k, 0)] for k in range(-1, r0 + 1)}
    psi = {(-1, w): layer_m1(w) for w in W[-1]}
    psi.update({(0, w): layer_0(w) for w in W[0]})
    for k in range(0, r0):
        for w in W[k + 1]:
            c = psi[(k, w)]
            if poly:
                val = padd(pmul([-v[(k, w)], F(1)], c), [-t for t in psi[(k - 1, w)]])
                for i in range(dd):
                    for s in (1, -1):
                        w2 = tuple(w[j] + (s if j == i else 0) for j in range(dd))
                        val = padd(val, [-t for t in psi[(k, w2)]])
            else:
                val = (e - v[(k, w)]) * c - psi[(k - 1, w)]
                for i in range(dd):
                    for s in (1, -1):
                        w2 = tuple(w[j] + (s if j == i else 0) for j in range(dd))
                        val -= psi[(k, w2)]
            if src and (k + 1, w) in src:
                val = padd(val, src[(k + 1, w)]) if poly else val + src[(k + 1, w)]
            psi[(k + 1, w)] = val
    return psi


bad = 0
for d in (1, 2, 3):
    for r0 in (1, 2, 3, 4) if d < 3 else (1, 2, 3):
        dd = d - 1
        o = (0,) * dd
        ws = [w for w in product(range(-r0, r0 + 1), repeat=dd) if sum(map(abs, w)) <= r0]
        v = {(k, w): rf() for k in range(r0) for w in ws}
        a, b = {w: rf() for w in ws}, {w: rf() for w in ws}
        e = rf()
        full = recursion(d, r0, v, a.get, b.get, e)
        p1, p2 = -v[(0, o)], (-v[(1, o)] if r0 > 1 else rf())
        v0 = dict(v); v0[(0, o)] = F(0); v0[(1, o)] = F(0)
        al = recursion(d, r0, v0, a.get, b.get, e)
        zp = lambda w: []
        Y1 = recursion(d, r0, v0, zp, zp, None, poly=True, src={(1, o): [F(1)]})
        Y2 = recursion(d, r0, v0, zp, zp, None, poly=True, src={(2, o): [F(1)]})
        A = {l: trim(Y1[(l, o)]) for l in range(1, r0 + 1)}
        B = {l: trim(Y2[(l, o)]) for l in range(1, r0 + 1)}
        ok = True
        for l in range(1, r0 + 1):
            rhs = al[(l, o)] + b[o] * ev(A[l], e) * p1 + (al[(1, o)] + b[o] * p1) * ev(B[l], e) * p2
            ok &= rhs == full[(l, o)]
            ok &= len(A[l]) == l and A[l][-1] == 1
            ok &= (B[l] == []) if l == 1 else (len(B[l]) == l - 1 and B[l][-1] == 1)
        # degrees off the axis
        for (k, w), pol in Y1.items():
            if k >= 1:
                ok &= len(trim(pol)) - 1 <= max(k - 1 - sum(map(abs, w)), -1)
        bad += not ok
        # (b) Lemma 10 for the m with r0 = ceil((m+1)/2)
        for m in (2 * r0 - 1, 2 * r0 - 2):
            if m < 1:
                continue
            es = [rf() for _ in range(m)]
            ka = [rf() for _ in range(m)]
            basis = {}
            for l in range(1, r0 + 1):
                basis[2 * l - 2] = (l, 0, pmul(A[l], A[l]))
                if l >= 2:
                    basis[2 * l - 3] = (l, 1, pmul(A[l], B[l]))
            assert sorted(basis) == list(range(2 * r0 - 1))
            P = [F(1)]
            for x in es[1:]:
                P = pmul(P, [-x, F(1)])
            rest = P + [F(0)] * (2 * r0 - 1 - len(P))
            co = {}
            for dg in range(2 * r0 - 2, -1, -1):
                l, i, pol = basis[dg]
                c = rest[dg] / pol[-1]
                assert pol[-1] == 1 and len(pol) == dg + 1
                co[(l, i)] = c
                rest = [rest[t] - (c * pol[t] if t < len(pol) else 0) for t in range(len(rest))]
            assert all(t == 0 for t in rest)
            k = {}
            for l in range(1, r0 + 1):
                k[(l, 0)] = sum(ka[j] * ev(A[l], es[j]) ** 2 for j in range(m))
                k[(l, 1)] = 2 * sum(ka[j] * ev(A[l], es[j]) * ev(B[l], es[j]) for j in range(m))
            lhs = ka[0]
            for x in es[1:]:
                lhs *= es[0] - x
            rhs = sum(c * k[(l, i)] / (2 if i else 1) for (l, i), c in co.items())
            good = lhs == rhs
            bad += not good
            # (c): second difference in p_1 of Phi(z + l b_1)
            sig = [rf() for _ in range(m)]
            lay = [({w: rf() for w in ws}, {w: rf() for w in ws}) for _ in range(m)]
            for l in range(1, r0 + 1):
                def Phi(q1, q2):
                    vv = dict(v); vv[(0, o)] = -q1; vv[(1, o)] = -q2
                    return sum(sig[j] * recursion(d, r0, vv, lay[j][0].get, lay[j][1].get, es[j])[(l, o)] ** 2 for j in range(m))
                q2 = rf()
                c2 = (Phi(F(1), q2) + Phi(F(-1), q2) - 2 * Phi(F(0), q2)) / 2
                Kl = sum(sig[j] * lay[j][1][o] ** 2 * (ev(A[l], es[j]) + ev(B[l], es[j]) * q2) ** 2 for j in range(m))
                c2b = (Phi(F(2), q2) + Phi(F(-2), q2) - 2 * Phi(F(0), q2)) / 8        # degree <= 2 in p_1
                good &= c2 == Kl and c2b == Kl
            bad += not good
        print(f"d={d} r0={r0}: (2.5), degrees and leading coefficients {'OK' if ok else 'FAIL'}; Lemma 10 and K_l for m = {2*r0-2 if r0 > 1 else ''} {2*r0-1}: {'OK' if good else 'FAIL'}")
print("failures:", bad)

# (d)
import math
worst = 0.0
P0 = 3.0
for _ in range(200000):
    s = 10 ** random.uniform(-3, 0)
    c = [random.gauss(0, 1) * 10 ** random.uniform(-3, 0) for _ in range(3)]
    if random.random() < 0.5:                       # near double zero
        x0 = random.uniform(-P0, P0)
        a = 10 ** random.uniform(-2, 0)
        c = [a * x0 * x0 + random.gauss(0, 1) * 1e-3, -2 * a * x0, a]
    kap = max(map(abs, c))
    t = kap * 10 ** random.uniform(-6, 0)
    # exact measure of {|p|<=P0, |P(p)|<=t}
    cuts = [-P0, P0]
    for lev in (t, -t):
        A, B, C = c[2], c[1], c[0] - lev
        if abs(A) > 1e-14:
            D = B * B - 4 * A * C
            if D > 0:
                cuts += [(-B + math.sqrt(D)) / (2 * A), (-B - math.sqrt(D)) / (2 * A)]
        elif B:
            cuts.append(-C / B)
    cuts = sorted(min(max(q, -P0), P0) for q in cuts)
    meas = sum(q2 - q1 for q1, q2 in zip(cuts, cuts[1:]) if abs(c[0] + c[1] * (q1 + q2) / 2 + c[2] * ((q1 + q2) / 2) ** 2) <= t)
    worst = max(worst, meas / math.sqrt(t / kap))
# Lagrange with three points of mutual distance >= l/3 in [-P0,P0]: |coefficients| <= t * 3*max(1,2P0,P0^2)/(l/3)^2
print(f"(d) P0 = {P0}: largest measure/(t/kappa)^(1/2) in 200000 tests {worst:.2f}; constant from the printed proof {3*math.sqrt(3*max(1, 2*P0, P0**2)):.2f}")
