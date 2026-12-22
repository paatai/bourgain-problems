#!/usr/bin/env python3
"""Is Case 2 of the proof (a divergent martingale with flat increments) empty?  No: it occurs in L_1.

L_1 fails the PCP, so Proposition D of CHANGES-C.md applies.  K = densities, delta = 1.  For a density x_s take two new fair signs rho_{s,0},
rho_{s,1} (functions on the probability space, independent of everything before) and the children x_{s^(i,j)} = x_s (1 +- rho_{s,i}), weights 1/2.
Then d_{s^(i,j)} = +- x_s rho_{s,i}, all w_t = 0, and the two copies have distance ||x_s(rho_0 +- rho_1)||_1 = 1.
For a selection sigma, x_{sigma(vi)} = 2 x_{sigma(v)} on a set where rho_{sigma(v),i} has the selected sign, and 0 elsewhere.  So
     Y_{0,n} = 2^{-n} sum_{|v|=n} x_{sigma(v)} = Z_n,   the critical Galton-Watson process with offspring Bin(2,1/2),
for EVERY selection.  E Z_n = 1 and Z_n -> 0 almost everywhere, so Y_{0,n} does not converge in L_1: Case 2, with probability 1.
Computed below with exact fractions: P(Z_n > 0), E Z_n, ||Y_{n+1}-Y_n||_1, ||Y_{2n}-Y_n||_1.   One core.
"""
from fractions import Fraction as Fr


def mul(p, q):
    out = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return out


def law(n):
    """law of Z_n, Z_0 = 1: generating function f_n = ((1 + f_{n-1})/2)^2"""
    p = [Fr(0), Fr(1)]
    for _ in range(n):
        q = [x / 2 for x in p]
        q[0] += Fr(1, 2)
        p = mul(q, q)
    return p


def dist(n, m):
    """E|Z_{n+m} - Z_n|"""
    pn, pm, tot, power = law(n), law(m), Fr(0), [Fr(1)]
    for k in range(1, len(pn)):
        power = mul(power, pm)
        if pn[k]:
            tot += pn[k] * sum(x * abs(l - k) for l, x in enumerate(power))
    return tot


print(" n   P(Z_n>0)   E Z_n   ||Y_{n+1}-Y_n||_1   ||Y_{2n}-Y_n||_1")
for n in range(1, 7):
    p = law(n)
    mean = sum(k * x for k, x in enumerate(p))
    assert mean == 1 and sum(p) == 1
    second = f"{float(dist(n, n)):.4f}" if n <= 4 else "-"
    print(f"{n:2d}   {float(1 - p[0]):.4f}     {float(mean):.1f}     {float(dist(n, 1)):.4f}              {second}", flush=True)
print("The increments become small, but they are not summable, and ||Y_{2n}-Y_n||_1 does not tend to 0.")
s = 0.0
for n in range(1, 2001):
    s = ((1 + s) / 2) ** 2
    if n in (10, 100, 1000, 2000):
        print(f"P(Z_{n} > 0) = {1 - s:.6f}   (4/n = {4 / n:.6f})")
