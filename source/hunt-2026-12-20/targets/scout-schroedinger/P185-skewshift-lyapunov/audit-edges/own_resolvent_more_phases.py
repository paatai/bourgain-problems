# Second supplement to own_resolvent.py: mu=4, k=0.2, tau=0.1, |r|=0.15 (the hardest of the four parameter sets), many more phases.
# (a) limit operator -d^2/ds^2 + 2 r d/ds - r^2 + mu cos(s^2+phi+i tau) + k^2 (finite differences, two step sizes), minimum over 240 phases
# (b) full operator B^rho with 12 cells, 30 random (x,y) for each eta
# Lemma 5 says: sigma_min/(pi eps) stays above a positive constant for eta -> 0, for ALL (x,y).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, time
rng = np.random.default_rng(11)
t0 = time.time()
def smin(A):
    lu = sla.splu(A.tocsc(), permc_spec='NATURAL'); n = A.shape[0]
    v = rng.normal(size=n) + 1j*rng.normal(size=n); v /= np.linalg.norm(v); s = 0
    for i in range(150):
        w = lu.solve(v); w = lu.solve(w, trans='H'); t = np.linalg.norm(w); v = w/t
        if abs(t-s) < 1e-4*t: break
        s = t
    return 1/np.sqrt(t)
def model(h, R, mu, k, tau, r, phi):
    s = np.arange(-R, R+h/2, h); m = len(s)
    V = mu*np.cos(s*s + phi + 1j*tau)
    a = r*h
    return sp.diags([np.full(m-1, -np.exp(a)), 2+(V+k*k)*h*h, np.full(m-1, -np.exp(-a))], [-1, 0, 1], dtype=complex)/(h*h)
def full(p, q, eta, mu, k, tau, r, x, y, m):
    eps = eta/q**2; n = np.arange(m, dtype=np.int64); rho = r*np.sqrt(np.pi*eps)
    fr = ((n*(n-1)//2) % q * p % q)/q
    th = y + (n*x) % 1.0 + fr + (n*(n-1.0)/2*eps) % 1.0
    V = np.pi*mu*np.sqrt(q)*eps*np.cos(2*np.pi*th + 1j*tau)
    return sp.diags([np.full(m-1, -np.exp(rho)), 2+V+np.pi*eps*k*k, np.full(m-1, -np.exp(-rho))], [-1, 0, 1], dtype=complex)/(np.pi*eps)
for h, R in ((0.01, 60), (0.005, 60), (0.01, 120)):
    b = min((smin(model(h, R, 4, 0.2, 0.1, 0.15, 2*np.pi*j/240)), j) for j in range(240))
    print(f"limit operator h={h} |s|<={R}: min over 240 phases = {b[0]:.6f} at phi = 2 pi {b[1]}/240   ({time.time()-t0:.0f} s)", flush=True)
for p, q in ((0, 1), (2, 5)):
    for eta in (1e-3, 3e-4, 1e-4):
        vals = []; M = int(12*q/eta)
        for t in range(30):
            x, y = rng.random(2)
            vals.append(min(smin(full(p, q, eta, 4, 0.2, 0.1, r, x, y, M)) for r in (0.15, -0.15)))
        vals.sort()
        print(f"full operator p/q={p}/{q} eta={eta:g}: smallest {vals[0]:.6f}, median {vals[15]:.6f}   ({M} sites, 30 random (x,y), {time.time()-t0:.0f} s)", flush=True)
