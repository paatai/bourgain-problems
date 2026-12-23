# AUDIT-2, test 3 (AI-generated referee code).  Orbits of the normalised map Phi(K) = N(Pi K), by direct geometry (revbody.py).
# Printed: Petty product P(K_j) (must be nonincreasing, Schneider), sup-distance of the meridian support functions to the ball and to
# the cylinder, flat top radius and belt of K_j.  Also the growth of P(C) - P(K_j) while the orbit is near the cylinder.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from revbody import *

def run(K, n, A, steps, tag):
    a = np.linspace(1e-6, np.pi / 2 - 1e-6, 1500)
    hB = np.ones_like(a); hC = np.sin(a) + np.cos(a)
    print(f"-- n={n}, start: {tag};  P(ball)={PB(n):.5f}, P(cyl)={cylinder(n).P(A):.5f}")
    K = K.normalised(); mono = True; last = 1e9; PC = cylinder(n).P(A); rows = []
    for j in range(steps + 1):
        L = K.Pi(A); P = L.volume() / K.volume() ** (n - 1)
        mono &= P <= last + 1e-7; last = P
        h = K.h(a)
        flat = K.r[1:][K.z[1:] >= K.z[0] * (1 - 1e-12)].max() if np.any(K.z[1:] >= K.z[0] * (1 - 1e-12)) else 0.0
        belt = K.z[:-1][K.r[:-1] >= K.r[-1] * (1 - 1e-12)].max() if np.any(K.r[:-1] >= K.r[-1] * (1 - 1e-12)) else 0.0
        rows.append((j, P, PC - P, np.abs(h - hB).max(), np.abs(h - hC).max(), flat, belt))
        K = L.normalised()
    for r in rows:
        if r[0] <= 8 or r[0] % 4 == 0:
            print("   j=%2d  P=%.6f  P(C)-P=%.3e  dist(ball)=%.4f  dist(cyl)=%.4f  flat top=%.4f  belt=%.4f" % r)
    print("   P nonincreasing:", mono)

if __name__ == "__main__":
    A = grid(900, 1e-8, 1e8)
    for n in (3, 4):
        e = 1e-3
        run(Rev([0, 1 - e, 1, 1], [1, 1, 1 - e, 0], n), n, A, 32 if n == 3 else 24, "chamfered cylinder, chamfer 0.001 (flat top .999, belt .999)")
        run(Rev([0, 0.05, 1], [1, 1, 0], n), n, A, 12, "truncated double cone, flat top .05")
        run(Rev([0, 1, 1], [1, 0.999, 0], n), n, A, 24, "cylinder with a cone of height .001 on it (no flat top, belt .999)")
