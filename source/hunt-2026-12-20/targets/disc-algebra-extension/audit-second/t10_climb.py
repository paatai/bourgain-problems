"""AI-generated (second audit of P027). Starts from the certificate of the first audit (audit/analogue_D24_lam2.5.npz, quotient 1.068),
dilates it (z -> z^2 keeps the quotient) and improves it with the two convex steps of t10_circle.py, for D = 24, 48, 96, ... and eps going down."""
import sys, time, numpy as np
from t10_circle import *
q = np.load("../audit/analogue_D24_lam2.5.npz"); D, d = 24, 48; L = 8 * d; g = np.zeros(L, complex); g[np.arange(-d, d + 1)] = q["g"]
rng = np.random.default_rng(3); eps_list = [float(t) for t in sys.argv[1].split(",")]; tmax = float(sys.argv[2]); it = int(sys.argv[3])
T0 = time.time(); allbest = {}
for eps in eps_list:
    if eps != eps_list[0]: g = dil(g, 2); D *= 2; d *= 2
    t0 = time.time(); L = len(g); k = fr(L); best = climb(g, eps, D, d, 40, it)
    for s in range(3):
        if time.time() - T0 > tmax: break
        z = np.zeros(L, complex); fz = rng.choice(np.arange(-D, D + 1), 12); z[fz % L] = rng.normal(size=12) + 1j * rng.normal(size=12)
        b2 = climb(best[2] + 0.1 * z / np.abs(f2(z)).max(), eps, D, d, 40, it)
        if b2[0] > best[0]: best = b2
    v, p, g = best; r = verify(p, g, eps, D, d)
    print(f"eps={eps} (1/eps^2={eps**-2:5.1f}) D={D:4d} d={d:4d}: quotient on T >= {r[0]:.4f} (||w|| <= {r[1]:.4f}, every extension >= {r[2]:.4f})  {time.time()-t0:.0f} s", flush=True)
    np.savez_compressed("t10_best.npz", p=p, g=g, eps=eps, D=D, d=d)
    if time.time() - T0 > tmax: break
