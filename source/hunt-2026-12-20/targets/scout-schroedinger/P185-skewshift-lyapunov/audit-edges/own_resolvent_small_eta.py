# Supplement to own_resolvent.py: the hardest of the four parameter sets, mu=4, k=0.2, tau=0.1, |r|=0.15, for smaller eta.
# Full operator B^rho with 12 cells. Lemma 5 says: sigma_min/(pi eps) stays above a positive constant for eta -> 0.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
rng = np.random.default_rng(8)
def smin(A):
    lu = sla.splu(A.tocsc(), permc_spec='NATURAL'); n = A.shape[0]
    v = rng.normal(size=n) + 1j*rng.normal(size=n); v /= np.linalg.norm(v); s = 0
    for i in range(120):
        w = lu.solve(v); w = lu.solve(w, trans='H'); t = np.linalg.norm(w); v = w/t
        if abs(t-s) < 1e-4*t: break
        s = t
    return 1/np.sqrt(t)
def full(p, q, eta, mu, k, tau, r, x, y, m):
    eps = eta/q**2; n = np.arange(m, dtype=np.int64); rho = r*np.sqrt(np.pi*eps)
    fr = ((n*(n-1)//2) % q * p % q)/q
    th = y + (n*x) % 1.0 + fr + (n*(n-1.0)/2*eps) % 1.0
    V = np.pi*mu*np.sqrt(q)*eps*np.cos(2*np.pi*th + 1j*tau)
    return sp.diags([np.full(m-1, -np.exp(rho)), 2+V+np.pi*eps*k*k, np.full(m-1, -np.exp(-rho))], [-1, 0, 1], dtype=complex)/(np.pi*eps)
for p, q in ((0, 1), (1, 2)):
    for eta in (1e-3, 3e-4, 1e-4, 3e-5):
        best = 9e9; M = int(12*q/eta)
        for t in range(4):
            x, y = rng.random(2)
            for r in (0.15, -0.15):
                best = min(best, smin(full(p, q, eta, 4, 0.2, 0.1, r, x, y, M)))
        print(f"mu=4 k=0.2 tau=0.1 |r|=0.15 p/q={p}/{q} eta={eta:g}: sigma_min/(pi eps) = {best:.5f}   ({M} sites, 4 random (x,y))", flush=True)
