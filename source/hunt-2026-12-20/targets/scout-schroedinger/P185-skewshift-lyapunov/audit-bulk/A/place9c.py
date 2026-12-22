"""Auditor A, place (9), eps = 1e-6: L/L_* against 1 and against the sharper prediction; 10 energies for each q = 1, 2, 3 and A = 6, 8, 12."""
import sys, time, random
from predict2 import *; from lyaplib import lyap, eps_generic
rng = random.Random(61); t0 = time.time(); st = []
print("  p/q  h  varrho  ||2qk/pi||    E       A      s    |  L/L_*  (+-)    pred/L_*  | (L-pred)/L_*  in units of the error bar")
for q in (1, 2, 3):
    for A in (6.0, 8.0, 12.0):
        for i in range(10):
            h = rng.randrange(q); vr = Fr(rng.randint(600, 4400), 10000); p = 0 if q == 1 else rng.choice([r for r in range(1, q) if math.gcd(r, q) == 1]); e0 = eps_generic(q, 1e-6); C = Case(p, q, e0, h, vr, A, rng.random(), rng.random()); L0 = C.s**2 / 4 / float(C.ell)
            m, sd = lyap(p, q, e0, C.E, C.lam, 120000000, rng); P = predict2(C)[0] / (C.s**2 / 4); r = m / L0; e_ = sd / L0; st.append((q, A, r, e_, P, abs(C.E)))
            print("  %d/%d  %d  %.4f   %.3f   %+.4f  %4.1f  %6.2f | %.4f (%.4f)  %.4f   | %+.4f   %+.1f" % (p, q, h, float(vr), min(2 * float(vr), 1 - 2 * float(vr)), C.E, A, C.s, r, e_, P, r - P, (r - P) / e_)); sys.stdout.flush()
a = np.array(st); d = a[:, 2] - a[:, 4]
print("all %d energies: L/L_* in [%.3f, %.3f];  rms of L/L_* - 1: %.4f;  rms of (L - pred)/L_*: %.4f;  rms error bar: %.4f;  median |difference|/error bar: %.2f" % (len(a), a[:, 2].min(), a[:, 2].max(), np.sqrt(np.mean((a[:, 2] - 1)**2)), np.sqrt(np.mean(d**2)), np.sqrt(np.mean(a[:, 3]**2)), np.median(np.abs(d) / a[:, 3])))
for A in (6.0, 8.0, 12.0): b = a[a[:, 1] == A]; print("  A = %4.1f: L/L_* in [%.3f, %.3f], rms of the ratio - 1: %.4f, rms of (L-pred)/L_*: %.4f" % (A, b[:, 2].min(), b[:, 2].max(), np.sqrt(np.mean((b[:, 2] - 1)**2)), np.sqrt(np.mean((b[:, 2] - b[:, 4])**2))))
print("time %.0f s" % (time.time() - t0))
