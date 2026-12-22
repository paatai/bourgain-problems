"""Section 10 of the object, first four numerical items, with the auditor's own Lyapunov program (lyap.c)."""
from numerics import minimum
B = (2, 1, 3, 2)
def real(h):
    f = {}
    for k, c in h.items():
        f[k] = c; f[(-k[0], -k[1])] = c
    return f
f1 = real({(2, 1): 1, (1, -1): 1})
f2 = real({(1, 1): 1, (1, -1): 1})
for name, f in (("2cos(2x1+x2)+2cos(x1-x2)", f1), ("4 cos x1 cos x2", f2)):
    for lam in (0.9, 1.0, 1.1):
        print(B, name, "lambda", lam, "min over E (E, L, err):", minimum(B, f, lam), flush=True)
