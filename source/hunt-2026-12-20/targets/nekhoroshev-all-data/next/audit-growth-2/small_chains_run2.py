#!/usr/bin/env python3
"""second run of the search with larger bounds (see small_chains.py)"""
import sys, time
from small_chains import search
t0 = time.time()
for J, sym, b, low, inc in ((2, False, 20, None, True), (2, False, 28, 1, True), (1, True, 24, 1, True), (1, True, 24, None, True), (2, True, 34, 1, True)):
    r = search(J, b, sym, inc, low)
    print('J=%d sym=%s bound %d lowmax=%s: %d chains (%.0f s)' % (J, sym, b, low, len(r), time.time() - t0))
    for t in r[:5]: print('   max |mode| %d, ratio M_J/M_0 = %.3f, (M_{r-1}, M_r, alpha_r, beta_r, g_r):' % (t[0], t[2][-1][1] / t[1]), t[2])
    sys.stdout.flush()
