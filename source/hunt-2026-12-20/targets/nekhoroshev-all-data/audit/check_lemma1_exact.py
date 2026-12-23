#!/usr/bin/env python3
"""
Audit of Lemma 1 (normal form by differentiation by parts), exact arithmetic.

Independent of the constructor's scripts.  The identity (1.5) is checked order by order
(degree 3 and degree 5 in the amplitude) as an identity between formal polynomials.

A formal polynomial is a dict
    (plus, minus, e, a, b) -> Fraction
which stands for  coeff * lam^a * mu^b * exp(i*e*t) * prod h_p (p in plus) * prod conj(h_q) (q in minus),
plus and minus sorted tuples of integers.  No floating point is used.

What is computed here from scratch (NOT from the formulas of the claim):
  F_n    = [lam |u|^2 u + mu |u|^4 u]_n by convolution, u_n = exp(-i n^2 t - 2 i lam M t) h_n, M = sum |h_j|^2,
  i h_n' = -2 lam M h_n + exp(i n^2 t + 2 i lam M t) F_n .
The factor exp(2 i lam M t) cancels by gauge invariance (one more u than conj u), so it is not carried along.
Then D, g, v are formed as in the claim, i v' is computed by the product rule, and
  i v_n' + lam |v_n|^2 v_n - sum_res mu_{n1..n5} v v~ v v~ v
is expanded up to degree 5.  Lemma 1 is right iff the degree 3 and degree 5 parts vanish identically.

h is supported on a finite set S of modes; n runs over all modes that can appear.
"""
import sys, itertools
from fractions import Fraction as F
from collections import defaultdict

def add(P, key, c):
    if c == 0: return
    v = P.get(key, 0) + c
    if v == 0: P.pop(key, None)
    else: P[key] = v

def pmul(P, Q):
    R = {}
    for (p1, m1, e1, a1, b1), c1 in P.items():
        for (p2, m2, e2, a2, b2), c2 in Q.items():
            add(R, (tuple(sorted(p1 + p2)), tuple(sorted(m1 + m2)), e1 + e2, a1 + a2, b1 + b2), c1 * c2)
    return R

def padd(P, Q, s=1):
    R = dict(P)
    for k, c in Q.items(): add(R, k, s * c)
    return R

def pconj(P):
    # all coefficients are real here except the ones handled separately (we keep i outside)
    return {(m, p, -e, a, b): c for (p, m, e, a, b), c in P.items()}

def scal(P, c, da=0, db=0, de=0):
    return {(p, m, e + de, a + da, b + db): c * v for (p, m, e, a, b), v in P.items()}

def H(n, S):       # the polynomial h_n
    return {((n,), (), 0, 0, 0): F(1)} if n in S else {}

