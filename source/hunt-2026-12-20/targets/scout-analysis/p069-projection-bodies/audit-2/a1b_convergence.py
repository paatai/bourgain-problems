# AUDIT-2, test 1b (AI-generated referee code).  Is the difference between (1.7) and direct geometry in a1_formulas.txt only the
# discretisation error of the direct side?  Same bodies and same 7 values of s; Pi K is computed with M normal angles, M = 1500 ... 12000.
# Printed: max over s of |rho_direct(s) - rho_claimed(s)| / rho(oo).  A wrong formula would give a difference that stays when M grows.
import os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from revbody import grid
from a1_formulas import bodies, claimed

SV = np.array([0.01, 0.1, 0.5, 1.0, 2.0, 10.0, 100.0])
SIZES = (1500, 3000, 6000, 12000)

if __name__ == "__main__":
    for n in (3, 4):
        for name, K in bodies(n):
            if name == "cylinder":
                continue
            rho, rinf = claimed(K, SV)[2:4]
            aa = np.arctan(SV); err = []
            for M in SIZES:
                h, dh = K.Pi(grid(M, 1e-7, 1e7)).hPi(aa)
                err.append(np.max(np.abs(h * np.sin(aa) + dh * np.cos(aa) - rho)) / rinf)
            print(f"n={n} {name:34s}" + "".join(f"  M={M}: {e:.1e}" for M, e in zip(SIZES, err)), flush=True)
