#!/usr/bin/env python3
"""Two robustness questions about CONSTRUCTOR4 (uses the lists of a_exponents.py and d_two_steps.py).
(1) Is J = 999 a special value?  The exponent list is evaluated for other J, iota = 1/(J+1).
(2) Do the margins of the inequalities "for small delta" get better with nu?  log(LHS/RHS) for nu = 0..79 at the smallest
    admissible delta, all constants 100."""
import contextlib
import io
import re

src = open('a_exponents.py').read()
top = src[:src.index("for p in list(range(1, 41))")]
top = top.replace("iota = F(1, 1000)", "iota = F(1, JJ + 1)").replace("    J = 999\n", "    J = JJ\n")
fails = {}
for JJ in (100, 200, 300, 400, 500, 550, 580, 590, 598, 599, 600, 601, 610, 700, 999, 2000, 10000):
    g = {"JJ": JJ}
    exec(top, g)
    for p in (1, 2, 5):
        g['run'](p)
    fails[JJ] = sorted(set(g['bad']))
    print(f"J = {JJ:6d}: failed: {fails[JJ] if fails[JJ] else 'none'}")

src = open('d_two_steps.py').read()
g = {}
exec(src[:src.index("for case in (")], g)
import math
for case in ("one", "two", "I"):
    lo, hi = 1.0, 1e12
    while hi / lo > 1.0001:
        mid = math.sqrt(lo * hi)
        if g['ok'](mid, case)[0] <= 0:
            hi = mid
        else:
            lo = mid
    tab = [dict(g['ineqs'](hi, nu, case)) for nu in range(80)]
    names = list(tab[1])
    notmono = []
    for n in names:
        v = [t[n] for t in tab]
        up = [nu for nu in range(79) if v[nu + 1] > v[nu]]
        if up:
            notmono.append((n, "nu = %d..%d" % (up[0], up[-1]), "max %.3g" % max(v)))
    print(f"case {case}: log(1/eps_0) = {hi:.4g}: inequalities whose log(LHS/RHS) is not decreasing in nu: {notmono if notmono else 'none'};"
          f" worst over nu: nu=0: {max(tab[0].values()):.3g}, nu=1: {max(tab[1].values()):.3g}, nu=2: {max(tab[2].values()):.3g}, nu=5: {max(tab[5].values()):.3g}, nu=20: {max(tab[20].values()):.3g}")
