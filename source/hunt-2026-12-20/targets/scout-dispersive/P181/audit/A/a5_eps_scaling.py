# Auditor A, test 5. The worst data of test 2 again, now with eps = 0.08, 0.04, 0.02 (grid eps/3): do int V/K0 and B/K0 stay bounded
# as eps -> 0, while E grows like log(1/eps)?  Same solver as a2_minimizer2d.py (the functions are imported from its text).
import re, sys, time, numpy as np
src = open('a2_minimizer2d.py').read()
head = src.split("t0 = time.time()")[0]
t0 = time.time()
for eps, nz in ((0.08, 40), (0.04, 80), (0.02, 160)):
    ns = {}
    code = head.replace("L, H, nz = 2.0, 1.0, 128", f"L, H, nz = 2.0, 1.0, {nz}")
    sys.argv = ['a5', '0']
    exec(code, ns)
    x, L, winding, report = ns['x'], ns['L'], ns['winding'], ns['report']
    data = {"g = exp(i 4 pi x)": np.exp(4j*np.pi*x),
            "dipole r=.1 dist .5": winding(0.75, 0.1)*np.conj(winding(1.25, 0.1)),
            "one winding r=.1": winding(1.0, 0.1),
            "one winding r=.4": winding(1.0, 0.4),
            "two equal windings r=.4": winding(0.7, 0.4)*winding(1.3, 0.4)}
    for name, g in data.items():
        report(name, g, eps)
        if time.time()-t0 > 1000: sys.exit("time limit")
print("time", time.time()-t0)
