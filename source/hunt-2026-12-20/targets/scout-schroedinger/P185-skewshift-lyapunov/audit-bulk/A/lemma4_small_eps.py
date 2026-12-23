"""Auditor A, Lemma 4: cone condition (4.3) with EXACT cell matrices (interaction picture) at the best height tau in [1/4,1/2].
Cone K_K: |ell_+(z_K^+).v| >= ||v||/10, ell_+ = (1, (b_1/a_1) e^{-i z_K^+}), constants from the asymptotic formulas (T -> infinity). Tested: every v in the cone of cell K goes to the cone of cell K-1,
growth >= (1/40) |a|^2 |f_1(z_K)|; also the number |ell_+(z_{K-1}^+).e| >= 0.6. Worst case over the cone computed on its boundary (and interior samples)."""
import sys, time, random
from predict2 import *
random.seed(3); t0 = time.time()
def consts(C):
    """b_1/a_1 with the phases chi_1, chi_2 in the limit T -> infinity: M_+ = e^{i chi_2 s3} U_+ e^{i chi_1 s3}: b_1/a_1 = (b/a) e^{-2 i chi_1}"""
    v = float(C.vr * C.ell); l = float(C.ell); w = 1e-7 * v; Tp = w * math.sqrt(float(C.eps)); c = C.s**2 / (4 * math.pi); u, d = theta_inf(C.s); b = u * cmath.exp(1j * SIGN * c * math.log(Tp))
    chi1 = -C.dsum(-l / 2, -v - w); return b * cmath.exp(-2j * chi1) * math.sqrt(1 - math.exp(-C.s**2 / 4))
def zp(C, tau):
    ph = lambda j: cmath.phase(C.B[j % C.q]); return C.Gamma() + 1j * tau + ph(C.K - C.h) - ph(C.K) + 2 * math.pi * frac(C.vr / C.q * C.c) - 2 * math.pi * frac(C.vr**2 * C.ell / (2 * C.q))
print("  p/q  h  varrho  A    s     eps    tau   min_G|f1| | cells | min over cells, v: |ell_+ . T v|/|T v|   min growth/(|a|^2|f_1(z_K)|)   min growth   min |ell_+(K-1).T v|/||Tv|| for the next cell")
for p, q, h, vr, A, eps0 in ((1, 3, 1, .27, 12, 1e-6), (1, 3, 1, .27, 12, 1e-7), (1, 3, 1, .27, 12, 1e-8), (1, 3, 1, .27, 12, 1e-9), (2, 5, 3, .33, 12, 1e-6), (2, 5, 3, .33, 12, 1e-7), (2, 5, 3, .33, 12, 1e-8), (2, 5, 3, .33, 12, 1e-9), (3, 7, 5, .2, 10, 1e-8)):
    C = Case(p, q, eps0 * 1.0123, h, Fr(vr).limit_denominator(10**6), A, random.random(), random.random()); k1, d = kappa1_inf(C); s = C.s
    G = np.linspace(0, 2 * np.pi, 20001); best = (0, 0)
    for tau in np.linspace(.25, .5, 126):
        z = G + 1j * tau; ze = s * np.cos(z + np.pi / 4); m = np.min(np.abs(np.exp(1j * ze) + k1 * np.exp(2j * z - 1j * ze)))
        if m > best[0]: best = (m, tau)
    tau = best[1]; cc = consts(C); r = [9, 9, 9e99]; ncell = 24 if eps0 > 5e-9 else 8
    for K in range(ncell):
        C.setK(-K); X = C.exact(tau); lp = np.array([1, cc * cmath.exp(-1j * zp(C, tau))]); C2z = C.Gamma() + 1j * tau; ze = s * cmath.cos(C2z + math.pi / 4); f = abs(cmath.exp(1j * ze) + k1 * cmath.exp(2j * C2z - 1j * ze)); C.setK(-K - 1); ln = np.array([1, cc * cmath.exp(-1j * zp(C, tau))])
        n2 = np.linalg.norm(lp); e1 = lp.conj() / n2; e2 = np.array([-lp[1], lp[0]]) / n2      # lp.e1 = n2, lp.e2 = 0
        for ph in np.linspace(0, 2 * np.pi, 73)[:-1]:
            for co in (0.1 / n2, 0.2, 0.5, 0.9, 1.0):
                v = co * e1 + math.sqrt(1 - co * co) * cmath.exp(1j * ph) * e2; w = X @ v; g = np.linalg.norm(w); r[0] = min(r[0], abs(ln @ w) / g); r[1] = min(r[1], g / (math.exp(s * s / 4) * f)); r[2] = min(r[2], g)
    print("  %d/%d  %d   %.2f  %4.1f %5.2f  %.0e  %.3f  %.3f    | %3d   | %.3f    %.4f    %.3e" % (p, q, h, vr, A, s, eps0, tau, best[0], ncell, r[0], r[1], r[2])); sys.stdout.flush()
print("needed: first number >= 0.1, second >= 1/40 = 0.025.   time %.0f s" % (time.time() - t0))
