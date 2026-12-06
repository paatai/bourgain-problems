"""Monotone test families on the odd subcube (NUMERICAL). Each builder returns a uint8 0/1 array f of length
2^(n-1) with f[v] = f(2v+1); digit x_j (j >= 1) is bit j-1 of v; |x| = 1 + popcount(v)."""
import math

import numpy as np

import mpnt


class Ctx:
    """Per-n shared data: Lambda support, popcounts, dense Lambda on odd numbers (float32)."""

    def __init__(self, n, LD=None):
        self.n = n
        self.d = n - 1
        self.M = 1 << self.d
        self.LD = LD if LD is not None else mpnt.LambdaData(n)
        self.pc = mpnt.popcount_array(self.d)
        self._lam = None

    @property
    def lam(self):
        if self._lam is None:
            self._lam = self.LD.dense_odd(np.float32)
        return self._lam


def _bitview(f, b):
    """View f as (rows, 2, 2^b): [:,0,:] have bit b = 0, [:,1,:] have bit b = 1."""
    return f.reshape(-1, 2, 1 << b)


def up_shadow1(d, A):
    """B[v] = OR_{b: v_b = 1} A[v - 2^b] (some lower neighbour in A)."""
    B = np.zeros_like(A)
    for b in range(d):
        Av, Bv = _bitview(A, b), _bitview(B, b)
        Bv[:, 1, :] |= Av[:, 0, :]
    return B


def down_all1(d, A, pc):
    """C[v] = AND_{b: v_b = 0} A[v + 2^b] (all upper neighbours in A); top vertex -> 1."""
    C = np.ones_like(A)
    for b in range(d):
        Av, Cv = _bitview(A, b), _bitview(C, b)
        Cv[:, 0, :] &= Av[:, 1, :]
    return C


# ---------------------------------------------------------------------------------------------------------
# natural families
# ---------------------------------------------------------------------------------------------------------
def digit_threshold(ctx, k):
    """|x| >= k (x odd)."""
    return (ctx.pc >= k - 1).astype(np.uint8)


def weighted_threshold(ctx, w, quantile, rng):
    """sum_{j>=1} w_j x_j >= theta, theta = empirical quantile of the weighted sum (uniform v)."""
    d = ctx.d
    w = np.asarray(w, dtype=np.float64)
    samp = rng.integers(0, ctx.M, size=400000, dtype=np.int64)
    bits = ((samp[:, None] >> np.arange(d)) & 1).astype(np.float64)
    s = bits @ w
    theta = float(np.quantile(s, quantile))
    return mpnt.wthresh(ctx.n, w, theta)


def interval(ctx, frac):
    """x >= frac * 2^n (x odd): the geometric-weight threshold with ratio 2."""
    N = 1 << ctx.n
    v = np.arange(ctx.M, dtype=np.int64)
    return ((2 * v + 1) >= int(frac * N)).astype(np.uint8)


def dnf(ctx, terms):
    """OR of monomials; each term is a list of digits j >= 1 (all must be 1)."""
    g = np.zeros(ctx.M, dtype=np.uint8)
    for T in terms:
        m = 0
        for j in T:
            assert 1 <= j < ctx.n
            m |= 1 << (j - 1)
        g[m] = 1
    return mpnt.upclose(ctx.n, g)


def tribes(ctx, width, interleave=False, digits=None):
    """Disjoint blocks of `width` digits among `digits` (default 1..n-1)."""
    digs = list(range(1, ctx.n)) if digits is None else list(digits)
    nb = len(digs) // width
    if interleave:
        blocks = [digs[i::nb][:width] for i in range(nb)]
    else:
        blocks = [digs[i * width:(i + 1) * width] for i in range(nb)]
    return dnf(ctx, blocks)


def random_dnf(ctx, width, nterms, rng, digits=None):
    digs = np.arange(1, ctx.n) if digits is None else np.asarray(digits)
    terms = [rng.choice(digs, size=width, replace=False).tolist() for _ in range(nterms)]
    return dnf(ctx, terms)


