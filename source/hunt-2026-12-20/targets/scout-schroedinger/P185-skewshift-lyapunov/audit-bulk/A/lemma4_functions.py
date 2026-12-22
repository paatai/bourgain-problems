"""Auditor A, Lemma 4: cone condition (4.3) with EXACT cell matrices (interaction picture) at the best height tau in [1/4,1/2].
Cone K_K: |ell_+(z_K^+).v| >= ||v||/10, ell_+ = (1, (b_1/a_1) e^{-i z_K^+}), constants from the asymptotic formulas (T -> infinity). Tested: every v in the cone of cell K goes to the cone of cell K-1,
growth >= (1/40) |a|^2 |f_1(z_K)|; also the number |ell_+(z_{K-1}^+).e| >= 0.6. Worst case over the cone computed on its boundary (and interior samples)."""
import sys, time, random
from predict2 import *

def consts(C):
    """b_1/a_1 with the phases chi_1, chi_2 in the limit T -> infinity: M_+ = e^{i chi_2 s3} U_+ e^{i chi_1 s3}: b_1/a_1 = (b/a) e^{-2 i chi_1}"""
    v = float(C.vr * C.ell); l = float(C.ell); w = 1e-7 * v; Tp = w * math.sqrt(float(C.eps)); c = C.s**2 / (4 * math.pi); u, d = theta_inf(C.s); b = u * cmath.exp(1j * SIGN * c * math.log(Tp))
    chi1 = -C.dsum(-l / 2, -v - w); return b * cmath.exp(-2j * chi1) * math.sqrt(1 - math.exp(-C.s**2 / 4))
def zp(C, tau):
    ph = lambda j: cmath.phase(C.B[j % C.q]); return C.Gamma() + 1j * tau + ph(C.K - C.h) - ph(C.K) + 2 * math.pi * frac(C.vr / C.q * C.c) - 2 * math.pi * frac(C.vr**2 * C.ell / (2 * C.q))
