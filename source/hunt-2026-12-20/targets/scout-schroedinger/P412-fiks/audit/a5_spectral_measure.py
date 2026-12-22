# AUDIT: Theorem 2, the claim mu([u-eta, u+eta]) <= C eta^(1/2) with the explicit constant of the proof, and ell(g(H) delta) = g(u).
# Strip |n| <= L, |m-n| <= R.  The cut in m-n keeps the conservation law exact; the cut in n breaks it at the two ends only, so
# finite-size effects are seen only for eta of order 1/L^2 or for very narrow g.  Dense diagonalisation, one core.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
import numpy as np, sys
from scipy.linalg import eigh, eigvalsh
lam = float(sys.argv[1]); u = float(sys.argv[2]); L = int(sys.argv[3]); R = int(sys.argv[4]); th = 0.1234; om = (np.sqrt(5)-1)/2
V = lambda n: 2*lam*np.cos(2*np.pi*(n*om+th))
Nn, Nr = 2*L+1, 2*R+1; ix = lambda a, b: a*Nr+b
H = np.zeros((Nn*Nr, Nn*Nr))
for a in range(Nn):
    for b in range(Nr):
        n = a-L; m = n+b-R; i = ix(a, b); H[i, i] = V(n)-V(m)+(u if b == R else 0)
        for da, db in ((1, -1), (-1, 1), (0, 1), (0, -1)):      # n+-1 with m fixed; m+-1 with n fixed
            if 0 <= a+da < Nn and 0 <= b+db < Nr: H[i, ix(a+da, b+db)] = 1
assert np.array_equal(H, H.T)
off = [ix(a, b) for a in range(Nn) for b in range(Nr) if b != R]
s = eigvalsh(H[np.ix_(off, off)], subset_by_index=[len(off)-1, len(off)-1])[0]
sm = eigvalsh(H[np.ix_(off, off)], subset_by_index=[0, 0])[0]
E, P = eigh(H); w = P[ix(L, R)]**2
print(f'lam={lam} u={u} L={L} R={R}: sigma(G_Q) in [{sm:.4f}, {s:.4f}], 4+4 lam = {4+4*lam}')
print('     eta     mu([u-eta,u+eta])   bound (explicit constants of the proof)    mu/eta^(1/2)')
Gn = max(abs(sm), abs(s))
for eta in (1, .3, .1, .03, .01, .003, .001):
    mu = w[np.abs(E-u) <= eta].sum()
    # ||GD||^2/(u-s_-) <= eta + eta ||GD||/(u-s_+):  largest root x = ||GD||;   |D_k|^2 <= ||D|| (x^2/2)^(1/2), ||D|| <= 1
    if u > s:
        A, B = 1/(u-sm), eta/(u-s); x = (B+np.sqrt(B*B+4*A*eta))/(2*A); bd = f'{x/np.sqrt(2):12.6f}'
    else: bd = ' '*9+'n/a'          # u is not above sigma(G_Q): Theorem 2 makes no statement
    print(f'  {eta:8.3f}   {mu:12.6f}      {bd}                            {mu/np.sqrt(eta):8.4f}')
sg = np.array([(-1.0)**abs(a-L) for a in range(Nn)]); dg = [ix(a, R) for a in range(Nn)]
for wd in (0.5, 0.1, 0.02):
    g = np.where(np.abs(E-u) < wd, np.exp(1-1/np.maximum(1e-300, 1-((E-u)/wd)**2)), 0.0)
    phi = P@(g*P[ix(L, R)])
    print(f'  bump g of width {wd}: ell(g(H) delta) = {(sg*phi[dg]).sum():.12f} (g(u) = 1);  sum|phi(n,n)| = {np.abs(phi[dg]).sum():.4f}')
