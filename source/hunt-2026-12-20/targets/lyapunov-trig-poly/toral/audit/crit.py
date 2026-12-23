"""Exact test of the criterion (c) and of the conditions (b). Auditor's own program.

Everything is exact: comparisons of k.v^u and k.v^s are done in Q(sqrt D), D = (tr A)^2 - 4, and the
linear algebra is over Q (python-flint).

A potential is a dict {(k1,k2): rational coefficient} with c_{-k} = c_k (even real functions), or with
Gaussian rational coefficients given as pairs (re, im) and c_{-k} = conj(c_k).

The equation is  lambda f U + eps (U o A + U o A^{-1}) = E U.
(U o A) has the coefficient U_{kappa A^{-1}} at kappa; frequencies are row vectors.
"""
from fractions import Fraction as Fr
from math import isqrt
import flint
from flint import fmpq, fmpq_mat, fmpq_poly


class Q2:
    """p + q sqrt(D) with rational p, q."""
    __slots__ = ("p", "q", "D")

    def __init__(self, p, q, D):
        self.p, self.q, self.D = Fr(p), Fr(q), D

    def __add__(s, o):
        return Q2(s.p + o.p, s.q + o.q, s.D)

    def __sub__(s, o):
        return Q2(s.p - o.p, s.q - o.q, s.D)

    def __neg__(s):
        return Q2(-s.p, -s.q, s.D)

    def __mul__(s, o):
        return Q2(s.p * o.p + s.D * s.q * o.q, s.p * o.q + s.q * o.p, s.D)

    def sign(s):
        p, q = s.p, s.q
        if q == 0:
            return (p > 0) - (p < 0)
        if p == 0:
            return (q > 0) - (q < 0)
        if p > 0 and q > 0:
            return 1
        if p < 0 and q < 0:
            return -1
        c = p * p - q * q * s.D
        if p > 0:
            return 1 if c > 0 else -1
        return -1 if c > 0 else 1

    def __lt__(s, o):
        return (s - o).sign() < 0

    def __le__(s, o):
        return (s - o).sign() <= 0

    def __abs__(s):
        return s if s.sign() >= 0 else -s

    def __float__(s):
        return float(s.p) + float(s.q) * s.D ** 0.5


class Aut:
    def __init__(self, a, b, c, d):
        assert a * d - b * c == 1 and abs(a + d) >= 3
        self.m = (a, b, c, d)
        self.t = a + d
        self.sigma = 1 if self.t > 0 else -1
        self.D = self.t * self.t - 4
        self.absmu = Q2(Fr(abs(self.t), 2), Fr(1, 2), self.D)
        self.one = Q2(1, 0, self.D)

    def u(self, k):
        """k . v^u with v^u = (b, mu - a)."""
        a, b, c, d = self.m
        return Q2(k[0] * b - k[1] * a + Fr(k[1]) * self.t / 2, Fr(k[1]) * self.sigma / 2, self.D)

    def s(self, k):
        """k . v^s with v^s = (b, 1/mu - a)."""
        a, b, c, d = self.m
        return Q2(k[0] * b - k[1] * a + Fr(k[1]) * self.t / 2, -Fr(k[1]) * self.sigma / 2, self.D)

    def fwd(self, k):
        a, b, c, d = self.m
        return (k[0] * a + k[1] * c, k[0] * b + k[1] * d)

    def bwd(self, k):
        a, b, c, d = self.m
        return (k[0] * d - k[1] * c, -k[0] * b + k[1] * a)

    def solve_minus(self, k, sg, inverse=False):
        """k (sg A - I)^{-1}, or k (sg A^{-1} - I)^{-1}."""
        a, b, c, d = self.m
        if inverse:
            a, b, c, d = d, -b, -c, a
        p, q, r, s = sg * a - 1, sg * b, sg * c, sg * d - 1
        det = p * s - q * r
        return (Fr(k[0] * s - k[1] * r, det), Fr(-k[0] * q + k[1] * p, det))


def extremes(A, f):
    keys = [k for k, c in f.items() if c != 0]
    ku = keys[0]
    ks = keys[0]
    for k in keys[1:]:
        if A.u(ku) < A.u(k):
            ku = k
        if A.s(ks) < A.s(k):
            ks = k
    return ku, ks


