"""Auditor A: the excluded energy E = 0: L(0)/(lambda sqrt(q eps)) and L(0)/L_*(0); and exactly rational alpha = 1/Q for one fixed x."""
import random, math; from lyaplib import *; from predict2 import *
rng = random.Random(4)
for q, p in ((1, 0), (3, 1), (2, 1)):
    for eps0 in (1e-5, 1e-6):
        for A in (4.0, 8.0, 16.0, 32.0):
            e0 = eps_generic(q, eps0); lam = A * math.sqrt(q * float(e0)); m, sd = lyap(p, q, e0, 0.0, lam, int(3e7 if eps0 > 5e-6 else 1e8), rng); print("E=0 q=%d eps=%.0e A=%4.0f: L/L_* = %.4f (%.4f)   A L/L_* = %.3f   L/(lambda sqrt(q eps)) = %.4f" % (q, eps0, A, m * 16 / lam**2, sd * 16 / lam**2, A * m * 16 / lam**2, m / (lam * math.sqrt(q * float(e0)))))
print("rational alpha = 1/Q, Q = 10^5, x fixed, 16 phases y:")
Q = 10**5
for x in (GOLD, math.sqrt(2) - 1, math.pi - 3):
    for vr, A in ((.226, 6.0), (.314, 8.0), (.182, 12.0)):
        a = round(Fr(1, Q) * M64); X = round(Fr(x) * M64); C = Case(0, 1, Fr(1, Q), 0, Fr(vr).limit_denominator(1000), A, .1, .2); nb = 20
        th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[X] * W); buf = np.zeros(nb * W); L8.lyap8(a, th, d, 5 * 10**7, C.E, C.lam, nb, buf.ctypes.data_as(ctypes.POINTER(D))); B = buf.reshape(nb, W)[1:]; L0 = C.s**2 / 4 / Q
        print("  x=%.6f varrho=%.3f A=%2.0f: L_x/L_* = %.4f (%.4f)   prediction %.4f" % (x, vr, A, B.mean() / L0, B.std(ddof=1) / math.sqrt(B.size) / L0, predict2(C)[0] / (C.s**2 / 4)))
