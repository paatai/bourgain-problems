#!/usr/bin/env python3
"""Referee AB: independent numerical check of the induction step of Lemma 2 (very sparse products).

Own code, written without looking at scripts/product_gap.py.

Setting.  Delta = <a,b> free, S_1 = {1,a,a^-1,b,b^-1}, k = 5, psi_1 : Delta -> H_1 (a small group),
psi_2 : Delta -> H_2 = SL(2,F_p), Q = H_1 x H_2.  Lemma 2 (step j = 2) says: if both factors have
||Av||_0 <= 1 - kappa and d_2 >= 4|H_1|^2, where d_2 = (p-1)/2, then (psi_1,psi_2) is onto and
||Av|| <= exp(-kappa/(4B)) on V = {f : sum_{y in H_2} f(x,y) = 0 for all x}, B = log|H_2|/log d_2.

The primes are taken at or just above the threshold p = 8|H_1|^2 + 1, so that hypothesis (iii) really holds
for j = 2 (this is not so in the constructor's table).

Exact reduction used for the norm on V: Av commutes with right translations by H_2.  Every non-trivial
irreducible representation of SL(2,F_p) restricted to U = {u(x)} contains the character e(cx/p) for some
c in {0,1,nu} (nu a non-square), because the torus moves c to a^2 c.  So the set of eigenvalues of Av on V is
the union of the sets of eigenvalues on the functions f on H_1 x H_2 with f(x, y u(t)) = e(ct/p) f(x,y),
c = 0, 1, nu (for c = 0: with zero sum over y).  These are functions on H_1 x (F_p^2 - 0).

The return probability mu^{*2n}(ker psi_2) = ||psi_2 mu^{*n}||_2^2 is computed exactly (floating point) on all of H_2.
"""
import sys, math, itertools, time
import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh, eigs

K = 5


# ---------------------------------------------------------------- small groups H_1 as lists of permutations
def closure(gens):
    n = len(gens[0])
    e = tuple(range(n))
    seen = {e: 0}
    todo = [e]
    while todo:
        g = todo.pop()
        for s in gens:
            h = tuple(s[g[i]] for i in range(n))  # h = s o g
            if h not in seen:
                seen[h] = len(seen)
                todo.append(h)
    return seen


def left_table(gens):
    """For each generator s: array L_s with L_s[x] = index of s^{-1} x."""
    G = closure(gens)
    n = len(gens[0])
    out = []
    for s in gens:
        inv = [0] * n
        for i, v in enumerate(s):
            inv[v] = i
        L = np.zeros(len(G), dtype=np.int64)
        for g, i in G.items():
            L[i] = G[tuple(inv[g[t]] for t in range(n))]
        out.append(L)
    return len(G), out


def perm_inv(s):
    r = [0] * len(s)
    for i, v in enumerate(s):
        r[v] = i
    return tuple(r)


SMALL = {
    'Z/2': [(1, 0), (0, 1)],                       # a -> 1, b -> 0
    'Z/2b': [(1, 0), (1, 0)],                      # a -> 1, b -> 1
    'Z/3': [(1, 2, 0), (0, 1, 2)],
    'Z/3b': [(1, 2, 0), (2, 0, 1)],
    'S3': [(1, 0, 2), (1, 2, 0)],
    'S3b': [(1, 0, 2), (0, 2, 1)],
    'Q8': [(2, 3, 1, 0, 6, 7, 5, 4), (4, 5, 7, 6, 1, 0, 2, 3)],
}


# ---------------------------------------------------------------- SL(2,p)
def mat_inv(m, p):
    a, b, c, d = m
    return (d % p, -b % p, -c % p, a % p)


def sector_ops(p, mats, c):
    """Monomial action of the generators on functions on H_2 with f(y u(t)) = e(ct/p) f(y).

    Points v = (a,c0) = first column.  Section: a != 0: (a 0; c0 1/a);  a = 0: (0 -1/c0; c0 0).
    Returns for each generator s the pair (index of s^{-1}v, phase)."""
    A, C = np.divmod(np.arange(1, p * p, dtype=np.int64), p)      # v = (A,C) != 0, index = A p + C - 1
    inv = np.array([0] + [pow(x, p - 2, p) for x in range(1, p)], dtype=np.int64)
    B = np.where(A != 0, 0, (-inv[C]) % p)
    D = np.where(A != 0, inv[A], 0)
    res = []
    for m in mats:
        a, b, c0, d = mat_inv(m, p)
        A1 = (a * A + b * C) % p
        C1 = (c0 * A + d * C) % p
        B1 = (a * B + b * D) % p
        D1 = (c0 * B + d * D) % p
        beta = np.where(A1 != 0, B1 * inv[A1] % p, D1 * inv[C1] % p)
        idx = A1 * p + C1 - 1
        ph = None if c == 0 else np.exp(2j * np.pi * (c * beta % p) / p)
        res.append((idx, ph))
    return res


