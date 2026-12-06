"""Python wrapper for mpnt.c (NUMERICAL evidence only).

Representation: f is a uint8 0/1 array of length 2^(n-1) on the odd subcube, f[v] = f(2v+1); digit x_j (j>=1)
is bit j-1 of v. Monotone f supported on [x_0 = 1] <=> up-set of the (n-1)-cube.
"""
import ctypes
import math
import os
import subprocess

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "mpnt.c")
SO = os.path.join(HERE, "libmpnt.so")
LOG2 = math.log(2.0)


def _build():
    if (not os.path.exists(SO)) or os.path.getmtime(SO) < os.path.getmtime(SRC):
        subprocess.check_call(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", SRC, "-o", SO, "-lm"])


_build()
_lib = ctypes.CDLL(SO)
_u8p = np.ctypeslib.ndpointer(dtype=np.uint8, flags="C_CONTIGUOUS")
_u32p = np.ctypeslib.ndpointer(dtype=np.uint32, flags="C_CONTIGUOUS")
_f64p = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
_i64p = np.ctypeslib.ndpointer(dtype=np.int64, flags="C_CONTIGUOUS")
_lib.sieve_odd.restype = ctypes.c_int64
_lib.sieve_odd.argtypes = [ctypes.c_int, _u32p, ctypes.c_int64]
_lib.prime_pass.restype = None
_lib.prime_pass.argtypes = [ctypes.c_int, _u8p, _u32p, _f64p, ctypes.c_int64, ctypes.c_int64, _f64p]
_lib.full_pass.restype = None
_lib.full_pass.argtypes = [ctypes.c_int, _u8p, _f64p]
_lib.upclose.restype = None
_lib.upclose.argtypes = [ctypes.c_int, _u8p]
_lib.downclose.restype = None
_lib.downclose.argtypes = [ctypes.c_int, _u8p]
_lib.wthresh.restype = None
_lib.wthresh.argtypes = [ctypes.c_int, _f64p, ctypes.c_double, _u8p]
_lib.closure_upset.restype = ctypes.c_int64
_lib.closure_upset.argtypes = [ctypes.c_int, _i64p, _u8p, _i64p, ctypes.c_double, ctypes.c_int]

# pi(2^k), k = 1..32 (OEIS A007053), used to validate the sieve
PI_2K = {1: 1, 2: 2, 3: 4, 4: 6, 5: 11, 6: 18, 7: 31, 8: 54, 9: 97, 10: 172, 11: 309, 12: 564, 13: 1028,
         14: 1900, 15: 3512, 16: 6542, 17: 12251, 18: 23000, 19: 43390, 20: 82025, 21: 155611, 22: 295947,
         23: 564163, 24: 1077871, 25: 2063689, 26: 3957809, 27: 7603553, 28: 14630843, 29: 28192750,
         30: 54400028, 31: 105097565, 32: 203280221}


class LambdaData:
    """Support of Lambda on odd y < 2^n: X (uint32), L = Lambda(X) (float64); first n_primes are primes."""

    def __init__(self, n):
        self.n = n
        N = 1 << n
        cap = int(1.26 * N / math.log(N)) + 1000
        buf = np.empty(cap, dtype=np.uint32)
        cnt = _lib.sieve_odd(n, buf, cap)
        assert cnt >= 0
        P = buf[:cnt].copy()
        del buf
        self.primes = P
        self.n_primes = int(cnt)
        pw, lw = [], []
        for p in P[P.astype(np.float64) ** 2 < N]:
            p = int(p)
            q = p * p
            while q < N:
                pw.append(q)
                lw.append(math.log(p))
                q *= p
        self.X = np.concatenate([P, np.array(pw, dtype=np.uint32)])
        self.L = np.concatenate([np.log(P.astype(np.float64)), np.array(lw, dtype=np.float64)])
        self.n_entries = len(self.X)
        # Lambda at even y < 2^n: y = 2^m, m >= 1, Lambda = log 2
        self.pi = self.n_primes + 1  # include the prime 2
        self.psi = float(self.L.sum()) + (n - 1) * LOG2  # psi(2^n - 1)
        self.psi_odd = float(self.L.sum())

    def dense_odd(self, dtype=np.float64):
        """Lambda(2v+1) for v < 2^(n-1)."""
        a = np.zeros(1 << (self.n - 1), dtype=dtype)
        a[self.X >> 1] = self.L
        return a


def popcount_array(d):
    """uint8 array pc[v] = popcount(v), v < 2^d (built by doubling)."""
    pc = np.zeros(1 << d, dtype=np.uint8)
    for k in range(d):
        pc[1 << k: 1 << (k + 1)] = pc[: 1 << k] + 1
    return pc


def upclose(n, f):
    f = np.ascontiguousarray(f, dtype=np.uint8)
    _lib.upclose(n - 1, f)
    return f


def downclose(n, f):
    f = np.ascontiguousarray(f, dtype=np.uint8)
    _lib.downclose(n - 1, f)
    return f


def wthresh(n, w, theta):
    """f[v] = [sum_{b} w[b] v_b >= theta], w has length n-1 (digits 1..n-1)."""
    d = n - 1
    w = np.ascontiguousarray(w, dtype=np.float64)
    assert len(w) == d and np.all(w >= 0)
    f = np.empty(1 << d, dtype=np.uint8)
    _lib.wthresh(d, w, float(theta), f)
    return f


def stats(LD, f, check_monotone=True):
    """All numbers for a test function f (uint8 0/1 on the odd subcube).

    Normalisation: <g,h> = 2^-n sum_{x<2^n} g h.  mu = 2^-n |f^{-1}(1)|.
      R  = sum Lambda f / (2 |f^{-1}(1)|),   E = (sum Lambda f - 2|f^{-1}(1)|) / 2^n
      I  = total influence sum_{j=0}^{n-1} Pr[f(x) != f(x xor e_j)]   (monotone f: I = -2 sum_j fhat({j}))
      DL = <D Lambda, f>, UL = <U Lambda, f> (digit-flip shadows on the full cube)
      S1: DL <= 2^-n sum Lambda |x| f ;  S2: UL >= 2^-n sum Lambda (n - |x|) f
      predictions: DL ~ (n-1) mu + sum_{j>=1} fhat({j}),  UL ~ (n-1) mu - sum_{j>=1} fhat({j})
    """
    n = LD.n
    d = n - 1
    N = float(1 << n)
    f = np.ascontiguousarray(f, dtype=np.uint8)
    assert f.shape == (1 << d,)
    fp = np.zeros(4)
    _lib.full_pass(d, f, fp)
    cnt, spc, bnd, viol = fp
    if check_monotone:
        assert viol == 0, "f is not monotone"
    pp = np.zeros(7)
    _lib.prime_pass(n, f, LD.X, LD.L, LD.n_entries, LD.n_primes, pp)
    lam_f, lam_wt, lam_cwt, dl, ul, nprime_f, ul_slack = pp
    # even y = 2^m (m >= 1, Lambda = log 2): the j = 0 upper neighbour 2^m + 1 <-> v = 2^(m-1)
    ul_even = LOG2 * sum(int(f[1 << (m - 1)]) for m in range(1, n))
    ul += ul_even
    ul_slack += ul_even  # f(2^m) = 0 always
    mu = cnt / N
    s1hat = ((n - 1) * cnt - 2.0 * spc) / N  # sum_{j>=1} fhat({j})
    infl = 2.0 * mu + 2.0 * bnd / N  # Inf_0 = 2 mu (f supported on odd), Inf_j = 2 B_j / 2^n
    out = dict(
        n=n, count=int(cnt), mu=mu, nprimes_f=int(nprime_f),
        sumLf=lam_f,
        R=(lam_f / (2.0 * cnt)) if cnt > 0 else float("nan"),
        E=(lam_f - 2.0 * cnt) / N,
        I=infl, s1hat=s1hat, viol=int(viol),
        DL=dl / N, UL=ul / N,
        S1_rhs=lam_wt / N, S2_rhs=lam_cwt / N,
        DL_pred=(n - 1) * mu + s1hat, UL_pred=(n - 1) * mu - s1hat,
        S2_slack=ul_slack / N,
    )
    out["S1_ok"] = out["DL"] <= out["S1_rhs"] * (1 + 1e-12) + 1e-12
    out["S2_ok"] = out["UL"] >= out["S2_rhs"] * (1 - 1e-12) - 1e-12
    out["dD"] = out["DL"] - out["DL_pred"]
    out["dU"] = out["UL"] - out["UL_pred"]
    # prime count version: #{p < 2^n : f(p) = 1} vs |f| * 2 / (n log 2)
    return out


def closure(d, w, gr_factor=0.5, verbose=False):
    """Exact max-weight up-set of the d-cube for int64 weights w. Returns (value, inU uint8, info)."""
    w = np.ascontiguousarray(w, dtype=np.int64)
    assert w.shape == (1 << d,)
    inU = np.zeros(1 << d, dtype=np.uint8)
    info = np.zeros(8, dtype=np.int64)
    val = _lib.closure_upset(d, w, inU, info, float(gr_factor), int(verbose))
    if info[4] & 8:
        raise OverflowError("int32 edge-flow overflow: rescale weights")
    assert info[4] == 7, f"closure certificate failed: flags={info[4]}"
    return int(val), inU, info


CLOSURE_SCALE = 2 ** 16


def lambda_weights(lam_odd, t, sign=+1, scale=CLOSURE_SCALE):
    """int64 weights sign * (Lambda - t) on the odd subcube, rounded at resolution 1/scale."""
    w = np.rint(scale * lam_odd).astype(np.int64) - int(round(scale * t))
    return w if sign > 0 else -w


def fmt(x, k=4):
    if isinstance(x, float):
        if x != x:
            return "nan"
        return f"{x:.{k}g}" if abs(x) < 1e-3 or abs(x) >= 1e5 else f"{x:.{k}f}"
    return str(x)
