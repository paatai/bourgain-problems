"""growth() of bigA.py as a module"""
import sys, time, random, ctypes
from predict2 import *; from lyaplib import L8, W, D, M64, eps_generic
rng = random.Random(79); t0 = time.time()
def growth(p, q, eps, E, lam, cells):
    a = round((Fr(p, q) + Fr(eps)) * M64) % M64; th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); ell = 1 / (q * float(eps)); per = round(ell / 64) * 64
    buf = np.zeros((cells + 1) * W); L8.lyap8(a, th, d, per * (cells + 1), E, lam, cells + 1, buf.ctypes.data_as(ctypes.POINTER(D))); B = buf.reshape(cells + 1, W)[1:] * ell
    return B.mean(), B.mean(axis=0).std(ddof=1) / math.sqrt(W)