def in_lattice(A, k):
    r = A.solve_minus(k, A.sigma)          # k (sigma A - I)^{-1} integral?
    return r[0].denominator == 1 and r[1].denominator == 1


def cond_b(A, f, lam=1):
    """The conditions in (b), for rational real coefficients. Returns a dict."""
    ku, ks = extremes(A, f)
    wu, ws = A.u(ku), A.s(ks)
    out = {"ku": ku, "ks": ks}
    out["mod"] = abs(lam * f[ku]) == 1 and abs(lam * f[ks]) == 1
    out["ineq1"] = abs(A.s(ku)) * A.absmu <= ws
    out["ineq2"] = abs(A.u(ks)) * A.absmu <= wu
    m = (ks[0] - ku[0], ks[1] - ku[1])
    p = (ks[0] + ku[0], ks[1] + ku[1])
    out["latt"] = in_lattice(A, m) or in_lattice(A, p)
    if A.t > 0:
        out["pos"] = f[ku] == f[ks] and in_lattice(A, (2 * ku[0], 2 * ku[1]))
    else:
        out["pos"] = True
    out["all"] = all(out[x] for x in ("mod", "ineq1", "ineq2", "latt", "pos"))
    return out


def box(A, ku, ks, slack=Fr(1), cosets=None):
    """All kappa in +-kappa_0 + Z^2 with |kappa.v^u| <= slack*w_u/(|mu|-1), same for v^s. Exact."""
    k0 = A.solve_minus(ku, A.sigma)
    wu, ws = A.u(ku), A.s(ks)
    m1 = A.absmu - A.one
    if cosets is None:
        cosets = {(k0[0] % 1, k0[1] % 1), (-k0[0] % 1, -k0[1] % 1)}
    # k from (k.v^u, k.v^s): k2 = (u - s)/(sigma sqrt D), k1 = ((u+s)/2 - k2 (t/2 - a))/b
    a, b, c, d = A.m
    Bu = float(slack) * float(wu) / float(m1) + 1e-9
    Bs = float(slack) * float(ws) / float(m1) + 1e-9
    k2max = (Bu + Bs) / A.D ** 0.5
    k1max = ((Bu + Bs) / 2 + k2max * abs(A.t / 2 - a)) / abs(b)
    res = []
    n1, n2 = int(k1max) + 2, int(k2max) + 2
    for (r1, r2) in cosets:
        for i in range(-n1, n1 + 1):
            for j in range(-n2, n2 + 1):
                k = (r1 + i, r2 + j)
                if abs(A.u(k)) * m1 <= wu * Q2(slack, 0, A.D) and abs(A.s(k)) * m1 <= ws * Q2(slack, 0, A.D):
                    res.append(k)
    return sorted(set(res))


def nullspace(M):
    """Basis (columns) of the kernel of a fmpq_mat."""
    R, r = M.rref()
    n = M.ncols()
    piv = []
    row = 0
    for j in range(n):
        if row < r and R[row, j] != 0:
            piv.append(j)
            row += 1
    free = [j for j in range(n) if j not in piv]
    B = fmpq_mat(n, len(free))
    for c, j in enumerate(free):
        B[j, c] = fmpq(1)
        for i, pj in enumerate(piv):
            B[pj, c] = -R[i, j]
    return B


def solve_left_inverse(V, W):
    """X with V X = W, V of full column rank (exists by construction)."""
    n, k = V.nrows(), V.ncols()
    l = W.ncols()
    M = fmpq_mat(n, k + l)
    for i in range(n):
        for j in range(k):
            M[i, j] = V[i, j]
        for j in range(l):
            M[i, k + j] = W[i, j]
    R, r = M.rref()
    X = fmpq_mat(k, l)
    for i in range(k):
        assert R[i, i] == 1
        for j in range(l):
            X[i, j] = R[i, k + j]
    for i in range(k, n):
        for j in range(l):
            assert R[i, k + j] == 0, "not in the span"
    return X


