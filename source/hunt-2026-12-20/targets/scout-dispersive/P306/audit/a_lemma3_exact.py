# Referee's check of Lemma 3 (P306), exact rational arithmetic, not the author's method.
# The author expands prod_eps |S W_eps|^2 with s_1..s_q as indeterminates (sympy).
# Here: R is computed as the NORM of |S V|^2 from the multiquadratic extension Q(x)(s_1,...,s_q), s_i^2 = 1-<x,y_i>^2,
# i.e. as the determinant of the 2^q x 2^q matrix of multiplication by |S V|^2 in the basis s^A, A subset of {1..q}.
# This number is in Q[x] by construction (no parity argument is used).  Checks, for d = 2, 3 and q = 1, 2, 3:
#  (i)  det = prod_{eps} |S W_eps|^2  (floating point, 60 digits, random points of the sphere)
#  (ii) on random rational great circles (1+t^2)^D R(x(t)) is a polynomial in t of degree <= 2D, D = (q+1)2^{q+1}
#       (interpolation at 2D+1 integers, tested at 6 further integers, all exact), and the degree D is attained or not
# (The printed lower bound R_* of the proof is tested in b_sublevel.py.)
import itertools, random, sys
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 60
random.seed(20261222)

def dot(a, b): return sum(p*q for p, q in zip(a, b))

def rational_unit(n):
    # rational point of S^{n-1}: inverse stereographic projection of a rational point
    u = [Fr(random.randint(-9, 9), random.randint(1, 7)) for _ in range(n-1)]
    m = 1+dot(u, u)
    v = [2*a/m for a in u]+[(m-2)/m]
    random.shuffle(v)
    return v

def det(M):
    # exact Gaussian elimination over Q
    M = [r[:] for r in M]; n = len(M); d = Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]; inv = 1/M[i][i]
        for r in range(i+1, n):
            f = M[r][i]*inv
            if f:
                for c in range(i, n): M[r][c] -= f*M[i][c]
    return d

def normR(x, ys, ks):
    """exact value of N(|S V|^2) at x (x need not be a unit vector: |x|^2 is NOT replaced by 1)"""
    q = len(ys); t = [dot(x, y) for y in ys]; s2 = [1-a*a for a in t]
    # vector-valued element S V = sum_j k_j (y_j - t_j x) prod_{i != j} s_i  ->  coefficients on masks full ^ (1<<j)
    full = (1 << q)-1
    vec = {full ^ (1 << j): [ks[j]*(yy-t[j]*xx) for yy, xx in zip(ys[j], x)] for j in range(q)}
    el = {}
    for a, va in vec.items():
        for b, vb in vec.items():
            c = dot(va, vb); common = a & b
            for i in range(q):
                if common >> i & 1: c *= s2[i]
            el[a ^ b] = el.get(a ^ b, 0)+c
    n = 1 << q
    M = [[Fr(0)]*n for _ in range(n)]
    for a, c in el.items():
        for b in range(n):                    # s^a * s^b = s^(a xor b) * prod_{a&b} s_i^2
            f = c
            for i in range(q):
                if (a & b) >> i & 1: f = f*s2[i]
            M[a ^ b][b] += f
    return det(M)

def prodR(x, ys, ks):
    q = len(ys); s = [mp.sqrt(1-mp.mpf(dot(x, y).numerator)**2/mp.mpf(dot(x, y).denominator)**2) for y in ys]
    X = [mp.mpf(a.numerator)/a.denominator for a in x]; P = mp.mpf(1)
    for eps in itertools.product((1, -1), repeat=q):
        w = [mp.mpf(0)]*len(X)
        for j, y in enumerate(ys):
            Y = [mp.mpf(a.numerator)/a.denominator for a in y]; tj = mp.fsum(p*r for p, r in zip(X, Y))
            c = eps[j]*ks[j]*mp.fprod(s[i] for i in range(q) if i != j)
            w = [ww+c*(yy-tj*xx) for ww, yy, xx in zip(w, Y, X)]
        P *= mp.fsum(a*a for a in w)
    return P

def orth_pair(n):
    # rational orthonormal pair: two columns of a product of rational Householder reflections
    a = rational_unit(n); e = [Fr(0)]*n; e[0] = Fr(1)
    v = [p-r for p, r in zip(a, e)]
    if dot(v, v) == 0: return orth_pair(n)
    H = lambda z: [zz-2*dot(v, z)/dot(v, v)*vv for zz, vv in zip(z, v)]
    b = [Fr(0)]+rational_unit(n-1) if n > 2 else [Fr(0), Fr(1)]
    return H(e), H(b)

def lagrange_check(vals, xs, deg):
    """vals at integer xs; True if they come from a polynomial of degree <= deg. Also returns the coefficient of t^deg."""
    n = deg+1
    dd = [Fr(v) for v in vals[:n]]                         # Newton divided differences
    for k in range(1, n):
        for i in range(n-1, k-1, -1): dd[i] = (dd[i]-dd[i-1])/(xs[i]-xs[i-k])
    def ev(t):
        r = dd[-1]
        for i in range(n-2, -1, -1): r = r*(t-xs[i])+dd[i]
        return r
    return all(ev(t) == v for t, v in zip(xs[n:], vals[n:])), dd[-1]

print("(i)+(ii)  norm from the multiquadratic field, exact")
for d in (2, 3):
    for q in (1, 2, 3):
        D = (q+1)*2**(q+1)
        for trial in range(2):
            ys = [rational_unit(d+1) for _ in range(q)]
            ks = [random.choice([-3, -2, -1, 1, 2, 3]) for _ in range(q)]
            err = 0
            for _ in range(3):
                x = rational_unit(d+1); a = normR(x, ys, ks); b = prodR(x, ys, ks)
                a = mp.mpf(a.numerator)/a.denominator
                err = max(err, abs(a-b)/max(abs(b), mp.mpf(10)**-30))
            u, v = orth_pair(d+1)
            assert dot(u, u) == 1 and dot(v, v) == 1 and dot(u, v) == 0
            xs = list(range(-D-3, D+4)); assert len(xs) == 2*D+7
            vals = []
            for t in xs:
                m = 1+Fr(t)**2; x = [((1-Fr(t)**2)*p+2*t*r)/m for p, r in zip(u, v)]
                vals.append(normR(x, ys, ks)*m**D)
            ok, top = lagrange_check(vals, xs, 2*D)
            # attained degree in the trigonometric sense: value of (1+t^2)^D R at t = i is 2^? * leading Fourier coefficient
            print("  d=%d q=%d k=%s  det = product over signs: rel. error %.1e;  degree <= D = %d on a random great circle (exact): %s"
                  % (d, q, ks, float(err), D, ok)); sys.stdout.flush()