def run(S, verbose=True):
    S = sorted(set(S))
    # ---- i h_n' from the PDE, degree 3 and degree 5, directly by convolution
    X3 = defaultdict(dict)      # n -> polynomial (i h_n')_3
    for n1, n2, n3 in itertools.product(S, repeat=3):
        n = n1 - n2 + n3
        e = n * n - n1 * n1 + n2 * n2 - n3 * n3
        add(X3[n], (tuple(sorted((n1, n3))), (n2,), e, 1, 0), F(1))
    for n in S:                 # -2 lam M h_n
        for j in S:
            add(X3[n], (tuple(sorted((n, j))), (j,), 0, 1, 0), F(-2))
    X5 = defaultdict(dict)
    for n1, n2, n3, n4, n5 in itertools.product(S, repeat=5):
        n = n1 - n2 + n3 - n4 + n5
        e = n * n - n1 * n1 + n2 * n2 - n3 * n3 + n4 * n4 - n5 * n5
        add(X5[n], (tuple(sorted((n1, n3, n5))), tuple(sorted((n2, n4))), e, 0, 1), F(1))

    # check of (1.3), cubic part: i h_n'|_3 = -lam |h_n|^2 h_n + lam sum_{omega != 0}
    for n in list(X3):
        P = {}
        if n in S: add(P, ((n, n), (n,), 0, 1, 0), F(-1))
        for n1, n3 in itertools.product(S, repeat=2):
            n2 = n1 + n3 - n
            if n2 in S:
                om = 2 * (n - n1) * (n - n3)
                if om: add(P, (tuple(sorted((n1, n3))), (n2,), om, 1, 0), F(1))
        assert padd(P, X3[n], -1) == {}, ('(1.3) fails', n)

    # D as a trilinear form: D[A,Bbar,C]_n where A, B, C : mode -> polynomial
    def Dform(A, B, C, nlist=None):
        out = defaultdict(dict)
        for n1, P1 in A.items():
            for n2, P2 in B.items():
                P12 = pmul(P1, pconj(P2))
                for n3, P3 in C.items():
                    n = n1 - n2 + n3
                    om = 2 * (n - n1) * (n - n3)
                    if om == 0: continue
                    for k, c in pmul(P12, P3).items():
                        add(out[n], (k[0], k[1], k[2] + om, k[3], k[4]), c / om)
        return out

    h = {n: H(n, S) for n in S}
    D = Dform(h, h, h)

    # ---- i g' : i (d/dt) of h + lam D, degree 5 part
    #  i d/dt D = -(sum_{om != 0} e^{i om t} h h~ h) + D[ih',h~,h] - D[h, (ih')~, h] + D[h,h~,ih']   (since i conj(h') = -conj(i h'))
    X3n = {n: P for n, P in X3.items() if P}
    T1 = Dform(X3n, h, h); T2 = Dform(h, X3n, h); T3 = Dform(h, h, X3n)
    modes = set(X5) | set(T1) | set(T2) | set(T3) | set(D) | set(X3)

    # coefficients mu_{n1..n5} = mu + lam^2 c_{n1..n5}: my own list of the nine contributions
    def cc(n, t):
        n1, n2, n3, n4, n5 = t        # h_{n1} h~_{n2} h_{n3} h~_{n4} h_{n5}, sum = n
        def inv(m, a, b):              # 1/omega for h_a h~ h_b -> m,  omega = 2 (m-a)(m-b)
            w = 2 * (m - a) * (m - b)
            return F(1, w) if w else F(0)
        c = F(0)
        # 2|h_n|^2 D_n  -> ordered as (n, n, a, b, c): only if n1 = n2 = n
        if n1 == n and n2 == n: c += 2 * inv(n, n3, n5)
        # h_n^2 conj(D_n): h_n h~_a h_n h~_c h_b  with D_n = sum h_a h~_b h_c / omega
        if n1 == n and n3 == n: c += inv(n, n2, n4)
        # Q_{n1'} h~ h :  n1' = (n1,n2,n3)
        p = n1 - n2 + n3
        w = inv(n, p, n5)
        if w:
            if n1 == n2 == n3: c += -w              # diagonal term -|h|^2 h
            if 2 * (p - n1) * (p - n3): c += w
        # h Q~ h : middle = n2 - n3 + n4
        p = n2 - n3 + n4
        w = inv(n, n1, n5)
        if w:
            if n2 == n3 == n4: c += w               # minus times minus
            if 2 * (p - n2) * (p - n4): c += -w
        # h h~ Q
        p = n3 - n4 + n5
        w = inv(n, n1, p)
        if w:
            if n3 == n4 == n5: c += -w
            if 2 * (p - n3) * (p - n5): c += w
        return c

    maxc = F(0); bad3 = bad5 = 0; nres = 0
    # quintic part of v : W_n = sum_{Omega != 0} mu_{..}/Omega e^{i Omega t} h h~ h h~ h ;  i dW/dt = - sum_{Omega != 0} mu_.. e^{i Omega t}...
    # so the degree 5 part of i v' is  (i g')_5 - sum_{Omega != 0} mu_.. (..)
    # and Lemma 1 says that it equals  -lam (|v_n|^2 v_n)_5 + sum_{Omega = 0} mu_..(..)
    quint_all = defaultdict(dict)
    for t in itertools.product(S, repeat=5):
        n = t[0] - t[1] + t[2] - t[3] + t[4]
        Om = n * n - t[0]**2 + t[1]**2 - t[2]**2 + t[3]**2 - t[4]**2
        c = cc(n, t); maxc = max(maxc, abs(c))
        if Om == 0: nres += 1
        key = (tuple(sorted((t[0], t[2], t[4]))), tuple(sorted((t[1], t[3]))), Om)
        add(quint_all[n], key + (0, 1), F(1))
        add(quint_all[n], key + (2, 0), c)
    for n in modes | set(quint_all):
        lhs = dict(X5.get(n, {}))                                   # mu-part of i h'
        lhs = padd(lhs, scal(T1.get(n, {}), F(1), da=1))
        lhs = padd(lhs, scal(T2.get(n, {}), F(1), da=1), -1)
        lhs = padd(lhs, scal(T3.get(n, {}), F(1), da=1))
        # -lam |v_n|^2 v_n at degree 5, v = h + lam D + ...:   -lam^2 (2 |h_n|^2 D_n + h_n^2 conj D_n)
        rhs = {}
        if n in S:
            hn = h[n]; Dn = D.get(n, {})
            q = padd(scal(pmul(pmul(hn, pconj(hn)), Dn), F(2)), pmul(pmul(hn, hn), pconj(Dn)))
            rhs = padd(rhs, scal(q, F(-1), da=2))
        # everything of degree five (Omega = 0 on the right, Omega != 0 moved from the left with sign +)
        rhs = padd(rhs, quint_all.get(n, {}))
        if padd(lhs, rhs, -1) != {}: bad5 += 1
        # degree 3:  i h'_3 - lam sum_{om != 0} = -lam |h_n|^2 h_n  (checked above through (1.3))
    k = 0
    for s in S:
        for r in S:
            import math
            k = math.gcd(k, abs(s - r))
    k = math.gcd(k, *[abs(s) for s in S]) if S else 1
    if verbose:
        print('S =', S, '| k =', k, '| modes checked', len(modes | set(quint_all)), '| ordered resonant 5-tuples in S^5:', nres,
              '| degree-5 mismatches:', bad5, '| max |c| * k^2 =', maxc * k * k, '(claim: <= 5)')
    return bad5, maxc * k * k

if __name__ == '__main__':
    tests = [
        [0, 1], [0, 1, -1], [0, 1, 2], [0, 3, -2, 6], [0, 3, -2, 6, 7],
        [0, 4, -3, 12, 13], [0, 8, -6, 24, 26], [1, -1, 2, -2], [2, -2, 16, -16, -8, 8],
        [-5, -1, 0, 3, 4, 9], [0, 14, -10, 35, 39],
    ]
    tot = 0; m = F(0)
    for S in tests:
        b, c = run(S); tot += b; m = max(m, c)
    print('TOTAL mismatches', tot, '| largest |c| k^2 seen', m)
