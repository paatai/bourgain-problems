# Audit of P069: long orbits of K -> N(Pi K), started near the cylinder C (geometric map of t3_dynamics_geometry.py).
# Printed: F = int sqrt(rz) dS_K and its growth factor; P(K) = |Pi K|/|K|^2; sup-distance of h_K to h_C and to the
# John ellipsoid E_0; monotonicity of P.   sqrt(pi) m = 1.351956..., P(C) = 8, P(ball) = 3 pi^2/4 = 7.402203...
import numpy as np, time
from t3_dynamics_geometry import *
C0 = SS + h0*CC
E0 = np.sqrt(SS**2+(h0*CC)**2)
def F(H):
    ww, _, _ = surf(H); return float(np.sum(ww*np.sqrt(S*Cc)))
one = LD(1)
def Pet(H): return float(vol(full(H, one, one))/vol(H)**2)
print("discretised P(C) = %.6f, P(E_0) = %.6f" % (Pet(C0), Pet(E0)))
def chamfer(t0, A):
    k = int(np.argmin(np.abs(tg-t0))); s, c = S[k], Cc[k]; e = A*min(s, c)
    return np.maximum((1-e/s)*SS+h0*CC, SS+(h0-e/c)*CC)
starts = {"C + 1e-5*ball": C0+LD('1e-5'),
          "chamfer t0=0, 1e-6": chamfer(0, LD('1e-6')),
          "chamfer t0=+4, 1e-5": chamfer(4, LD('1e-5')),
          "chamfer t0=-4, 1e-5": chamfer(-4, LD('1e-5')),
          "shallow cones, 1e-3": np.maximum(C0, h0*(1+LD('1e-3'))*CC)}
STEPS = 75
for name, K in starts.items():
    t = time.time(); f0 = F(K); p0 = Pet(K); inc = -9; ratios = []
    print("\n%s" % name)
    print(" step   F=int sqrt(rz)dS   ratio    P(K)       |h_K-h_C|   |h_K-h_E0|")
    for k in range(STEPS+1):
        if k in (0, 1, 2, 3, 4, 6, 8, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75):
            print("%4d    %.6e   %s  %.6f   %.3e   %.3e" % (k, f0, "%.5f" % ratios[-1] if ratios else "   -   ", p0, float(np.max(np.abs(K-C0))), float(np.max(np.abs(K-E0)))), flush=True)
        K = Phi(K)[0]; f1 = F(K); p1 = Pet(K)
        ratios.append(f1/f0); inc = max(inc, p1-p0); f0, p0 = f1, p1
    print("largest increase P(K_{k+1})-P(K_k) over the run: %.2e   (%.0f s)" % (inc, time.time()-t), flush=True)
