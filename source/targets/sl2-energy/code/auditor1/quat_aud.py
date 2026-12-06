"""AUDITOR1 checks for CONSTRUCTOR.md Theorem C2 (cocompact analogue). Exact integer arithmetic.

B = (-1, m)_Q, O = Z<1, i, j, ij>, nrd(x) = x0^2 + x1^2 - m x2^2 - m x3^2,
iota(x) = [[x0 + sqrt(m) x2, -x1 + sqrt(m) x3], [x1 + sqrt(m) x3, x0 - sqrt(m) x2]], |iota x|_F^2 = 2(x0^2+x1^2+m x2^2+m x3^2).
Gamma_N = {x in O : nrd x = 1, |iota x|_F < N}.

1. Hilbert symbols (-1,m)_v at all places: B is a division algebra iff ramified somewhere; split at infinity iff m > 0.
2. Anisotropy of nrd on Z^4 in a box (consistency check of (Q3)).
3. Independent enumeration of Gamma_N and E(Gamma_N) (dict of sums); compare with code/constructor/qenergy.c output.
4. min over distinct gamma, gamma' in Gamma_N of |nrd(gamma - gamma')| >= 1  (the content of Lemma 7.1), and
   no three points of iota(Gamma_N) on a line (consequence: det(t g + (1-t) g') = 1 - t(1-t) nrd(g-g') is not == 1).
5. Symbolic: iota is a ring embedding with det(iota x) = nrd x and the Frobenius formula.
Run: python3 quat_aud.py
"""
import itertools
import math
from collections import Counter

import sympy as sp


def hilbert(a, b, p):
    """Hilbert symbol (a,b)_p for nonzero integers a,b; p prime or 'inf'."""
    if p == 'inf':
        return -1 if (a < 0 and b < 0) else 1

    def split(x):
        k = 0
        while x % p == 0:
            x //= p; k += 1
        return k, x
    al, u = split(a); be, v = split(b)
    if p == 2:
        eps = lambda t: ((t - 1)//2) % 2
        om = lambda t: ((t*t - 1)//8) % 2
        e = (eps(u)*eps(v) + al*om(v) + be*om(u)) % 2
        return -1 if e else 1
    leg = lambda t: pow(t % p, (p - 1)//2, p)
    sgn = lambda t: 1 if leg(t) == 1 else -1
    val = (-1)**(al*be*((p - 1)//2)) * sgn(u)**be * sgn(v)**al
    return val


def ramification(a, b):
    primes = sorted(set([2] + list(sp.primefactors(abs(a))) + list(sp.primefactors(abs(b)))))
    ram = [p for p in primes if hilbert(a, b, p) == -1]
    if hilbert(a, b, 'inf') == -1:
        ram.append('inf')
    return ram


def gamma_N(N, m):
    pts = []
    B = int(N/math.sqrt(2*m)) + 2
    A = int(N/math.sqrt(2)) + 2
    for x2 in range(-B, B + 1):
        for x3 in range(-B, B + 1):
            t = 1 + m*(x2*x2 + x3*x3)
            if 2*(t + m*(x2*x2 + x3*x3)) >= N*N:
                continue
            for x0 in range(-A, A + 1):
                r = t - x0*x0
                if r < 0:
                    continue
                y = math.isqrt(r)
                if y*y != r:
                    continue
                for x1 in ({y, -y}):
                    pts.append((x0, x1, x2, x3))
    return pts


def nrd(x, m):
    return x[0]**2 + x[1]**2 - m*x[2]**2 - m*x[3]**2


def energy(P):
    c = Counter()
    for p in P:
        for q in P:
            c[(p[0] + q[0], p[1] + q[1], p[2] + q[2], p[3] + q[3])] += 1
    return sum(v*v for v in c.values()), max(v for k, v in c.items() if k != (0, 0, 0, 0))


def symbolic(m):
    x = sp.symbols('x0:4'); y = sp.symbols('y0:4'); s = sp.sqrt(m)

    def iota(z):
        return sp.Matrix([[z[0] + s*z[2], -z[1] + s*z[3]], [z[1] + s*z[3], z[0] - s*z[2]]])

    def qmul(p, q):  # (-1,m): i^2=-1, j^2=m, ij=-ji, basis 1,i,j,k=ij; k^2 = -i^2 j^2 = m
        a0, a1, a2, a3 = p; b0, b1, b2, b3 = q
        # i j = k, j i = -k, i k = i i j = -j, k i = i j i = -i i j = j, j k = j i j = -i j j = -m i, k j = i j j = m i
        c0 = a0*b0 - a1*b1 + m*a2*b2 + m*a3*b3
        c1 = a0*b1 + a1*b0 - m*a2*b3 + m*a3*b2
        c2 = a0*b2 + a2*b0 - a1*b3 + a3*b1
        c3 = a0*b3 + a3*b0 + a1*b2 - a2*b1
        return (c0, c1, c2, c3)
    assert sp.simplify(iota(qmul(x, y)) - iota(x)*iota(y)) == sp.zeros(2, 2)
    assert sp.expand(iota(x).det() - nrd(x, m)) == 0
    fro = sum(e**2 for e in iota(x))
    assert sp.expand(fro - 2*(x[0]**2 + x[1]**2 + m*x[2]**2 + m*x[3]**2)) == 0
    print(f'OK  (-1,{m}): iota multiplicative, det iota = nrd, |iota x|_F^2 = 2(x0^2+x1^2+m x2^2+m x3^2)')


if __name__ == '__main__':
    for m in (3, 7):
        print(f'(-1,{m})_Q ramified at {ramification(-1, m)}  (division algebra, split at infinity)')
    print(f'(-1,2)_Q ramified at {ramification(-1, 2)}  (control: M_2(Q))')
    for m in (3, 7):
        symbolic(m)
        R = 25
        zeros = sum(1 for v in itertools.product(range(-R, R + 1), repeat=4) if any(v) and nrd(v, m) == 0)
        print(f'm={m}: nonzero x in [-{R},{R}]^4 with nrd x = 0: {zeros}')
    ref = {(3, 10): (132, 106788), (3, 20): (372, 1074708), (3, 40): (1428, 15802548),
           (7, 20): (100, 46212), (7, 40): (532, 1428660)}
    for (m, N), (n_ref, E_ref) in ref.items():
        P = gamma_N(N, m)
        E, rmax = energy(P)
        mind = min(abs(nrd(tuple(a - b for a, b in zip(p, q)), m)) for p, q in itertools.combinations(P, 2))
        print(f'm={m} N={N}: #Gamma_N={len(P)} (qenergy {n_ref}), E={E} (qenergy {E_ref}) match={len(P) == n_ref and E == E_ref}; '
              f'E/#^2={E/len(P)**2:.4f}; max_(M!=0) r={rmax}; min |nrd(g-g\')| over distinct pairs = {mind} (>=1 required)')
    # no three collinear points: g, g', g'' collinear => g''-g = t(g'-g); test exactly on the integer coordinates
    m, N = 3, 40
    P = gamma_N(N, m)
    S = set(P); cnt = 0
    for p, q in itertools.combinations(P, 2):
        d = tuple(b - a for a, b in zip(p, q))
        g = math.gcd(*d)
        step = tuple(x//g for x in d)
        for k in range(1, g):
            if tuple(a + k*s for a, s in zip(p, step)) in S:
                cnt += 1
    print(f'm=3 N=40: lattice points of Gamma_N strictly between two others on a line: {cnt} (0 expected)')