def norm_on_sector(h1, L1, ops, zero_sum, tol=1e-9):
    """largest |eigenvalue| of Av on functions on H_1 x (F_p^2-0) in the given sector"""
    m = len(ops[0][0])
    cplx = ops[0][1] is not None
    dt = np.complex128 if cplx else np.float64

    def av(x):
        f = x.reshape(h1, m).astype(dt)
        if zero_sum:
            f = f - f.mean(axis=1, keepdims=True)
        g = f.copy()                                 # s = 1
        for L, (idx, ph) in zip(L1, ops):
            t = f[L][:, idx]
            if ph is not None:
                t = t * ph
            g += t
        g /= K
        if zero_sum:
            g -= g.mean(axis=1, keepdims=True)
        return g.ravel()

    n = h1 * m
    A = LinearOperator((n, n), matvec=av, dtype=dt)
    rng = np.random.default_rng(1)
    v0 = rng.standard_normal(n).astype(dt)
    if cplx:
        w = eigs(A, k=1, which='LM', v0=v0, tol=tol, return_eigenvectors=False, ncv=24, maxiter=5000)
    else:
        w = eigsh(A, k=1, which='LM', v0=v0, tol=tol, return_eigenvectors=False, ncv=24, maxiter=5000)
    return abs(w[0]), w[0]


def small_norm(h1, L1):
    M = np.eye(h1)
    for L in L1:
        E = np.zeros((h1, h1))
        E[np.arange(h1), L] = 1
        M += E
    M /= K
    P = np.eye(h1) - np.ones((h1, h1)) / h1
    return np.abs(np.linalg.eigvals(P @ M @ P)).max()


def nonsquare(p):
    sq = {x * x % p for x in range(1, p)}
    return next(x for x in range(2, p) if x not in sq)


# ---------------------------------------------------------------- full group, for return probabilities and surjectivity
def full_group_perms(p, mats):
    """index map on SL(2,p): elements (v, t) = section(v) u(t); s^{-1}(v,t) = (s^{-1}v, t + beta)"""
    A, C = np.divmod(np.arange(1, p * p, dtype=np.int64), p)
    inv = np.array([0] + [pow(x, p - 2, p) for x in range(1, p)], dtype=np.int64)
    B = np.where(A != 0, 0, (-inv[C]) % p)
    D = np.where(A != 0, inv[A], 0)
    out = []
    t = np.arange(p, dtype=np.int64)
    for m in mats:
        a, b, c0, d = mat_inv(m, p)
        A1 = (a * A + b * C) % p
        C1 = (c0 * A + d * C) % p
        B1 = (a * B + b * D) % p
        D1 = (c0 * B + d * D) % p
        beta = np.where(A1 != 0, B1 * inv[A1] % p, D1 * inv[C1] % p)
        idx = A1 * p + C1 - 1
        out.append((idx[:, None] * p + (t[None, :] + beta[:, None]) % p).ravel().astype(np.int32 if p < 1200 else np.int64))
    return out


def returns(p, mats, nmax):
    perms = full_group_perms(p, mats)
    N = p * (p * p - 1)
    f = np.zeros(N)
    # identity = section((1,0)) u(0): v index = 1*p + 0 - 1
    f[(p - 1) * p] = 1.0
    r = []
    for n in range(1, nmax + 1):
        g = f.copy()
        for q in perms:
            g += f[q]
        f = g / K
        r.append(float(np.dot(f, f)))              # mu^{*2n}(ker psi_2)
    return r


def image_size(p, mats, h1=1, L1=None):
    """size of the subgroup of H_1 x H_2 generated by the images (orbit of the identity)"""
    perms = full_group_perms(p, mats)
    N = p * (p * p - 1)
    seen = np.zeros((h1, N), dtype=bool)
    cur0 = np.array([0]) if L1 is not None else np.array([0])
    # index of the identity in H_1 is 0 by construction of closure()
    fr = (np.array([0]), np.array([(p - 1) * p]))
    seen[fr] = True
    while len(fr[0]):
        nx, ny = [], []
        for j, q in enumerate(perms):
            x = (L1[j][fr[0]] if L1 is not None else fr[0])
            y = q[fr[1]]
            key = x.astype(np.int64) * N + y
            key = np.unique(key)
            x, y = np.divmod(key, N)
            new = ~seen[x, y]
            x, y = x[new], y[new]
            seen[x, y] = True
            nx.append(x)
            ny.append(y)
        fr = (np.concatenate(nx), np.concatenate(ny))
    return int(seen.sum())


