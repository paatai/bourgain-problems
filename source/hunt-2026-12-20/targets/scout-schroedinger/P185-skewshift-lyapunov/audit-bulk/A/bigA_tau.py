"""Auditor A, Section 7 of the report, Steps 1 and 3 for the original operator at complex phase and A = 70:
   lower bound of Step 1:  2log|a| + m(tau) + 2 tau  (m by quadrature; expected to be the exact value up to o(1)),
   lower bound with Step 2: s^2/4 + (2/pi) B + tau - 0.50125/B,   upper bound (7.12): s^2/4 + 2 log(2 cosh tau) + (2/pi) s sinh tau.
   One x and 16 equally spaced y (average over y at fixed x, as in the proof); the error bar comes from the different cells.
   tau from the rule (7.7) in [s^{-1/2}, 2.7 s^{-1/2}], and 2 tau, and 0."""
import sys, time, random
from predict2 import *; from lyaplib import *
LC = ctypes.CDLL(os.path.join(HERE, "lyap8c.so")); LC.lyap8c.argtypes = [ctypes.c_uint64, P64, P64, ctypes.c_long, D, D, D, ctypes.c_int, ctypes.POINTER(D)]; LC.lyap8c.restype = None
rng = random.Random(185); t0 = time.time(); G = 2 * np.pi * (np.arange(400001) + .5) / 400001
def lyapc(C, tau, cells):
    ell = float(C.ell); per = round(ell / 64) * 64; nb = cells + 1; y0 = rng.getrandbits(64); d0 = rng.getrandbits(64); th = (ctypes.c_uint64 * W)(*[(y0 + w * (M64 // W)) % M64 for w in range(W)]); d = (ctypes.c_uint64 * W)(*[d0] * W); buf = np.zeros(nb * W)
    LC.lyap8c(C.a % M64, th, d, per * nb, C.E, C.lam, tau, nb, buf.ctypes.data_as(ctypes.POINTER(D))); B = buf.reshape(nb, W)[1:] * ell; m = B.mean(axis=1); return m.mean(), m.std(ddof=1) / math.sqrt(cells)
for p, q, h, vr, A, eps0, cells in ((0, 1, 0, .35, 70, 3e-8, 8), (1, 2, 1, .2, 70, 3e-8, 14), (1, 3, 1, .2, 70, 3e-8, 20), (2, 5, 2, .3, 70, 1e-8, 12)):
    C = Case(p, q, eps_generic(q, eps0), h, Fr(vr).limit_denominator(10**6), A, rng.random(), rng.random()); k1, _ = kappa1_inf(C); s = C.s; beta = math.pi / 2 - cmath.phase(k1); Ps = 0 if math.cos(beta) >= 0 else math.pi
    lo = 2 * s * math.cosh(s**-.5); m_ = math.ceil((lo - Ps) / (2 * math.pi)); tb = math.acosh((Ps + 2 * math.pi * m_) / (2 * s))
    print("p/q=%d/%d h=%d varrho=%.2f A=%.0f s=%.3f eps=%.1e X=%.3f  tau=%.4f in [%.4f, %.4f]   (all values minus s^2/4)" % (p, q, h, vr, A, s, float(C.eps), s * s * math.sqrt(q * float(C.eps)), tb, s**-.5, 2.7 * s**-.5)); sys.stdout.flush()
    for tau in (0, tb, 2 * tb):
        m, sd = lyapc(C, tau, cells); ze = s * np.cos(G + 1j * tau + np.pi / 4); af = np.abs(np.exp(1j * ze) + k1 * np.exp(2j * (G + 1j * tau) - 1j * ze)); f = float(np.mean(np.log(af))); Bh = s * math.sinh(tau)
        print("    tau=%.4f: ell L(tau) = %8.3f (%.3f) | Step 1: %8.3f | Step 1+2: %s | upper bound (7.12): %8.3f | min|f_1| = %.3f" % (tau, m - s * s / 4, sd, f + 2 * tau, "%8.3f" % (2 / math.pi * Bh + tau - .50125 / Bh) if tau else "    -   ", 2 * math.log(2 * math.cosh(tau)) + 2 / math.pi * Bh, af.min())); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