def energies(A, f, lam, eps, G=None):
    """Characteristic polynomial of the map U -> lam f U + eps(UoA + UoA^{-1}) on the largest invariant
    subspace of {U : frequencies in G}, no output outside of G. Its real roots are the energies.
    Returns (dim, fmpq_poly charpoly, basis matrix, G)."""
    ku, ks = extremes(A, f)
    if G is None:
        G = box(A, ku, ks)
    idx = {k: i for i, k in enumerate(G)}
    n = len(G)
    ext = {}
    ent = []
    for j, kap in enumerate(G):
        def put(k, v):
            if k in idx:
                ent.append((0, idx[k], j, v))
            else:
                if k not in ext:
                    ext[k] = len(ext)
                ent.append((1, ext[k], j, v))
        for k, c in f.items():
            if c != 0:
                put((kap[0] + k[0], kap[1] + k[1]), Fr(lam) * Fr(c))
        put(A.fwd(kap), Fr(eps))
        put(A.bwd(kap), Fr(eps))
    B0 = fmpq_mat(n, n)
    B1 = fmpq_mat(max(1, len(ext)), n)
    for w, i, j, v in ent:
        M = B0 if w == 0 else B1
        M[i, j] = M[i, j] + fmpq(v.numerator, v.denominator)
    V = nullspace(B1)
    while V.ncols() > 0:
        # {y : B0 V y in span V}
        W = B0 * V
        k = V.ncols()
        M = fmpq_mat(n, 2 * k)
        for i in range(n):
            for j in range(k):
                M[i, j] = W[i, j]
                M[i, k + j] = -V[i, j]
        N = nullspace(M)
        Y = fmpq_mat(k, N.ncols())
        for i in range(k):
            for j in range(N.ncols()):
                Y[i, j] = N[i, j]
        if N.ncols() == k:
            break
        if N.ncols() == 0:
            V = fmpq_mat(n, 0)
            break
        V = V * Y
    if V.ncols() == 0:
        return 0, fmpq_poly([1]), V, G
    X = solve_left_inverse(V, B0 * V)
    return V.ncols(), X.charpoly(), V, G


def real_roots(poly):
    """Real roots (floats) and the factorization over Q."""
    num = poly.numer()
    _, fac = num.factor()
    out = []
    for g, e in fac:
        for z, m in g.complex_roots():
            if z.imag == 0 or abs(float(z.imag.mid())) < 1e-25:
                out.append((float(z.real.mid()), str(g)))
    return sorted(out)


def zeros(A, f, lam=1):
    """List of (eps, E, factor) for which (c) has a solution."""
    res = []
    for eps in (1, -1):
        dim, cp, V, G = energies(A, f, lam, eps)
        if dim:
            for E, g in real_roots(cp):
                res.append((eps, E, g))
    return res


def cosines(terms):
    """terms: {k: c} -> sum over k of c (e(k.x) + e(-k.x)); constants are given as key (0,0)."""
    f = {}
    for k, c in terms.items():
        if k == (0, 0):
            f[k] = Fr(c)
        else:
            f[k] = f.get(k, 0) + Fr(c)
            f[(-k[0], -k[1])] = f.get((-k[0], -k[1]), 0) + Fr(c)
    return {k: c for k, c in f.items() if c != 0}


if __name__ == "__main__":
    cat = Aut(2, 1, 1, 1)
    v = cosines({(1, 0): 1, (0, 1): 1, (2, 1): 1, (3, 2): 1})
    print("cat map, v of (1.7) of the paper:", cond_b(cat, v))
    print("   zeros:", zeros(cat, v), "|Gamma_0| =", len(box(cat, *extremes(cat, v))))
    c1 = cosines({(1, 0): 1})
    print("cat map, 2cos 2 pi x_1:", cond_b(cat, c1), zeros(cat, c1))
    B = Aut(2, 1, 3, 2)
    g = cosines({(1, 1): 1, (1, -1): 1})
    print("A=(2,1;3,2), 4cos cos:", cond_b(B, g), zeros(B, g))
    h = cosines({(2, 1): 1, (1, -1): 1})
    print("A=(2,1;3,2), 2cos(2x1+x2)+2cos(x1-x2):", cond_b(B, h), zeros(B, h))
