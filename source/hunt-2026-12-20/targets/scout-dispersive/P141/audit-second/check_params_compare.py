"""After the first verdict: my program check_params.py for the five choices of (d,gamma,c_V,eta,m) of the first auditor."""
from check_params import run
sets = [(1, 3.0, 1.0, 0.1, 0.0), (1, 4.0, 1.0, 0.1, 100.0), (2, 4.0, 1.0, 0.01, 2.0), (3, 6.0, 0.5, 0.1, 0.0), (1, 2.5, 1.0, 0.1, 1.0)]
grid = [10, 30, 100, 300, 1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6, 1e7, 1e8, 1e9, 1e10, 1e11, 1e12]
for (d, g, cV, eta, m) in sets:
    print("== d=%d gamma=%g c_V=%g eta=%g m=%g" % (d, g, cV, eta, m))
    for l0 in grid:
        a = run(d, g, cV, eta, m, 2.0, l0)
        ok = a[0] <= 0 and a[4] < 0 and a[5] < -a[4]
        print("  log L0=%.0e %s  P1 %+.4g (nu=%.2g)  kappa %+.4g  1/alpha %.4g  log#K/L %.4g (nu=%.2g)" % (l0, "OK   " if ok else "fails", a[0], a[1], a[4], a[5], a[2], a[3]))
