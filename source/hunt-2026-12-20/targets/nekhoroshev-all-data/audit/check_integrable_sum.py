#!/usr/bin/env python3
"""
Audit of Lemma 1, second exact test: integrability of the cubic equation.

For mu = 0 the equation is the integrable cubic NLS.  Then the sum of the coefficients
c_{n1..n5} of Lemma 1 over all orderings of a NON-TRIVIAL resonance {p1,p2,p3} <-> {q1,q2,q3}
of degree six has to vanish (otherwise the cubic equation would exchange energy on the time
scale rho^-4).  This tests the nine contributions and their signs in the proof of Lemma 1.

The coefficients are written down again from the text of the proof (section 1.3), for the
output mode n = q3 of the resonance.  Exact rational arithmetic, own code.
"""
import itertools
from fractions import Fraction as F

def inv(m, a, b):                       # 1/omega for h_a conj(h) h_b -> m
    w = 2 * (m - a) * (m - b)
    return F(1, w) if w else F(0)

def c(n, t):
    n1, n2, n3, n4, n5 = t
    r = F(0)
    if n1 == n == n2: r += 2 * inv(n, n3, n5)            # 2 |h_n|^2 D_n
    if n1 == n == n3: r += inv(n, n2, n4)                # h_n^2 conj(D_n)
    p = n1 - n2 + n3; w = inv(n, p, n5)                  # Q_{n1} conj(h) h
    if w: r += w * ((1 if 2 * (p - n1) * (p - n3) else 0) - (1 if n1 == n2 == n3 else 0))
    p = n2 - n3 + n4; w = inv(n, n1, n5)                 # - h conj(Q_{n2}) h
    if w: r -= w * ((1 if 2 * (p - n2) * (p - n4) else 0) - (1 if n2 == n3 == n4 else 0))
    p = n3 - n4 + n5; w = inv(n, n1, p)                  # h conj(h) Q_{n3}
    if w: r += w * ((1 if 2 * (p - n3) * (p - n5) else 0) - (1 if n3 == n4 == n5 else 0))
    return r

def total(P, Q2, n):
    s = F(0); cnt = 0
    for a in set(itertools.permutations(P)):
        for b in set(itertools.permutations(Q2)):
            s += c(n, (a[0], b[0], a[1], b[1], a[2])); cnt += 1
    return s, cnt

if __name__ == '__main__':
    # 1. all non-trivial resonances with modes in [-J, J]
    J = 14
    R = range(-J, J + 1)
    bykey = {}
    for P in itertools.combinations_with_replacement(R, 3):
        bykey.setdefault((sum(P), sum(x * x for x in P)), []).append(P)
    nres = bad = 0; largest = F(0)
    for key, L in bykey.items():
        for P in L:
            for Q in L:
                if P == Q: continue
                for n in set(Q):
                    Q2 = list(Q); Q2.remove(n)
                    s, cnt = total(P, Q2, n)
                    nres += 1
                    if s != 0: bad += 1
                    largest = max(largest, max(abs(c(n, (a[0], b[0], a[1], b[1], a[2])))
                                               for a in set(itertools.permutations(P)) for b in set(itertools.permutations(Q2))))
    print('non-trivial resonances (P -> Q, output n) with |modes| <=', J, ':', nres, '| symmetrised lambda^2-coefficient not zero:', bad,
          '| largest single |c|:', largest)
    # 2. the resonance of the claim, periodic and translated
    for (z, xi, q) in [(F(0), F(3), 1), (F(0), F(4), 1), (F(0), F(7, 2), 2), (F(0), F(16, 5), 5), (F(0), F(100), 1),
                       (F(1, 2), F(9, 2), 2), (F(1, 3), F(10, 3), 3), (F(1, 10), F(31, 10), 10)]:
        K = q * q
        x0, x1, x2, m = (int(K * v) for v in (z, xi + z, 1 - xi + z, xi * xi - xi + z))
        N = m + K
        s, cnt = total((m, x1, x2), (x0, x0), N)
        cs = [c(N, (a[0], x0, a[1], x0, a[2])) for a in itertools.permutations((m, x1, x2))]
        print('zeta', z, 'xi', xi, 'K', K, 'modes', (x0, x1, x2, m, '->', N), 'orderings', cnt, 'sum of c =', s, ' max |c| =', max(map(abs, cs)))
