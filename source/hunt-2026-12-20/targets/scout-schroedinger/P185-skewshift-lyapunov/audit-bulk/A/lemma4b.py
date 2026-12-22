"""Auditor A: why is the growth in lemma4.py small for 1/3 and 2/5? Entry by entry comparison: exact ell_-(z^-).[...] against f_1, per cell, for v = best vector."""
import sys, random
from predict2 import *
from lemma4_functions import consts, zp
random.seed(3)
for p, q, h, vr, A, eps0, tau in ((1, 3, 1, .27, 12, 1e-6, .5), (1, 3, 1, .27, 12, 1e-7, .5), (2, 5, 3, .33, 12, 1e-6, .394), (2, 5, 3, .33, 12, 1e-7, .394)):
    C = Case(p, q, eps0 * 1.0123, h, Fr(vr).limit_denominator(10**6), A, random.random(), random.random()); k1, d = kappa1_inf(C); s = C.s; cc = consts(C)
    print("p/q=%d/%d s=%.2f eps=%.0e tau=%.3f: K mod q, Gamma, |f_1| predicted, |f_1| from exact cell (= |T e1| / (|a|^2 n2 |e|)), ratio" % (p, q, s, eps0, tau))
    for K in range(12):
        C.setK(-K); X = C.exact(tau); lp = np.array([1, cc * cmath.exp(-1j * zp(C, tau))]); z = C.Gamma() + 1j * tau; ze = s * cmath.cos(z + math.pi / 4); f = abs(cmath.exp(1j * ze) + k1 * cmath.exp(2j * z - 1j * ze))
        n2 = np.linalg.norm(lp); w = X @ (lp.conj() / n2); fe = np.linalg.norm(w) / (math.exp(s * s / 4) * n2 * math.sqrt(1 + abs(k1) * math.exp(2 * tau)))
        print("   K=%3d mod %d = %d  G=%+.3f   %.4f  %.4f   %.3f" % (-K, q, (-K) % q, C.Gamma(), f, fe, fe / f))
