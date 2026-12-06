"""ctypes wrapper for extra.c (FWHT, single-flip local search, greedy up-closure)."""
import ctypes
import os
import subprocess

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "extra.c")
SO = os.path.join(HERE, "libextra.so")
if (not os.path.exists(SO)) or os.path.getmtime(SO) < os.path.getmtime(SRC):
    subprocess.check_call(["gcc", "-O3", "-march=native", "-fopenmp", "-shared", "-fPIC", SRC, "-o", SO, "-lm"])
_lib = ctypes.CDLL(SO)
_u8p = np.ctypeslib.ndpointer(dtype=np.uint8, flags="C_CONTIGUOUS")
_f64p = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
_f32p = np.ctypeslib.ndpointer(dtype=np.float32, flags="C_CONTIGUOUS")
_lib.fwht.restype = None
_lib.fwht.argtypes = [_f64p, ctypes.c_int]
_lib.local_flip.restype = ctypes.c_int64
_lib.local_flip.argtypes = [ctypes.c_int, _f64p, _u8p, ctypes.c_int]
_lib.greedy_upclose.restype = ctypes.c_int64
_lib.greedy_upclose.argtypes = [ctypes.c_int, _f32p, _u8p, ctypes.c_int, _f32p]


def fwht(a):
    a = np.ascontiguousarray(a, dtype=np.float64)
    n = int(np.log2(len(a)))
    assert len(a) == 1 << n
    _lib.fwht(a, n)
    return a


def local_flip(d, w, U, max_sweeps=200):
    w = np.ascontiguousarray(w, dtype=np.float64)
    assert U.dtype == np.uint8 and U.flags["C_CONTIGUOUS"]
    return int(_lib.local_flip(d, w, U, max_sweeps))


def greedy_upclose(d, w, U, lmin):
    w = np.ascontiguousarray(w, dtype=np.float32)
    G = np.empty(1 << d, dtype=np.float32)
    return int(_lib.greedy_upclose(d, w, U, lmin, G))
