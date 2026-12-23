"""Audit test 2: Lemma 1 and Lemma 2 of CONSTRUCTOR.md (and the two sequences of Proposition 3).

Uses the auditor's dual recursion in normalised coordinates:  w = sum b_t w_t,
     M_t = |b_t|,  M_s = max( M_s0, M_s1, (1+eta_{|s|+1})/2 (M_s0+M_s1) ),  ||w||_* = M_root.
Primal in normalised coordinates: f = sum a_t y_t, U_t = |a_t|, U_s = a+b - 2 eta/(1+eta) min(a,b).

 A. Lemma 1(c), adversarial and exact: G(n) = max over ALL sets T of n leaves (and all |b_t| <= 1) of ||sum_T b_t w_t||,
    by dynamic programming over (level, number of leaves).  L = 12, all n <= 4096.  Compared with 6 n/log2 n.
 B. Lemma 1(a): min over all T, |T| = n, of the largest comb (dynamic programming) against 1 + log2 n.
 C. Lemma 1(b): worst combs: exact infimum of ||sum a_i y_{c_i}|| / sum a_i, and sup of ||sum w_{c_i}||.
 D. Lemma 2: exact expectation for small n (enumeration), Monte Carlo for L <= 12 and for deep trees; all m <= L.
 E. Proposition 3: sup_omega ||(1/n) sum_F u_i|| (exact from A, deep tree) and E ||(1/n) sum_F v_i|| (Monte Carlo).
"""
import numpy as np, math, itertools, random
from fractions import Fraction as F
rng = np.random.default_rng(5)
eta = lambda l: 1/(4*l)
def Pi(m): return math.prod(1+eta(l) for l in range(1, m+1))

# A
def G_table(L, nmax):
    """G_l(n), n <= nmax, for l = L down to 0; -inf if impossible"""
    G = np.full(nmax+1, -np.inf); G[0] = 0; G[1] = 1
    for l in range(L, 0, -1):
        cap = min(nmax, 2**(L-l)); H = np.full(nmax+1, -np.inf)
        g = G[:cap+1]
        for n0 in range(cap+1):
            k = min(cap, nmax-n0)
            cand = np.maximum(np.maximum(g[n0], g[:k+1]), (1+eta(l))/2*(g[n0]+g[:k+1]))
            H[n0:n0+k+1] = np.maximum(H[n0:n0+k+1], cand)
        G = H
    return G
L = 12
G = G_table(L, 2**L)
ns = np.arange(2, 2**L+1)
ratio = G[2:]/(6*ns/np.log2(ns))
assert np.all(ratio <= 1)
print("A. L=12: max over n of G(n)/(6n/log2 n) = %.4f (must be <= 1), attained at n = %d" % (ratio.max(), ns[ratio.argmax()]))
print("   G(n) for n = 2^k:", {2**k: round(float(G[2**k]), 4) for k in range(0, 13)})
print("   Pi_k           :", {2**k: round(Pi(k), 4) for k in range(0, 13)})
Gd = G_table(40, 1024)
print("   L=40, n <= 1024: max ratio %.4f; G(1024) = %.4f, Pi_10 = %.4f" % ((Gd[2:]/(6*np.arange(2, 1025)/np.log2(np.arange(2, 1025)))).max(), Gd[1024], Pi(10)))
# cross-check of the table by brute force over all subsets, L = 3 and 4
def dual(b, L):
    n = np.abs(np.asarray(b, float))
    for l in range(L, 0, -1):
        x, y = n[..., 0::2], n[..., 1::2]
        n = np.maximum(np.maximum(x, y), (1+eta(l))/2*(x+y))
    return n[..., 0]
for LL in (3, 4):
    S = ((np.arange(2**(2**LL))[:, None] >> np.arange(2**LL)) & 1).astype(float)
    d = dual(S, LL); c = S.sum(1).astype(int); T = G_table(LL, 2**LL)
    bf = np.array([d[c == n].max() for n in range(2**LL+1)])
    assert np.allclose(bf, T)
print("   table = brute force over all 2^(2^L) sets for L = 3, 4")

