# All zeros of the Lyapunov exponent of V_x(j) = f(A^j x) for a real trigonometric polynomial f on T^2 and a hyperbolic
# A in SL_2(Z), by the finite criterion of P334_TORAL_THEOREM.tex, Theorem 3(c):
#   L(E) = 0  <=>  U(Ax) + U(A^{-1}x) = eps (E - f(x)) U(x), eps = +-1, has a solution U != 0 in a finite-dimensional space.
# f = {(k1,k2): c_k} with c_{-k} = conj(c_k); A = (a,b,c,d), row-major.  Floating point linear algebra: no part of any proof.
import math
import numpy as np
from fractions import Fraction as Fr

def rmul(k, A):
    a, b, c, d = A
    return (k[0]*a + k[1]*c, k[0]*b + k[1]*d)

def real(half):
    """symmetrize: {k: c} -> {k: c, -k: conj c}"""
    g = {}
    for k, c in half.items():
        g[k] = g.get(k, 0) + c
        if k != (0, 0): g[(-k[0], -k[1])] = g.get((-k[0], -k[1]), 0) + np.conj(c)
    return g

def data(A, f):
    a, b, c, d = A
    assert a*d - b*c == 1 and abs(a + d) >= 3
    t = a + d; sg = 1 if t > 0 else -1
    mu = (t + sg*math.sqrt(t*t - 4))/2
    vu, vs = (b, mu - a), (b, 1/mu - a)
    dot = lambda k, v: float(k[0])*v[0] + float(k[1])*v[1]
    K = [k for k in f if k != (0, 0) and f[k] != 0]
    ku = max(K, key=lambda k: dot(k, vu)); ks = max(K, key=lambda k: dot(k, vs))
    B = (sg*a - 1, sg*b, sg*c, sg*d - 1); det = B[0]*B[3] - B[1]*B[2]      # sigma A - I
    inv = (Fr(B[3], det), Fr(-B[1], det), Fr(-B[2], det), Fr(B[0], det))
    return dict(t=t, sg=sg, mu=mu, vu=vu, vs=vs, dot=dot, ku=ku, ks=ks, wu=dot(ku, vu), ws=dot(ks, vs), k0=rmul(ku, inv), k0s=rmul(ks, inv))

def necessary(A, f):
    """the conditions of Theorem 3(b) at lambda = 1; [] if all hold"""
    D = data(A, f); dot = D['dot']; ku, ks = D['ku'], D['ks']; m = abs(D['mu']); bad = []
    if abs(abs(f[ku]) - 1) > 1e-12 or abs(abs(f[ks]) - 1) > 1e-12: bad.append('modulus')
    if abs(dot(ku, D['vs'])) > D['ws']/m*(1 + 1e-9): bad.append('inequality s')
    if abs(dot(ks, D['vu'])) > D['wu']/m*(1 + 1e-9): bad.append('inequality u')
    z = lambda p: all(x.denominator == 1 for x in p)
    p, q = D['k0'], D['k0s']
    if not (z((p[0] + q[0], p[1] + q[1])) or z((p[0] - q[0], p[1] - q[1]))): bad.append('lattice')
    if D['t'] > 0:
        if abs(f[ku] - f[ks]) > 1e-12: bad.append('sign')
        if not z((2*p[0], 2*p[1])): bad.append('2k_u')
    return bad

def zeros(A, f, skip=False, tol=1e-7):
    """list of (eps, E). skip=True: do not use the necessary conditions, only the linear algebra"""
    if not skip and necessary(A, f): return []
    D = data(A, f); dot = D['dot']; vu, vs, m = D['vu'], D['vs'], abs(D['mu'])
    Mu, Ms = D['wu']/(m - 1), D['ws']/(m - 1)
    k0 = D['k0']; cos = [k0] if D['t'] > 0 else [k0, (-k0[0], -k0[1])]
    # bounding rectangle of the parallelogram |k.vu| <= Mu, |k.vs| <= Ms
    M = np.array([vu, vs], float).T; Mi = np.linalg.inv(M)              # (k.vu, k.vs) = k M
    b1 = Mu*abs(Mi[0, 0]) + Ms*abs(Mi[1, 0]); b2 = Mu*abs(Mi[0, 1]) + Ms*abs(Mi[1, 1])
    G = set()
    for C in cos:
        r = (C[0] - math.floor(C[0]), C[1] - math.floor(C[1]))
        for i in range(-int(b1) - 2, int(b1) + 3):
            for j in range(-int(b2) - 2, int(b2) + 3):
                k = (r[0] + i, r[1] + j)
                if abs(dot(k, vu)) <= Mu*(1 + 1e-9) and abs(dot(k, vs)) <= Ms*(1 + 1e-9): G.add(k)
    G = sorted(G); n = len(G); idx = {k: i for i, k in enumerate(G)}
    Ai = (A[3], -A[1], -A[2], A[0]); res = set()
    for eps in (1, -1):
        rows = {k: {} for k in G}
        def put(k, j, v):
            r = rows.setdefault(k, {}); r[j] = r.get(j, 0) + v
        for j, k in enumerate(G):
            put(rmul(k, A), j, eps); put(rmul(k, Ai), j, eps)
            for l, c in f.items(): put((k[0] + l[0], k[1] + l[1]), j, c)
        keys = list(rows); T = np.zeros((len(keys), n), complex); N = np.zeros_like(T); sq = np.zeros((n, n), complex)
        for r, k in enumerate(keys):
            for j, v in rows[k].items(): T[r, j] = v
            if k in idx: N[r, idx[k]] = 1; sq[idx[k]] = T[r]
        for E in np.linalg.eigvals(sq):
            if abs(E.imag) > 1e-5: continue
            # refine: minimize the smallest singular value near E
            e = E.real; s = np.linalg.svd(T - e*N, compute_uv=False)[-1]
            if s < 1e-4:
                h = 1e-5
                for _ in range(60):
                    c = [(np.linalg.svd(T - x*N, compute_uv=False)[-1], x) for x in (e - h, e, e + h)]
                    s, e = min(c); h /= 2
                if s < tol: res.add((eps, round(e, 6)))
    return sorted(res)

if __name__ == "__main__":
    cat = (2, 1, 1, 1); B4 = (2, 1, 3, 2); D3 = (-2, -1, -1, -1)
    T = [("Theorem 2, cat map", cat, {(1, 0): 1, (0, 1): 1, (2, 1): 1, (3, 2): 1}),
         ("Remark 15(2), cat map", cat, {(1, 1): 1, (1, -1): 1, (2, 1): 1, (0, 1): 1}),
         ("2cos 2pi x1, cat map", cat, {(1, 0): 1}),
         ("2cos 2pi x2, cat map", cat, {(0, 1): 1}),
         ("2cos 2pi(2x1+x2) + 2cos 2pi(x1-x2), cat map", cat, {(2, 1): 1, (1, -1): 1}),
         ("4cos 2pi x1 cos 2pi x2, trace 4", B4, {(1, 1): 1, (1, -1): 1}),
         ("2cos 2pi(2x1+x2) + 2cos 2pi(x1-x2), trace 4", B4, {(2, 1): 1, (1, -1): 1})]
    for name, A, h in T:
        f = real(h); print(name, "| violated:", necessary(A, f), "| zeros:", zeros(A, f), "| linear algebra alone:", zeros(A, f, skip=True))
