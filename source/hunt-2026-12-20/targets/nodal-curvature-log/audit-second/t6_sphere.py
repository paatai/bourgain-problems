#!/usr/bin/env python3
"""P257, second audit. Test 6: round sphere, known families. l(l+1) = E.
zonal: K = 2 pi sum |cos theta_k| (exact), S = 0.  sectoral: K = 0, S = 2(l-1).  tesseral (l,m): K = 2 pi sum |cos theta_k|, S = 2m(l-m)+2(m-1).
Perturbed inside the eigenspace (nodal set smooth): K should be about K_0 + pi S for a small perturbation.
Upper bounds to compare: Dong S <= E (Gauss curvature 1, Area 4 pi, min(K,0)=0: S <= E Area/(4 pi) = E); random waves K/E = sqrt 2."""
import sys
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else "40"]
import numpy as np
src = open("t4_consphere.py").read().split("nt, npp = ")[0]
exec(src)
g_t = np.linspace(1.5e-3, np.pi-1.5e-3, 24*LM+1); g_p = np.linspace(0, 2*np.pi, 48*LM+1)
Q = leg(g_t); st, ct = np.sin(g_t)[:, None], np.cos(g_t)[:, None]
cm = np.cos(np.outer(np.arange(LM+1), g_p)); sm = np.sin(np.outer(np.arange(LM+1), g_p))
p1 = p2 = None
code = open("t4_consphere.py").read()
exec(code[code.index("def interp("):code.index("if __name__")])
rng = np.random.default_rng(1)
import scipy.special as sp
print("   l  family        pert     K/E     (K_0+pi S)/E    S/E   bound 2 pi l(l-1)/E")
for l in [q for q in (6, 12, 24, 40) if q <= LM]:
    E = l*(l+1)
    fam = [("zonal", 0), ("sectoral", l), ("tesseral l/2", l//2), ("tesseral l/4", l//4), ("random", None)]
    for name, m in fam:
        co = np.zeros(len(idx)); ids = [k for k, i in enumerate(idx) if i[0] == l]
        if m is None:
            co[ids] = rng.normal(size=len(ids)); K, L = Kof(co, False); print(f"{l:4d}  {name:13s} {'':8s} {K/E:7.3f}"); continue
        co[idx.index((l, m, 0))] = 1
        x = np.linspace(-1+1e-9, 1-1e-9, 40001); P = sp.lpmv(m, l, x) if l < 60 else None
        s = np.sign(P); z = np.where(s[1:]*s[:-1] < 0)[0]; xz = (x[z]+x[z+1])/2
        K0 = 2*np.pi*np.abs(xz).sum(); S = (2*m*len(xz) + 2*(m-1)) if m > 0 else 0
        for pert in (1e-2, 1e-1, 0.5):
            c2 = co.copy(); d = rng.normal(size=len(ids)); c2[ids] += pert*d/np.linalg.norm(d)
            K, L = Kof(c2, False)
            print(f"{l:4d}  {name:13s} {pert:8.0e} {K/E:7.3f}   {(K0+np.pi*S)/E:10.3f} {S/E:10.3f} {2*np.pi*l*(l-1)/E:10.3f}", flush=True)
