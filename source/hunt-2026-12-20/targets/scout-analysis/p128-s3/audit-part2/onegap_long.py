from lp_onegap import solve
import numpy as np
print("one gap, longer sequences: does the constant level off?  (exact lower bound for n = infinity: pi sinh(pi^2/h)/(4 sqrt(1+pi^2/h^2)))")
for h, st in ((3.0, .5), (2.0, .4), (1.5, .3), (1.0, .25)):
    print("  h=%.1f delta=%.1f  n=14,20,30,45,60: " % (h, 2 * h) + " ".join("%.4g" % solve(h, n, st) for n in (14, 20, 30, 45, 60)) + "   lower bound %.4g" % (np.pi * np.sinh(np.pi ** 2 / h) / (4 * np.sqrt(1 + (np.pi / h) ** 2))), flush=True)
