# Third supplement: is the lower bound of Lemma 5 uniform in q for the hardest parameters (mu=4, k=0.2, tau=0.1, |r|=0.15)?
# The smallest singular value of the limit operator is 0.00021. For eta=3e-4 and p/q=2/5 the full operator gave a smaller value (0.00004).
# Expected reason: neighbouring cells still interact, because exp(-(k-|r|) sqrt(pi/eta)) is not small against 0.0002:
#   eta=3e-4: 6e-3,  1e-4: 1.4e-4,  3e-5: 9e-8,  1e-5: 7e-13.
# So the value must go up to the value of the limit operator for eta <= 3e-5, for every q.
# To find the worst (x,y): only the phases of the cells matter, so many random (x,y), 5 cells, Dirichlet ends.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
rng = np.random.default_rng(int(sys.argv[4]) if len(sys.argv) > 4 else 5)
t0 = time.time()
def smin(A):
    lu = sla.splu(A.tocsc(), permc_spec='NATURAL'); n = A.shape[0]
    v = rng.normal(size=n) + 1j*rng.normal(size=n); v /= np.linalg.norm(v); s = 0
    for i in range(60):
        w = lu.solve(v); w = lu.solve(w, trans='H'); t = np.linalg.norm(w); v = w/t
        if abs(t-s) < 1e-3*t: break
        s = t
    return 1/np.sqrt(t)
def full(p, q, eta, mu, k, tau, r, x, y, m):
    eps = eta/q**2; n = np.arange(m, dtype=np.int64); rho = r*np.sqrt(np.pi*eps)
    fr = ((n*(n-1)//2) % q * p % q)/q
    th = y + (n*x) % 1.0 + fr + (n*(n-1.0)/2*eps) % 1.0
    V = np.pi*mu*np.sqrt(q)*eps*np.cos(2*np.pi*th + 1j*tau)
    return sp.diags([np.full(m-1, -np.exp(rho)), 2+V+np.pi*eps*k*k, np.full(m-1, -np.exp(-rho))], [-1, 0, 1], dtype=complex)/(np.pi*eps)
p, q, num = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
for eta in [float(a) for a in sys.argv[5:]]:
    vals = []; M = int(5*q/eta)
    for t in range(num):
        x, y = rng.random(2)
        vals.append(smin(full(p, q, eta, 4, 0.2, 0.1, 0.15 if t % 2 else -0.15, x, y, M)))
    vals.sort()
    print(f"p/q={p}/{q} eta={eta:g}: smallest {vals[0]:.6f} {vals[1]:.6f} {vals[2]:.6f}, median {vals[num//2]:.6f}   ({M} sites, 5 cells, {num} random (x,y), {time.time()-t0:.0f} s)", flush=True)
