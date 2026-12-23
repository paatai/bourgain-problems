"""Auditor A, Section 5: ell*L(tau) for tau in [0,1] by direct iteration at complex phase, against
   s^2/4 + mean_G log|f_1(G+i tau)| + [2 tau + log|kappa|]   (tau > 0),   mean over G by quadrature; upper bound (5.1); convexity; slopes."""
import sys, time, random
from predict2 import *; from lyaplib import *
LC = ctypes.CDLL(os.path.join(HERE, "lyap8c.so")); LC.lyap8c.argtypes = [ctypes.c_uint64, P64, P64, ctypes.c_long, D, D, D, ctypes.c_int, ctypes.POINTER(D)]; LC.lyap8c.restype = None
def lyapc(C, tau, n, rng, nb=20):
    th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); buf = np.zeros(nb * W)
    LC.lyap8c(C.a % M64, th, d, n, C.E, C.lam, tau, nb, buf.ctypes.data_as(ctypes.POINTER(D))); B = buf.reshape(nb, W)[1:]; return B.mean(), B.std(ddof=1) / math.sqrt(B.size)
rng = random.Random(77); t0 = time.time(); G = 2 * np.pi * (np.arange(40001) + .5) / 40001
for p, q, h, vr, A, eps0, n in ((0, 1, 0, .3, 8, 1e-5, 2e7), (1, 2, 1, .3, 8, 1e-5, 2e7), (1, 3, 1, .27, 9, 3e-6, 4e7)):
    C = Case(p, q, eps_generic(q, eps0), h, Fr(vr).limit_denominator(10**6), A, rng.random(), rng.random()); k1, d = kappa1_inf(C); s = C.s; l = float(C.ell); prev = None; Ls = []
    print("p/q=%d/%d h=%d varrho=%.2f A=%.0f s=%.3f eps=%.1e s^2/4=%.3f   tau: ell L(tau) (+-) | predicted | difference | slope to the previous tau | predicted slope" % (p, q, h, vr, A, s, float(C.eps), s * s / 4))
    for tau in (0, .02, .05, .1, .15, .2, .25, .3, .35, .4, .45, .5, .6, .7, .8, .9, 1.0):
        m, sd = lyapc(C, tau, int(n), rng); z = G + 1j * tau; ze = s * np.cos(z + np.pi / 4); f = float(np.mean(np.log(np.abs(np.exp(1j * ze) + k1 * np.exp(2j * z - 1j * ze))))); P = s * s / 4 + f + (max(0, 2 * tau + math.log(abs(k1))))
        Ls.append((tau, m * l, P)); sl = "" if len(Ls) < 2 else "%6.2f   %6.2f" % ((Ls[-1][1] - Ls[-2][1]) / (tau - Ls[-2][0]), (P - Ls[-2][2]) / (tau - Ls[-2][0])); print("    %.2f: %8.3f (%.3f) | %8.3f | %+.3f | %s" % (tau, m * l, sd * l, P, m * l - P, sl)); sys.stdout.flush()
    cv = min((Ls[i + 1][1] - Ls[i][1]) / (Ls[i + 1][0] - Ls[i][0]) - (Ls[i][1] - Ls[i - 1][1]) / (Ls[i][0] - Ls[i - 1][0]) for i in range(1, len(Ls) - 1)); print("    smallest increase of the slope: %.2f;  ell L(1) - s^2/4 = %.2f, bound of the object: C(1+s), 2 s sinh 1 = %.2f" % (cv, Ls[-1][1] - s * s / 4, 2 * s * math.sinh(1)))
print("time %.0f s" % (time.time() - t0))