# B
N = 4096
c = [0, 1]
for n in range(2, N+1): c.append(1+c[(n+1)//2])        # best split is the balanced one (c is nondecreasing)
for n in range(2, 300): assert c[n] == 1+min(max(c[k], c[n-k]) for k in range(1, n))
assert all(c[n] >= 1+math.log2(n)-1e-12 for n in range(1, N+1))
def largest_comb(T, L):
    """exact, from the definition"""
    cur = {t: 1 for t in T}
    for l in range(L):
        nxt = {}
        for t, v in cur.items(): nxt.setdefault(t >> 1, []).append(v)
        cur = {p: (v[0] if len(v) == 1 else 1+max(v)) for p, v in nxt.items()}
    return cur[0]
def is_comb(cs, L):
    for i in range(len(cs)-1):
        rest = cs[i+1:]; ok = False
        for d in range(L):
            b = cs[i] >> (L-d); bit = (cs[i] >> (L-d-1)) & 1
            if all(x >> (L-d) == b and ((x >> (L-d-1)) & 1) == 1-bit for x in rest): ok = True
        if not ok: return False
    return True
random.seed(3)
for tr in range(200):
    LL = random.randint(1, 4); T = random.sample(range(2**LL), random.randint(1, min(2**LL, 7)))
    bf = max(len(p) for k in range(1, len(T)+1) for p in itertools.permutations(T, k) if is_comb(p, LL))
    assert bf == largest_comb(T, LL) and bf >= 1+math.log2(len(T))-1e-12
print("B. largest comb >= 1+log2 n: minimum over all T is 1+ceil(log2 n), n <= 4096; definition checked by brute force (200 sets)")

# C: a comb with branching levels l_1 < l_2 < ... ; U from the bottom: B -> a_i + B - 2eta/(1+eta) min(a_i,B)
worst = 9
for tr in range(20000):
    k = rng.integers(2, 13); lv = np.sort(rng.choice(np.arange(1, 13), k-1, replace=False)) if k-1 <= 12 else None
    a = rng.random(k)**rng.choice([1, 4, 10])
    B = a[-1]
    for i in range(k-2, -1, -1):
        h = eta(lv[i]); B = a[i]+B-2*h/(1+h)*min(a[i], B)
    worst = min(worst, B/a.sum())
M = 1.0
for l in range(12, 0, -1): M = max(M, 1.0, (1+eta(l))/2*(1+M))
print("C. combs, L=12: smallest ||sum a_i y||/sum a_i seen: %.4f (>= 0.5); ||sum w_{c_i}|| for the full comb: %.4f (<= 2)" % (worst, M))
assert worst >= .5 and M <= 2

# D
def primal_counts(leaves, n, L):
    """|| (1/n) sum y_{t_i} || for a 1-d array of leaves (integers), sparse evaluation"""
    t, a = np.unique(leaves, return_counts=True); a = a.astype(float)
    for l in range(L, 0, -1):
        p = t >> 1; first = np.r_[True, p[1:] != p[:-1]]; idx = np.cumsum(first)-1
        s = np.bincount(idx, a); mx = np.zeros(idx[-1]+1); np.maximum.at(mx, idx, a)
        cnt = np.bincount(idx); mn = np.where(cnt == 2, s-mx, 0)
        h = eta(l); a = s-2*h/(1+h)*mn; t = p[first]
    return a[0]/n
bad = 0
for LL in (1, 2, 3):
    for n in (1, 2, 3, 4):
        if 2**(LL*n) > 5000: continue
        ex = np.mean([primal_counts(np.array(p), n, LL) for p in itertools.product(range(2**LL), repeat=n)])
        for m in range(LL+1): assert ex <= (1+2**m/math.sqrt(n))/Pi(m)+1e-12
print("D. Lemma 2 exact for L <= 3, n <= 4: ok")
for LL in (4, 8, 12, 60):
    out = []
    for n in (4, 16, 64, 256, 1024, 4096, 16384):
        reps = 60 if n <= 1024 else 10
        v = [primal_counts(rng.integers(0, 2**LL, n), n, LL) for _ in range(reps)]
        e = np.mean(v); se = np.std(v)/math.sqrt(reps)
        bd = min((1+2**m/math.sqrt(n))/Pi(m) for m in range(LL+1))
        assert e <= bd+4*se
        out.append((n, round(float(e), 3), round(bd, 3)))
    print("   L=%2d (n, E||avg||, best bound of Lemma 2 over m):" % LL, out)

# E
print("E. deep tree: n, sup over all n-sets of ||(1/n) sum w_t||  and  E||(1/n) sum y_{t_i}|| (pairing stays 1)")
for k in range(2, 11):
    n = 2**k
    e = np.mean([primal_counts(rng.integers(0, 2**60, n), n, 60) for _ in range(40)])
    print("   n=%5d   %.5f   %.4f" % (n, Gd[n]/n, e))
