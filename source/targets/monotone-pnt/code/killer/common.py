"""Shared helpers for the KILLER checks on monotone-pnt (NUMERICAL only).

Conventions (Bourgain, arXiv:1211.6760, (2.1)-(2.3)):
  x in [0, 2^n) <-> digit vector (x_0, ..., x_{n-1}), x_0 least significant.
  w_S(x) = prod_{j in S} (1 - 2 x_j) = (-1)^{popcount(x & S)}, S encoded as a bitmask.
  hat g(S) = 2^{-n} sum_x g(x) w_S(x).
Shadows use bit operations only (digit flips, never integer carries):
  U g(y) = sum_{j: y_j = 1} g(y ^ 2^j)   (= g(y - 2^j), no borrow since y_j = 1)
  D g(y) = sum_{j: y_j = 0} g(y | 2^j)   (= g(y + 2^j), no carry since y_j = 0)
"""
import numpy as np

LOG2 = np.log(2.0)


def prime_sieve(N):
    """Boolean array is_prime[0..N-1]."""
    s = np.ones(N, dtype=bool)
    s[:2] = False
    for p in range(2, int(N ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    return s


def von_mangoldt(n):
    """Lambda on [0, 2^n) as float64 (Lambda(0) = Lambda(1) = 0), plus the prime mask."""
    N = 1 << n
    isp = prime_sieve(N)
    lam = np.zeros(N, dtype=np.float64)
    ps = np.nonzero(isp)[0]
    lam[ps] = np.log(ps.astype(np.float64))
    for p in ps[ps * ps < N]:
        q = int(p) * int(p)
        while q < N:
            lam[q] = np.log(float(p))
            q *= int(p)
    return lam, isp


def fwht(a):
    """Unnormalized Walsh-Hadamard transform: (H a)(S) = sum_x a(x) (-1)^{|x & S|}.
    Works for float or integer arrays (returns a new array of the same dtype)."""
    a = np.array(a, copy=True)
    N = a.shape[0]
    h = 1
    while h < N:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :].copy()
        y = a[:, 1, :]
        a[:, 0, :] = x + y
        a[:, 1, :] = x - y
        a = a.reshape(N)
        h *= 2
    return a


def walsh(g):
    """Normalized Walsh coefficients hat g(S) = 2^{-n} (H g)(S)."""
    return fwht(np.asarray(g, dtype=np.float64)) / g.shape[0]


def popcount_array(n):
    N = 1 << n
    x = np.arange(N, dtype=np.int64)
    c = np.zeros(N, dtype=np.int64)
    for j in range(n):
        c += (x >> j) & 1
    return c


def up_shadow(g, n):
    """U g(y) = sum_{j: y_j = 1} g(y - 2^j), computed by digit flips."""
    N = 1 << n
    y = np.arange(N, dtype=np.int64)
    out = np.zeros(N, dtype=np.result_type(g.dtype, np.float64) if g.dtype.kind == 'f' else g.dtype)
    for j in range(n):
        b = 1 << j
        m = (y & b) != 0
        out[m] += g[y[m] ^ b]
    return out


def down_shadow(g, n):
    """D g(y) = sum_{j: y_j = 0} g(y + 2^j), computed by digit flips."""
    N = 1 << n
    y = np.arange(N, dtype=np.int64)
    out = np.zeros(N, dtype=np.result_type(g.dtype, np.float64) if g.dtype.kind == 'f' else g.dtype)
    for j in range(n):
        b = 1 << j
        m = (y & b) == 0
        out[m] += g[y[m] | b]
    return out


def is_monotone(f, n):
    """True iff f(x) <= f(x | 2^j) for all x, j (coordinatewise increasing)."""
    N = 1 << n
    y = np.arange(N, dtype=np.int64)
    for j in range(n):
        b = 1 << j
        m = (y & b) == 0
        if np.any(f[y[m]] > f[y[m] | b]):
            return False
    return True


def up_closure(seed, n):
    """Smallest up-set containing the boolean mask seed."""
    f = seed.copy()
    N = 1 << n
    y = np.arange(N, dtype=np.int64)
    for j in range(n):  # one sweep per coordinate suffices for the cube order
        b = 1 << j
        m = (y & b) == 0
        src = y[m]
        f[src | b] |= f[src]
    return f


def influences(f, n):
    """Inf_j f = P(f(x) != f(x ^ 2^j)) for a 0/1 array f."""
    N = 1 << n
    y = np.arange(N, dtype=np.int64)
    return np.array([np.mean(f != f[y ^ (1 << j)]) for j in range(n)])
