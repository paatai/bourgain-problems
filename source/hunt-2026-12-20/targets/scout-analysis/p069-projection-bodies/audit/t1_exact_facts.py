# Audit of P069 CONSTRUCTOR.md: exact (rational) checks of (F1), (F3), (1.1), Lemma 1, the identity
# V(K,..,K,Pi^2 K) = |Pi K|, and of the product step n=3 -> n=4,5.
# Everything is computed from vertices: facets by brute force, projections by an exact planar hull.
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd
import random

def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def primitive(w):
    """primitive integer vector in direction w (rational w), and factor c>0 with w = c * primitive"""
    den = 1
    for x in w:
        den = den * Fr(x).denominator // gcd(den, Fr(x).denominator)
    v = [int(Fr(x) * den) for x in w]
    g = 0
    for x in v: g = gcd(g, abs(x))
    return tuple(x // g for x in v), Fr(g, den)

def hull2(pts):
    pts = sorted(set(pts))
    def half(ps):
        h = []
        for p in ps:
            while len(h) > 1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1]) - (h[-1][1]-h[-2][1])*(p[0]-h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h
    a, b = half(pts), half(pts[::-1])
    return a[:-1] + b[:-1]

def area2(pts):
    h = hull2(pts)
    return abs(sum(h[i][0]*h[(i+1) % len(h)][1] - h[(i+1) % len(h)][0]*h[i][1] for i in range(len(h)))) / Fr(2)

def facets(V):
    """dict primitive normal -> (area / |normal|, support value), from the vertices V of a polytope in R^3"""
    V = list(set(V)); out = {}
    for a, b, c in combinations(V, 3):
        n = cross(sub(b, a), sub(c, a))
        if n == (0, 0, 0): continue
        n, _ = primitive(n)
        for s in (1, -1):
            m = tuple(s*x for x in n)
            if m in out: continue
            t = dot(m, a)
            if all(dot(m, v) <= t for v in V):
                F = [v for v in V if dot(m, v) == t]
                i = max(range(3), key=lambda k: abs(m[k]))          # drop coordinate i
                A = area2([tuple(v[k] for k in range(3) if k != i) for v in F])
                out[m] = (A / abs(m[i]), t)                         # area = A*|m|/|m_i|
    return out

def volume(F):   # (1/3) sum h * area, homogeneous version
    return sum(Fr(t) * a for (a, t) in F.values()) / 3

def h_proj(V, u):
    """|K | u^perp| * |u|, straight from the projected polygon"""
    i = max(range(3), key=lambda k: abs(u[k]))
    P = [tuple(v[k] - v[i]*Fr(u[k])/u[i] for k in range(3) if k != i) for v in V]
    return area2(P) * abs(u[i])

def half(F):
    """facet vectors a_i = s_i u_i (one of each pair +-)"""
    H = []
    for n, (a, t) in F.items():
        if n > tuple(-x for x in n):
            H.append(tuple(a*x for x in n))
    return H

def h_zon(A, u): return sum(abs(dot(a, u)) for a in A)

def zon_vertices(A):
    """all sign sums (superset of the vertex set)"""
    return list({tuple(sum(s*a[k] for s, a in zip(S, A)) for k in range(3)) for S in product((1, -1), repeat=len(A))})

def zon_facets(A):
    """facets of sum [-a,a] from ALL sign sums (exact; integers after clearing denominators)"""
    L = 1
    for a in A:
        for x in a: L = L * Fr(x).denominator // gcd(L, Fr(x).denominator)
    B = [tuple(int(x*L) for x in a) for a in A]
    F = facets(zon_vertices(B))
    return {n: (a / L**2, Fr(t) / L) for n, (a, t) in F.items()}

def cross_measure(A):
    """push-forward of S_K x S_K under the cross product, as dict primitive normal -> mass/|normal|"""
    M = {}
    S = [a for a in A] + [tuple(-x for x in a) for a in A]
    for a in S:
        for b in S:
            w = cross(a, b)
            if w == (0, 0, 0): continue
            n, c = primitive(w)
            M[n] = M.get(n, 0) + c
    return M

def sym(P): return list({p for q in P for p in (q, tuple(-x for x in q))})

bodies = {
 "octahedron": sym([(1,0,0),(0,1,0),(0,0,1)]),
 "box 1x2x3": [tuple(a*b for a,b in zip(s,(1,2,3))) for s in product((1,-1), repeat=3)],
 "prism over hexagon": [(x,y,z) for (x,y) in [(2,0),(1,2),(-1,2),(-2,0),(-1,-2),(1,-2)] for z in (1,-1)],
 "cut cube": sym([(2,2,1),(2,1,2),(1,2,2),(2,-2,2),(2,2,-2),(-2,2,2)]),
 "random 1": sym([(3,1,-2),(1,-4,1),(-2,2,5),(4,3,1)]),
 "random 2": sym([(5,1,0),(1,-4,2),(-2,3,4),(2,3,-3)]),
}
rnd = random.Random(1)
print("body                 facets |K|      F1(direct proj)  Lemma1(vertices of Pi K)  V(K,K,Pi2K)=|PiK|   P(K)        P(PiK)")
for name, V in bodies.items():
    F = facets(V); A = half(F)
    ok1 = all(h_proj(V, u) == h_zon(A, u) for u in [tuple(rnd.randint(-9, 9) or 1 for _ in range(3)) for _ in range(25)])
    FZ = zon_facets(A)
    M = cross_measure(A)
    direct = {n: a for n, (a, t) in FZ.items()}
    ok2 = (direct == M)
    # support values of Pi K from (F1) must agree with those of the hull
    ok2 &= all(t == h_zon(A, n) for n, (a, t) in FZ.items())
    vK, vZ = volume(F), volume(FZ)
    A2 = half(FZ)                                                        # Pi^2 K = sum [-b,b]
    mixed = sum(a * h_zon(A2, n) for n, (a, t) in F.items()) / Fr(3)     # (1/3) int h_{Pi^2 K} dS_K
    ok3 = (mixed == vZ)
    # P(Pi K) = |Pi^2 K| / |Pi K|^2,  |sum [-b,b]| = 8 sum |det|
    v2 = 8 * sum(abs(dot(a, cross(b, c))) for a, b, c in combinations(A2, 3))
    v1 = 8 * sum(abs(dot(a, cross(b, c))) for a, b, c in combinations(A, 3))
    assert v1 == vZ
    P0, P1 = vZ / vK**2, v2 / vZ**2
    print("%-20s %4d  %-8s %-16s %-25s %-20s %-11.6f %-11.6f %s" % (name, len(F), vK, ok1, ok2, ok3, float(P0), float(P1), "P(PiK)<P(K)" if P1 < P0 else ("equal" if P1 == P0 else "INCREASES!")))

# (F3) and (1.1): S Pi^k K = Pi^k(S'K).  T -> |det T| T^{-t} must be inverted exactly; use S whose determinant is a square
def matvec(T, v): return tuple(dot(r, v) for r in T)
def det3(T): return dot(T[0], cross(T[1], T[2]))
def cof(T):   # |det T| T^{-t} (rows)
    d = det3(T); s = 1 if d > 0 else -1
    C = [cross(T[1], T[2]), cross(T[2], T[0]), cross(T[0], T[1])]
    return [tuple(s*x for x in r) for r in C]
T = [(2,1,0),(-1,3,1),(0,2,-1)]
V = bodies["random 1"]; F = facets(V); A = half(F)
TV = [matvec(T, v) for v in V]; ATV = half(facets(TV)); R = cof(T)
Zs = lambda A: {tuple(a) if tuple(a) > tuple(-x for x in a) else tuple(-x for x in a) for a in A}
print("(F3) Pi(TK) = |det T| T^{-t} Pi K, exact:", Zs(ATV) == Zs([matvec(R, a) for a in A]))
# inverse formula of (1.1): T = |det R|^{1/2} R^{-t};  |det R| = det(T)^2, so the root is rational
d = det3(R); Rinvt = [tuple(Fr(x)/d for x in r) for r in [cross(R[1],R[2]), cross(R[2],R[0]), cross(R[0],R[1])]]
root = abs(det3(T)); back = [tuple(root*x for x in r) for r in Rinvt]
sgn = 1 if det3(T) > 0 else -1
print("(1.1) inverse of T -> |det T|T^{-t} is R -> |det R|^{1/(n-1)} R^{-t}:", back == [tuple(Fr(x) for x in r) for r in T], " |det R| = |det T|^{n-1}:", abs(det3(R)) == abs(det3(T))**2)

# product step: B = K x [-1,1]^j.  Facet vectors of B in R^{3+j}; zonotope volume 2^n sum |det|
def detn(M):
    M = [list(map(Fr, r)) for r in M]; n = len(M); d = Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i] != 0), None)
        if p is None: return Fr(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i]/M[i][i]
            if f:
                M[r] = [x - f*y for x, y in zip(M[r], M[i])]
    return d
for name in ("octahedron", "cut cube", "random 1"):
    F = facets(bodies[name]); A = half(F); vK = volume(F)
    P3 = 8*sum(abs(dot(a, cross(b, c))) for a, b, c in combinations(A, 3)) / vK**2
    for j in (1, 2):
        n = 3 + j; vol = vK * 2**j
        # facets of K x W: F x W with (n-1)-volume |F| 2^j and normal (u,0); K x (face of W) with volume |K| 2^{j-1}, normal +-e_{3+i}
        G = [tuple(x*2**j for x in a) + (0,)*j for a in A] + [(0,0,0) + tuple(vK*2**(j-1) if i == l else 0 for i in range(j)) for l in range(j)]
        vP = 2**n * sum(abs(detn(M)) for M in combinations(G, n))
        # direct check of one support value: projection of K x W along e_{3+1} is K x [-1,1]^{j-1}
        hdir = sum(abs(g[3]) for g in G)
        print("n=%d, %-10s: P(K x W)/P(K) = %s (claimed 2^j = %d);  h_Pi(e_4) = %s, |K|2^(j-1) = %s" % (n, name, (vP/vol**(n-1))/P3, 2**j, hdir, vK*2**(j-1)))
