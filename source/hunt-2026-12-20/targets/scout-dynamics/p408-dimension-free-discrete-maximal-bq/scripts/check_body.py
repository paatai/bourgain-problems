#!/usr/bin/env python3
"""Sanity check of the permutation-invariant body
   G = conv( U_{s=1..r} +-(1/t_s) Delta(d,s) ),  t_s = 1 + (s-1)/r,  Delta(d,s) = conv{0/1 vectors with s ones}.
Computes the gauge ||z||_G by linear programming for every lattice point z with entries in {-3..3}
(up to permutation, which suffices since G is permutation invariant) and checks:
  (1) ||v||_G = t_s for 0/1 vectors with s ones, s <= r;
  (2) ||z||_G >= 2 for every z with a negative and a positive entry or an entry of size >= 2;
  (3) ||v||_G >= s*t_r/r > t_r for 0/1 vectors with s > r ones.
Usage: python3 check_body.py d"""
import sys, itertools, math
import numpy as np
from scipy.optimize import linprog

d = int(sys.argv[1]); r = (d + 1) // 3
t = [None] + [1 + (s - 1) / r for s in range(1, r + 1)]
V = []
for s in range(1, r + 1):
    for S in itertools.combinations(range(d), s):
        v = np.zeros(d); v[list(S)] = 1.0 / t[s]
        V.append(v); V.append(-v)
V = np.array(V).T          # d x (#vertices)
nv = V.shape[1]
def gauge(z):
    res = linprog(np.ones(nv), A_eq=V, b_eq=np.asarray(z, float), bounds=(0, None), method='highs')
    assert res.status == 0
    return res.fun
bad = 0; checked = 0
vals = list(range(-3, 4))
for combo in itertools.combinations_with_replacement(vals, d):
    z = np.array(combo)
    if not z.any():
        continue
    g = gauge(z); checked += 1
    pos, neg = (z > 0).any(), (z < 0).any()
    if pos and neg or np.abs(z).max() >= 2:
        ok = g >= 2 - 1e-9
    else:
        s = int(np.abs(z).sum())
        ok = abs(g - t[s]) < 1e-9 if s <= r else g >= s * t[r] / r - 1e-9
    if not ok:
        bad += 1; print('VIOLATION', z, g)
print(f"d={d} r={r} radii={[round(x,4) for x in t[1:]]}  vertices={nv}  lattice points checked (up to permutation)={checked}  violations={bad}")
