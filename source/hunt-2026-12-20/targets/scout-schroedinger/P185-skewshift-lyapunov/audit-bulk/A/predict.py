"""Auditor A: sharper prediction for ell*L(E) that follows from Lemmas 1 and 2 and (2.6) (own derivation, not in the object):
   ell L = 2 log|a| + mean_Gamma log|f_1(Gamma)| + O(e^{-s^2/4}),   f_1 = e^{i zeta} + kappa_1 e^{2iz - i zeta},   zeta = s cos(Gamma + pi/4),
   kappa_1 = -(conj(b)^2/|a|^2) exp(-2i(chi_2+chi_3)) exp(i chi'),
   mean log|f_1| = - Re sum_k (kappa_1 e^{-i pi/2})^k J_{2k}(2ks)/k.
Phases of a,b,chi_i from the cut-off T (independent of T for large T); the T sqrt(eps) phases inside of the windows are included (principal values)."""
import math, cmath
import numpy as np
from common import *
from scipy.special import jv
_cache = {}
def ab(s, T):
    k = (round(s, 12), T)
    if k not in _cache: _cache[k] = lz(s, T, 0.05)
    return _cache[k]
def kappa1(C, Ts=(37.0, 41.3, 46.1)):
    v = float(C.vr * C.ell); out = []
    for T in Ts:
        a, b = ab(C.s, T); w = T / math.sqrt(float(C.eps))
        chi = -(C.dsum(-v + w, -w) + C.dsum(w, v - w) + C.dsum(-v - w, -v + w) / 2 + C.dsum(v - w, v + w) / 2 + C.dsum(-w, w)); q = C.q
        ph = lambda j: cmath.phase(C.B[j % q]); cp = ph(C.K - C.h) + ph(C.K + C.h) - 2 * ph(C.K) - 4 * math.pi * frac(C.vr**2 * C.ell / (2 * q))
        # first order boundary terms of b at the cut-off: b_T = b_inf-part + O(1/T); averaged over three values of T
        out.append(-(b.conjugate()**2 / abs(b)**2) * cmath.exp(-2j * chi + 1j * cp))
    m = sum(out) / len(out); return m / abs(m) * (1 - math.exp(-C.s**2 / 4)), max(abs(o - m) for o in out)
def mean_log_f1(k1, s, N=20001):
    G = 2 * np.pi * (np.arange(N) + .5) / N; z = s * np.cos(G + np.pi / 4); return float(np.mean(np.log(np.abs(1 + k1 * np.exp(2j * G - 2j * z)))))
def series(k1, s, kmax=400): 
    w = k1 * cmath.exp(-1j * math.pi / 2); return -sum((w**k * jv(2 * k, 2 * k * s)).real / k for k in range(1, kmax))
def predict(C):
    k1, d = kappa1(C); return C.s**2 / 4 + series(k1, C.s), k1, d
if __name__ == "__main__":
    for s in (3.0, 5.0, 9.0):
        for ph in (0.3, 2.0): k1 = cmath.exp(1j * ph) * (1 - math.exp(-s * s / 4)); print(s, ph, mean_log_f1(k1, s), series(k1, s))
