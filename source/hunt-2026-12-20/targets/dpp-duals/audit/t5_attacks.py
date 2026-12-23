"""Audit test 5: attempts to violate Theorem 9 (the sum of the X_L has the DPP) with natural candidates.

 1. The pair that kills the sum of the duals, used in the sum itself: x_i = (y_{t_i(w)})_w.  For a fixed typical w the
    largest average of k of the N atoms (exact, dynamic programming over the tree of the N random leaves) against the average
    of k random ones.  Weak nullity in the l_infinity-sum has to hold for every w, so the first number counts.
 2. Independent atoms below each of the 2^M nodes of level M (this is the mechanism of 6.3 and 6.4).  A law of large numbers
    over the nodes needs M large; the exact minimum over ALL n-sets of leaves of ||average of n atoms|| in the tail tree with
    the weights eta_{M+1}, eta_{M+2}, ... tells what can be gained.
 3. Rademacher functions r_i in X_L with the functionals r_i dP (P uniform).
 4. Constant weights eta = 1/4: there both sums fail (6.4).  Numerical illustration of the law of large numbers over the nodes.
Everything is a direct evaluation of the recursion; floating point."""
import numpy as np, math

eta = lambda l: 1/(4*l)


def Fn(a, b, h):
    """normalized recursion (1.4)"""
    return a+b-2*h/(1+h)*np.minimum(a, b)


# ---------------------------------------------------------------- 1
def random_tree(N, rng, depth=60):
    """N independent uniform leaves of a tree of the given depth, as a nested structure (level, left, right) / leaf = 1"""
    def build(n, lev):
        if n == 0: return None
        if n == 1 or lev == depth: return ("leaf", n)
        k = rng.binomial(n, .5)
        return (lev, build(k, lev+1), build(n-k, lev+1))
    return build(N, 0)


def best(tree, cap):
    """b[k] = max over k-subsets F of ||sum_F y_t|| (U-normalization), k = 0..n; monotone recursion"""
    if tree is None: return np.zeros(1)
    if tree[0] == "leaf": return np.array([0., 1.]) if tree[1] == 1 else np.arange(tree[1]+1.)
    lev, A, B = tree; a, b = best(A, cap), best(B, cap); h = eta(lev+1)
    n = min(len(a)+len(b)-2, cap); out = np.zeros(n+1)
    for i in range(len(a)):
        m = min(len(b), n+1-i)
        if m > 0: out[i:i+m] = np.maximum(out[i:i+m], Fn(a[i], b[:m], h))
    return out


def mean_norm(n, rng, reps, depth=60, e=eta, shift=0):
    """samples of ||(1/n) sum y_{t_i}|| for independent uniform leaves, weights e(shift+1), e(shift+2), ..."""
    def U(k, lev):
        if k == 0: return 0.
        if k == 1: return 1.
        if lev == depth: return float(k)
        a = rng.binomial(k, .5); x, y = U(a, lev+1), U(k-a, lev+1); h = e(shift+lev+1)
        return x+y-2*h/(1+h)*min(x, y)
    return np.array([U(n, 0)/n for _ in range(reps)])


rng = np.random.default_rng(5)
print("1. N = 1024 random atoms, one typical w (5 samples): k, max over k-subsets of ||average||, average over random k-sets")
N = 1024; B = [best(random_tree(N, rng), N) for _ in range(5)]
for k in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
    v = [b[k]/k for b in B]
    print("   k=%5d   %.3f .. %.3f     %.3f" % (k, min(v), max(v), mean_norm(k, rng, 60 if k <= 128 else 20).mean()))
print("   largest k with an average >= 0.6:", [int(max(k for k in range(1, N+1) if b[k]/k >= .6)) for b in B])


# ---------------------------------------------------------------- 2
def min_average(M, D, nmax):
    """g[n] = min over multisets-free sets of n leaves of a tail tree of depth D below level M of ||sum_T y||"""
    g = np.array([0., 1.])
    for d in range(D-1, -1, -1):
        h = eta(M+d+1); n1 = min(2*(len(g)-1), nmax); out = np.full(n1+1, np.inf)
        for i in range(len(g)):
            m = min(len(g), n1+1-i)
            if m > 0: out[i:i+m] = np.minimum(out[i:i+m], Fn(g[i], g[:m], h))
        g = out
    return g


print("2. exact minimum over all n-sets of leaves of ||average of n atoms|| in the tail tree below level M (depth 13),")
print("   in brackets 1/prod_{l=M+1}^{M+log2 n}(1+eta_l)")
ns = (4, 16, 64, 256, 1024)
print("        " + "".join("      n=%4d       " % n for n in ns))
for M in (0, 1, 4, 16, 64, 256, 1024):
    g = min_average(M, 13, 1024); row = ""
    for n in ns:
        k = int(math.log2(n)); p = 1/math.prod(1+eta(M+j) for j in range(1, k+1)); row += "  %.4f (%.4f) " % (g[n]/n, p)
        assert g[n]/n >= p-1e-12
    print("   M=%4d" % M + row)


# ---------------------------------------------------------------- 3
def rad(levels, dual):
    """norm of (1/n) sum_{i in levels} r_i in X_L (dual=False) or of (1/n) sum r_i dP in X_L^* (dual=True)"""
    n = len(levels); S = np.arange(-n, n+1, 2); v = np.abs(S)/n                 # value after all n signs
    for j in range(n-1, -1, -1):
        h = eta(levels[j]); a, b = v[1:], v[:-1]                                # sign +1 / -1 at this level
        v = np.maximum((a+b)/2, np.maximum(a, b)/(1+h)) if dual else (a+b)/2+h*np.abs(a-b)/2
    return v[0]


print("3. Rademacher functions: ||(1/n) sum_{i in F} r_i|| in X_L and ||(1/n) sum_{i in F} r_i dP|| in X_L^*")
print("   F = {1..n}:      ", [(n, round(rad(list(range(1, n+1)), False), 4), round(rad(list(range(1, n+1)), True), 4)) for n in (4, 16, 64, 256, 1024, 4096)])
pw = lambda n: [2**j for j in range(n)]
print("   F = {1,2,4,...}: ", [(n, round(rad(pw(n), False), 4), round(rad(pw(n), True), 4)) for n in (4, 16, 64, 256)],
      " lower bound 1/prod_F(1+eta_l) = %.4f" % (1/math.prod(1+eta(2**j) for j in range(200))))

# ---------------------------------------------------------------- 4
print("4. atoms below the 2^M nodes of level M, n = 256 atoms below every node: mean over the nodes of the norms G(s) of the")
print("   averages, and norm V_root(G) of the whole average")
for name, e, sh in (("constant 1/4", lambda l: .25, 0), ("1/(4l)      ", eta, None)):
    for M in (2, 5, 8):
        G = mean_norm(256, rng, 2**M, e=e, shift=M); v = G.copy()
        for l in range(M, 0, -1): v = (v[0::2]+v[1::2])/2+e(l)*np.abs(v[0::2]-v[1::2])/2
        print("   eta = %s  M=%d   mean %.4f   norm %.4f" % (name, M, G.mean(), v[0]))
