# Second audit of Theorem U, Part C: driver for u2_cell.c.  Relative error |T - T_model| / |T| of the cell matrices, divided by sqrt(eta), for many p/q of the class.
import subprocess, sys, numpy as np, time
from u1_weyl_sup import cf, digits_of, Mclass
s, tau, rho, c0 = [float(v) for v in sys.argv[1:5]]; etas = [float(v) for v in sys.argv[5].split(',')]; cnt = int(sys.argv[6]); qmax = int(sys.argv[7]); qmin = int(sys.argv[8]) if len(sys.argv) > 8 else 0
g = [1, 1]
while g[-1] < 200000: g.append(g[-1] + g[-2])
fam = [("q = 1", 0, 1)] + [("golden", g[i-1], g[i]) for i in (3, 6, 9, 12, 15, 18, 21)] + [("all digits 2",) + cf([2] * k) for k in (2, 5, 8, 10)] + [("[16,9,4,1]",) + cf([16, 9, 4, 1]), ("[25,16,9,4,1]",) + cf([25, 16, 9, 4, 1]), ("[56,14]",) + cf([56, 14]), ("[126,56,14]",) + cf([126, 56, 14]), ("[2,14,1,2,1,14,1,1,2]",) + cf([2, 14, 1, 2, 1, 14, 1, 1, 2]), ("p = 1", 1, 101), ("p = 1", 1, 1009), ("p = 1", 1, 10007), ("p = (q-1)/2", 5003, 10007)]
print("s = %g, tau = %g, rho = %g, sin kappa >= %g, %d random (x,y,K,kappa) per line; columns: median and maximum of (relative error)/sqrt(eta); largest | |g|-1 |/sqrt(eta); median of |T|" % (s, tau, rho, c0, cnt))
for name, p, q in fam:
    if q > qmax or q < qmin: continue
    line = "%-22s %6d %6d |" % (name, p, q)
    for eta in etas:
        if q / eta * cnt > 1.2e11: line += "       -       -      -        - |"; continue
        out = subprocess.run(["./u2_cell", str(p), str(q), repr(eta), "7", str(cnt), str(s), str(tau), str(rho), str(c0)], capture_output=True, text=True).stdout
        d = np.array([[float(v) for v in l.split()] for l in out.splitlines()]); e = d[:, 6] / np.sqrt(eta)
        line += " %7.3g %7.3g %6.2g %8.3g |" % (np.median(e), e.max(), max(abs(d[:, 7] - 1).max(), abs(d[:, 8] - 1).max()) / np.sqrt(eta), np.median(d[:, 3]))
    print(line, flush=True)
