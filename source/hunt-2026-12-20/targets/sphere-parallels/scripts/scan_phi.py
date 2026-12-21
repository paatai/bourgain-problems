import sys, numpy as np
from asymptotic import Phi
cs = [int(z) for z in sys.argv[1].split(',')]
nt = int(sys.argv[2])
for c in cs:
    rhomax = (1 - 1/c) ** 0.5
    vals = []
    for rho in np.linspace(0.01, rhomax, 40):
        ph, parts = Phi(rho, c, nt=nt)
        vals.append((ph, rho, parts))
    mn = min(vals, key=lambda z: z[0])
    print(f"c={c:6d} rho_max={rhomax:.4f}  min Phi={mn[0]:.4f} at rho={mn[1]:.3f}  (main={mn[2]['main']:.3f}, I1={mn[2]['I1']:.3f}, I2={mn[2]['I2']:.3f});  Phi at rho_max: {vals[-1][0]:.4f}", flush=True)
