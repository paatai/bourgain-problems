"""Auditor A, Lemma 5.2: (N_lambda(E) - N_0(E)) q / eta from sign changes (Sturm), for growing q at fixed eta.  N_0 = 1 - kappa/pi, number of sign changes = n (1 - N_lambda).
sin kappa >= 0.3, || 2 q kappa/pi || >= rho = 0.1.  The number (N_lambda - N_0) q/eta = - (rotation of a over one cell)/pi must stay bounded when q grows and eta -> 0."""
import ctypes, os, math, random, time
import numpy as np
from fractions import Fraction as Fr
here = os.path.dirname(os.path.abspath(__file__)); so = os.path.join(here, "rot.so"); assert os.system("gcc -O3 -march=native -ffast-math -fopenmp-simd -shared -fPIC -o %s %s -lm" % (so, os.path.join(here, "rot.c"))) == 0
L = ctypes.CDLL(so); W = 16; P = ctypes.POINTER(ctypes.c_uint64); D = ctypes.c_double; L.rot.argtypes = [ctypes.c_uint64, P, P, ctypes.c_long, D, D, ctypes.POINTER(D)]; L.rot.restype = None
rng = random.Random(9); t0 = time.time(); M64 = 1 << 64; G = Fr((math.sqrt(5) - 1) / 2)
print("max over energies of |N_lambda - N_0| q/eta (all energies: 10 random and the edge case || 2 q kappa/pi || = 0.1)")
for A in (3, 6):
    for N in (64, 1024, 16384):
        for p, q in ((0, 1), (5, 8), (21, 34), (89, 144), (377, 610), (83, 1337)):
            eta = 1 / (N + G); eps = eta / q**2; ell = q / float(eta); n = int(max(40 * ell, 4e6)) & ~63
            if n * 16 * 11 > 1.2e10: continue
            r = []; st = []
            for i in range(11):
                while True:
                    k = rng.uniform(0, math.pi)
                    if i == 0: k = (round(2 * q * k / math.pi) + .1) * math.pi / (2 * q)
                    u = 2 * q * k / math.pi
                    if math.sin(k) >= .3 and (i == 0 or abs(u - round(u)) >= .1): break
                lam = A * math.sqrt(q * float(eps)); a = round((Fr(p, q) + eps) * M64) % M64
                th = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); d = (ctypes.c_uint64 * W)(*[rng.getrandbits(64) for _ in range(W)]); o = (D * W)()
                L.rot(a, th, d, n, 2 * math.cos(k), lam, o); s = np.array(o[:]) / n; v = -(s.mean() - k / math.pi) * ell; r.append(v); st.append(s.std() / 4 * ell)
            print("  A = %d  1/eta = %5d.6  %4d/%-5d | min %.4f  max %.4f  at the edge: %.4f  stat. error %.4f  [%.0f s]" % (A, N, p, q, min(r), max(r), r[0], max(st), time.time() - t0), flush=True)
