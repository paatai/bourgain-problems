"""Cat map, lambda v (the example of Theorem 2 of the paper): minimum over E of L (auditor's own program)."""
from numerics import minimum
cat = (2, 1, 1, 1)
v = {}
for k in ((1, 0), (0, 1), (2, 1), (3, 2)):
    v[k] = v[(-k[0], -k[1])] = 1.0
for lam in (0.9, 0.95, 1.0, 1.05, 1.1):
    m = minimum(cat, v, lam)
    print("cat map, lambda v, lambda = %.2f: min over E of L = %.6f +- %.6f at E = %.4f" % (lam, m[1], m[2], m[0]), flush=True)
