#!/usr/bin/env python3
"""Audit 2: direct test of growth of a Sobolev norm in the quintic equation i u_t + u_xx = |u|^4 u (one resonance, J = 1).

Relation 32 - 5 - 5 = 23 + 16 - 17, 32^2 + 5^2 + 5^2 = 23^2 + 16^2 + 17^2.  Data: modes 16, -17, -5 with amplitude
rho, mode 23 with amplitude rho*eta, eta = 0.1.  The program pde_split.c is used with another output format; the norm is
computed from the modes |n| <= 100 of the numerical solution, not only from the five modes of the resonance.
Homogeneous norm (sum |n|^(2 sigma)|u_n|^2)^(1/2): the ratio at two times is the limit k -> infinity of the ratio of the
H^sigma norms after the dilation x -> kx.
"""
import os, subprocess, tempfile, time
import numpy as np
from pde_compare import make, resonant_solution, resonant_terms

here = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp(prefix='audit2_')
src = open(os.path.join(here, 'pde_split.c')).read()
assert src.count('" %.8f"') == 1
open(tmp + '/p.c', 'w').write(src.replace('" %.8f"', '" %.12e"'))
lib = [p for p in ('/usr/lib/x86_64-linux-gnu/libfftw3.so', '/usr/lib/x86_64-linux-gnu/libfftw3.so.3') if os.path.exists(p)][0]
subprocess.run(['gcc', '-O3', '-march=native', '-o', tmp + '/p', tmp + '/p.c', lib, '-lm'], check=True, capture_output=True)

rels, eta = [(23, 32, 16, -17, -5)], 0.1
a0, chain = make(rels, eta)
L = list(a0)
print('modes', sorted(L), ': closed under all six-wave resonances;', len(resonant_terms(L)), 'resonant terms')
sig = (4, 6, 8, 10)
def norms(amp2, n): return np.array([np.sqrt((np.abs(n).astype(float) ** (2 * s) * amp2).sum()) for s in sig])
taus = np.array([0, 0.125, 0.25])
res, _ = resonant_solution(L, a0, 1, taus)
r = [norms(res[:, i], np.array(L)) for i in range(3)]
print('resonant system: growth factor of the homogeneous norm, sigma = 4, 6, 8, 10: tau=0.125: %s, tau=0.25: %s' % (np.round(r[1] / r[0], 3), np.round(r[2] / r[0], 3)))
modes = L + [n for n in range(-100, 101) if n not in L]
n = np.array(modes); inside = np.isin(n, L)
for s, rho, dt in ((1, 0.14, 3e-4), (1, 0.12, 3e-4), (1, 0.12, 1.5e-4), (1, 0.10, 3e-4), (-1, 0.10, 3e-4)):
    t0 = time.time()
    args = [tmp + '/p', '256', repr(dt), '2', str(s), repr(rho), '0.25', '2', str(len(modes))]
    for m in modes: args += [str(m), repr(float(np.real(a0.get(m, 0.0)))), '0.0']
    q = subprocess.run(args, capture_output=True, text=True, check=True)
    tab = np.array([[float(x) for x in l.split()] for l in q.stdout.strip().splitlines()])
    amp = tab[:, 1:1 + len(modes)]
    N0, N1, N2 = (norms(amp[i], n) for i in range(3))
    out = norms(np.where(inside, 0, amp[2]), n) / N2
    print('PDE sign %+d rho=%.2f dt=%.1e: |u_23|^2, |u_32|^2 over (rho eta)^2 at tau=0.25: %.4f %.4f; growth factors tau=0.125: %s, tau=0.25: %s; share of all other modes in the norm %s; sup|u| <= %.2f; T=%.0f; %.0f s' % (
        s, rho, dt, amp[2][L.index(23)] / eta ** 2, amp[2][L.index(32)] / eta ** 2, np.round(N1 / N0, 3), np.round(N2 / N0, 3), np.round(out, 4), rho * np.sqrt(amp[2]).sum(), 0.25 / rho ** 4, time.time() - t0), flush=True)
subprocess.run(['rm', '-r', tmp])
