"""Auditor A: as bigA_tau.py, first case (q = 1, varrho = .35, A = 70, same tau = 0.2808), eps = 3e-7, 1e-7, 3e-8, 1e-8, 3e-9: does the difference to Step 1 tend to 0?"""
import re
src = open("bigA_tau.py").read(); i = src.index("for p, q, h, vr, A, eps0, cells in"); exec(src[:i])
for eps0, cells in ((3e-7, 60), (1e-7, 30), (3e-8, 16), (1e-8, 8), (3e-9, 5)):
    C = Case(0, 1, eps_generic(1, eps0), 0, Fr(7, 20), 70, rng.random(), rng.random()); k1, _ = kappa1_inf(C); s = C.s
    # tau by the rule (7.7) for this kappa_1
    beta = math.pi / 2 - cmath.phase(k1); Ps = 0 if math.cos(beta) >= 0 else math.pi; m_ = math.ceil((2 * s * math.cosh(.25) - Ps) / (2 * math.pi)); tb = math.acosh((Ps + 2 * math.pi * m_) / (2 * s))
    m, sd = lyapc(C, tb, cells); ze = s * np.cos(G + 1j * tb + np.pi / 4); f = float(np.mean(np.log(np.abs(np.exp(1j * ze) + k1 * np.exp(2j * (G + 1j * tb) - 1j * ze)))))
    print("eps=%.0e X=%.3f tau=%.4f: ell L(tau) - s^2/4 = %8.3f (%.3f) | Step 1: %8.3f | difference %+.3f   difference/X %+.2f" % (eps0, s * s * math.sqrt(eps0), tb, m - s * s / 4, sd, f + 2 * tb, m - s * s / 4 - f - 2 * tb, (m - s * s / 4 - f - 2 * tb) / (s * s * math.sqrt(eps0)))); sys.stdout.flush()
print("time %.0f s" % (time.time() - t0))
