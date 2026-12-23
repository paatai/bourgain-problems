# AUDIT-2 (AI-generated referee code).  A second route to Proposition 5 (flat top), and a comparison with N108.
#
# Let Pi^2 K = cK, base radius 1, half-height h = f(0), flat top of radius r0 > 0.  Then
#     flat top:     c r0 = gamma |F| R0^(m-1),   |F| = kappa_m r0^m      (Lemma 2, rho(0+))
#     half-height:  c h  = kappa_m R0^m                                  (h_{Pi L}(e_n) = |L | e_n^perp|, L = Pi K)
# so R0 = gamma r0^(m-1) h.  Here R0 = h_{Pi K}(e) = |K | e^perp| for horizontal e, and gamma = 2 kappa_(m-1): the right side is
# |Z | e^perp| for the inscribed cylinder Z = {|y| <= r0, |z| <= h}.  As Z is contained in K, the two projections are equal,
# and for m >= 2 this forces r0 = 1.
# Part 1 tests the quotient (flat top radius / half-height of Pi^2 K) / (r0 / h) = gamma r0^(m-1) h / R0 with direct geometry.
# Part 2 compares the claim's formulas with the closed formulas for B^3 + tD in paatai/nazarov-problems (N108), Remark rem:R4.
import numpy as np, sympy as sp
from math import gamma as Gam, pi
from revbody import Rev, grid, kap, cylinder, trunc_cone

print("gamma = m kappa_m E|w.e| against 2 kappa_(m-1)")
for m in range(2, 8):
    EU = Gam(m / 2) / (pi ** .5 * Gam((m + 1) / 2))
    print("  m=%d  %.12f  %.12f" % (m, m * kap(m) * EU, 2 * kap(m - 1)))

def horizontal_projection(K):
    """(n-1)-volume of the projection {(y',z) : |y'| <= 1, |z| <= f(|y'|)} of K along a horizontal direction"""
    m, tot = K.m, 0.0
    for r0, r1, z0, z1 in zip(K.r[:-1], K.r[1:], K.z[:-1], K.z[1:]):
        if r1 > r0:
            x, w = np.polynomial.legendre.leggauss(8)
            s = (r0 + r1) / 2 + (r1 - r0) / 2 * x
            f = z0 + (z1 - z0) * (s - r0) / (r1 - r0)
            tot += (r1 - r0) / 2 * np.sum(w * f * (m - 1) * kap(m - 1) * s ** (m - 2))
    return 2 * tot

print("\nPart 1.  (flat top radius / half-height of Pi^2 K) / (r0 / h):  measured, predicted (must be 1 for a solution)")
for n in (3, 4):
    a = grid(6000)
    for name, K, r0 in [("truncated double cone r0=.05", trunc_cone(n, .05), .05),
                        ("truncated double cone r0=.5", trunc_cone(n, .5), .5),
                        ("truncated double cone r0=.95", trunc_cone(n, .95), .95),
                        ("r0=.5 with belt .3", trunc_cone(n, .5, .3), .5),
                        ("r0=.99 with belt .9", trunc_cone(n, .99, .9), .99),
                        ("cylinder", cylinder(n), 1.0)]:
        P2 = K.Pi(a).Pi(a)
        flat, top = P2.r[1], P2.z[0]
        pred = 2 * kap(n - 2) * r0 ** (n - 2) * K.z[0] / horizontal_projection(K)
        print("  n=%d %-30s %.6f  %.6f" % (n, name, (flat / top) / (r0 / K.z[0]), pred))

print("\nPart 2.  K = B^3 + tD, t > 0, scaled by 1/(1+t) to base radius 1; Pi^2 is homogeneous of degree 4 in R^3")
t = sp.symbols("t", positive=True)
g, k2 = sp.Integer(4), sp.pi
F = k2 * (t / (1 + t)) ** 2
R0 = (sp.pi + 4 * t) / (1 + t) ** 2
flat = sp.factor(sp.simplify(g * F * R0 * (1 + t) ** 4))
top = sp.factor(sp.simplify(k2 * R0 ** 2 * (1 + t) ** 4))
print("  flat top radius of Pi^2 K =", flat, " | equals N108's 4 pi t^2 (pi+4t):", sp.simplify(flat - 4 * sp.pi * t ** 2 * (sp.pi + 4 * t)) == 0)
print("  half-height of Pi^2 K     =", top, " | equals N108's pi (pi+4t)^2:", sp.simplify(top - sp.pi * (sp.pi + 4 * t) ** 2) == 0)
print("  half-height/1 - (flat top radius)/t =", sp.factor(sp.simplify(top - flat / t)), "> 0, so Pi^2 K = cK is impossible")
