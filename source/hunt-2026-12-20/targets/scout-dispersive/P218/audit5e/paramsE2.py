# As paramsE.py, but with the exponents of Theorem "linear forms" (iv) as source of (P5): kap_2 = d(4J+6)+5 (s close to 1/4, b close to 2M+5, M = 2J).
# Every other exponent and factor is C = c kap_2 with c = 3, 10, 100; kap_0 = 1e3 and 1e6.  Printed: the smallest log_2 L_0 for which all conditions hold, and the largest action
# rho = exp(-(2L_0)^beta/300) as -log10.  The script does not claim that c = 3 is enough; it shows how L_0 depends on the constants.
import math, paramsE as p
def run(b, d, c, k0):
    J = p.Jval(b); k2 = d * (4 * J + 6) + 5; C = c * k2
    src = p.checks
    def chk(x):
        old = p.max if hasattr(p, 'max') else None
        p.max = lambda *a: C if a and a[0] == 1e8 else max(*a) if len(a) > 1 else max(a[0])
        try: return src(x, b, d, k0)
        finally:
            if old is None: del p.max
            else: p.max = old
    x = 5.
    while chk(x): x *= 1.02
    return k2, C, x
print(" d beta  c   kap_0 | J  kap_2  C | log L_0  log2 L_0 | (2L_0)^beta/300/ln(10) = -log10 of the largest action")
for d, b in ((1, .25), (1, .5), (1, .75), (2, .5), (3, .5)):
    for c, k0 in ((3, 1e3), (10, 1e3), (10, 1e6), (100, 1e6)):
        k2, C, x = run(b, d, c, k0)
        print("%2d %.2f %3d %.0e | %d %.1e %.1e | %.1f  %.0f | %.1e" % (d, b, c, k0, p.Jval(b), k2, C, x, x / math.log(2), math.exp(b * (x + math.log(2))) / 300 / math.log(10)), flush=True)