def junta_threshold(ctx, digits, k):
    """at least k of the given digits are 1."""
    cnt = np.zeros(ctx.M, dtype=np.uint8)
    v = np.arange(ctx.M, dtype=np.uint32)
    for j in digits:
        cnt += ((v >> np.uint32(j - 1)) & np.uint32(1)).astype(np.uint8)
    return (cnt >= k).astype(np.uint8)


def junta_random_monotone(ctx, digits, rng, nterms=None, width=None):
    """random monotone function of the given digits (random DNF on them)."""
    k = len(digits)
    width = width or max(2, k // 3)
    nterms = nterms or max(1, int(round(math.log(2) * 2 ** width)))
    return random_dnf(ctx, width, nterms, rng, digits=digits)


def and_thresholds(ctx, lowk, highk, split=None, op="and"):
    """[#ones among digits 1..s-1 >= lowk] AND/OR [#ones among digits s..n-1 >= highk]."""
    s = split or (ctx.n // 2)
    d = ctx.d
    h = s - 1  # number of low digits (bits 0..h-1 of v)
    tl = mpnt.popcount_array(h)
    th = mpnt.popcount_array(d - h)
    A = (tl >= lowk)
    B = (th >= highk)
    f = (B[:, None] & A[None, :]) if op == "and" else (B[:, None] | A[None, :])
    return f.reshape(-1).astype(np.uint8)


def quad_threshold(ctx, theta):
    """sum_{j>=1} x_j x_{j+1} >= theta (monotone)."""
    v = np.arange(ctx.M, dtype=np.uint32)
    pairs = v & (v >> np.uint32(1))
    return (np.bitwise_count(pairs) >= theta).astype(np.uint8)


# ---------------------------------------------------------------------------------------------------------
# adversarial constructions
# ---------------------------------------------------------------------------------------------------------
def layer_plus(ctx, ell, t=2.0):
    """{|v| >= ell+1} union {v in layer ell : Lambda(2v+1) > t}  (excess construction)."""
    pos = ctx.lam > t
    return ((ctx.pc > ell) | ((ctx.pc == ell) & pos)).astype(np.uint8)


def layer_plus2(ctx, ell, t=2.0):
    """layer_plus, then drop the composites (Lambda <= t) of layer ell+1 having no lower neighbour in U."""
    pos = ctx.lam > t
    A = ((ctx.pc == ell) & pos).astype(np.uint8)
    B = up_shadow1(ctx.d, A).astype(bool)
    keep1 = (ctx.pc == ell + 1) & (pos | B)
    return ((ctx.pc > ell + 1) | keep1 | A.astype(bool)).astype(np.uint8)


def layer_minus(ctx, ell, t=2.0):
    """{|v| >= ell+1} union {v in layer ell : Lambda(2v+1) < t}  (deficit construction)."""
    neg = ctx.lam < t
    return ((ctx.pc > ell) | ((ctx.pc == ell) & neg)).astype(np.uint8)


def layer_minus2(ctx, ell, t=2.0):
    """layer_minus, then add the composites of layer ell-1 all of whose upper neighbours are in U."""
    neg = ctx.lam < t
    A = ((ctx.pc == ell) & neg) | (ctx.pc > ell)
    C = down_all1(ctx.d, A.astype(np.uint8), ctx.pc).astype(bool)
    add = (ctx.pc == ell - 1) & neg & C
    return (A | add).astype(np.uint8)


def upclose_of(ctx, mask):
    g = np.ascontiguousarray(mask, dtype=np.uint8)
    return mpnt.upclose(ctx.n, g)


def upclose_small_primes(ctx, k):
    """up-closure of {p prime : |p| <= k}."""
    isp = np.zeros(ctx.M, dtype=bool)
    isp[ctx.LD.primes >> 1] = True
    return upclose_of(ctx, isp & (ctx.pc <= k - 1))


def upclose_small_composites(ctx, k):
    """up-closure of {x odd composite, x > 1 : |x| <= k} (prime powers p^a, a >= 2, count as composite)."""
    isp = np.zeros(ctx.M, dtype=bool)
    isp[ctx.LD.primes >> 1] = True
    comp = ~isp
    comp[0] = False  # x = 1
    return upclose_of(ctx, comp & (ctx.pc <= k - 1))
