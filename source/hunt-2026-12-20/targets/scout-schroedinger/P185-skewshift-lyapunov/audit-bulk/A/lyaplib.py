"""Auditor A: Lyapunov exponent with error bar, exact phases"""
import ctypes, os, math, random
import numpy as np
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); L8 = ctypes.CDLL(os.path.join(HERE, "lyap8.so")); W = 16
P64 = ctypes.POINTER(ctypes.c_uint64); D = ctypes.c_double
L8.lyap8.argtypes = [ctypes.c_uint64, P64, P64, ctypes.c_long, D, D, ctypes.c_int, ctypes.POINTER(D)]; L8.lyap8.restype = None
M64 = 1 << 64; GOLD = (math.sqrt(5) - 1) / 2
def eps_generic(q, eps):
    """eps' near eps with 1/(q^2 eps') = N + golden mean: Gamma_K is then well distributed along an orbit"""
    return 1 / (q * q * (Fr(round(1 / (q * q * eps))) + Fr(GOLD)))
def lyap(p, q, eps, E, lam, n, rng, nb=20):
    a = round((Fr(p, q) + Fr(eps)) * M64) % M64; th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)])
    buf = np.zeros(nb * W); L8.lyap8(a, th, d, n, E, lam, nb, buf.ctypes.data_as(ctypes.POINTER(D))); B = buf.reshape(nb, W)[1:]      # first block dropped (transient)
    return B.mean(), B.std(ddof=1) / math.sqrt(B.size)
