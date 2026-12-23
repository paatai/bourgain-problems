# Second audit of Theorem U / Lemma 5.2: driver for u3_lyap.c.  Same s, rho, eta for many p/q; if the theorem is right, L/L_* and (N_lam-N_0)q/eta depend on q only through O(sqrt(eta) log) and the statistical error.
import subprocess, sys, time
from u1_weyl_sup import cf
eta = float(sys.argv[1]); cap = float(sys.argv[2]); cells = int(sys.argv[3]); fh = float(sys.argv[4]); ss = [float(v) for v in sys.argv[5].split(',')]; rhos = [float(v) for v in sys.argv[6].split(',')]; qmax = int(sys.argv[7])
fam = [("q = 1", 0, 1), ("q = 2", 1, 2), ("golden", 8, 13), ("golden", 55, 89), ("golden", 610, 987), ("golden", 4181, 6765), ("all digits 2",) + cf([2] * 7), ("[16,9,4,1]",) + cf([16, 9, 4, 1]), ("[56,14]",) + cf([56, 14]), ("[2,14,1,2,1,14,1,1,2]",) + cf([2, 14, 1, 2, 1, 14, 1, 1, 2]), ("[25,16,9,4,1]",) + cf([25, 16, 9, 4, 1]), ("p = 1, outside of C_14", 1, 1009), ("p = (q-1)/2, outside", 504, 1009)]
print("                          q     eta     s  kappa/pi   rho |  L q/eta |  L/L_*   error | (N-N_0)q/eta error | cells")
for s in ss:
    for rho in rhos:
        for name, p, q in fam:
            if q > qmax: continue
            c = min(cells, int(cap * eta / q)); c = max(c, 320)
            print("%-23s" % name, subprocess.run(["./u3_lyap", str(p), str(q), repr(eta), str(s), str(fh), str(rho), str(c), "3"], capture_output=True, text=True).stdout.strip(), flush=True)
        print()