def experiment(name, p, a, b, do_returns=True, do_image=True):
    g1 = SMALL[name]
    gens1 = [g1[0], perm_inv(g1[0]), g1[1], perm_inv(g1[1])]
    h1, L1 = left_table(gens1)
    mats = [a, mat_inv(a, p), b, mat_inv(b, p)]
    H2 = p * (p * p - 1)
    d2 = (p - 1) // 2
    n1 = small_norm(h1, L1)
    n2 = 0.0
    nV = 0.0
    nu = nonsquare(p)
    one = [np.zeros(1, dtype=np.int64)] * 4
    for c in (0, 1, nu):
        ops = sector_ops(p, mats, c)
        n2 = max(n2, norm_on_sector(1, one, ops, c == 0)[0])
        nV = max(nV, norm_on_sector(h1, L1, ops, c == 0)[0])
    kappa = 1 - max(n1, n2)
    B = math.log(H2) / math.log(d2)
    claim = math.exp(-kappa / (4 * B))
    line = dict(H1=name, h1=h1, p=p, d2=d2, thr=4 * h1 * h1, iii=d2 >= 4 * h1 * h1, n1=n1, n2=n2, nV=nV, kappa=kappa, B=B, claim=claim)
    # S_1 contains 1 and is symmetric, so the image is all of Q iff the norm on l^2_0(Q) is < 1
    line['onto'] = max(n1, nV) < 1 - 1e-7
    if do_image:                                   # independent check by an orbit count
        line['onto'] = line['onto'] and image_size(p, mats, h1, L1) == h1 * H2
    if do_returns:
        q = math.ceil(math.log(H2) / kappa / 2)
        q = max(q, 1)
        r = returns(p, mats, max(q, 10))
        # inequality in the proof: d_2 nV^{2n} <= |Q| mu^{*2n}(ker psi_2) for all n, and (3.1)
        viol = [n for n in range(1, len(r) + 1) if d2 * nV ** (2 * n) > h1 * H2 * r[n - 1] * (1 + 1e-9)]
        viol31 = [n for n in range(1, len(r) + 1) if r[n - 1] > 1 / H2 + n2 ** (2 * n) + 1e-12]
        best = min((h1 * H2 * r[n - 1] / d2) ** (1 / (2 * n)) for n in range(1, len(r) + 1))
        line.update(q=q, viol=len(viol), viol31=len(viol31), best=best,
                    at_q=h1 * H2 * r[q - 1], two_pi=2 * h1)
    return line


def show(l):
    s = (f"{l['H1']:5s} |H1|={l['h1']:2d} p={l['p']:4d} d2={l['d2']:4d} 4|H1|^2={l['thr']:4d} (iii)={str(l['iii']):5s} "
         f"onto={l.get('onto','-')} | gap data: f1={l['n1']:.4f} f2={l['n2']:.4f} V={l['nV']:.4f} | kappa={l['kappa']:.4f} B={l['B']:.3f} "
         f"claimed bound={l['claim']:.5f} ok={l['nV'] <= l['claim']}")
    if 'q' in l:
        s += (f" | q={l['q']} |Q|mu^2q(ker)={l['at_q']:.4f} <= 2|H1|={l['two_pi']} ok={l['at_q'] <= l['two_pi']}"
              f" trace-ineq violations={l['viol']} (3.1)-violations={l['viol31']} best trace bound={l['best']:.5f}")
    print(s, flush=True)


if __name__ == '__main__':
    t0 = time.time()
    part = sys.argv[1] if len(sys.argv) > 1 else 'all'
    u = lambda p: (1, 1, 0, 1)
    v = lambda t: (lambda p: (1, 0, t % p, 1))
    if part in ('1', 'all'):
        print('# part 1: Gamma_tau = <u, v_tau>, tau -> t, primes at the threshold d_2 >= 4|H_1|^2', flush=True)
        for name, p, ts in [('Z/2', 37, (1, 2, 5, -1)), ('Z/2b', 37, (1, 5)), ('Z/3', 73, (1, 5, 7)), ('Z/3b', 73, (5,)),
                            ('S3', 293, (1, 5)), ('S3b', 293, (7,)), ('Q8', 521, (3,))]:
            for t in ts:
                show(experiment(name, p, u(p), v(t)(p), do_returns=p < 400, do_image=p < 100))
    if part not in ('2', 'all'):
        print(f'# time {time.time() - t0:.0f} s')
        sys.exit()
    print('# part 2: random pairs (a,b) in SL(2,37)^2 and H_1 = Z/2, worst cases')
    rng = np.random.default_rng(2026)
    p = 37
    worst = None
    cnt = 0
    bad = 0
    while cnt < 120:
        def rnd():
            while True:
                a, b, c = (int(x) for x in rng.integers(0, p, 3))
                if a:
                    return (a, b, c, (1 + b * c) * pow(a, p - 2, p) % p)
        A, Bm = rnd(), rnd()
        nm = ('Z/2', 'Z/2b')[int(rng.integers(0, 2))]
        l = experiment(nm, p, A, Bm, do_returns=False, do_image=True)
        if l['n2'] > 1 - 1e-6:        # the image in SL(2,37) is a proper subgroup
            continue
        cnt += 1
        if not (l['onto'] and l['nV'] <= l['claim']):
            bad += 1
            show(l)
        r = l['nV'] - max(l['n1'], l['n2'])
        if worst is None or r > worst[0]:
            worst = (r, l)
    print(f'{cnt} generating pairs, violations of the lemma: {bad}; largest excess of V over the factors: {worst[0]:.4f}')
    show(worst[1])
    print(f'# time {time.time() - t0:.0f} s')
