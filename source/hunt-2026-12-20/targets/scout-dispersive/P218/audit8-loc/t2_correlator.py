"""Audit of Lemma 42, Steps 2 and 3 (d = 1, eps not small).
 (A) product formula |eps G_[a,b](a,y;E)| = prod |u_j|, and the identity of Step 3,
     sum_n |psi_n(x)|^{3/2}|psi_n(y)|^{1/2} = sum_n psi_n(x)^2 |eps G_[x+1,b](x+1,y;E_n)|^{1/2}.
 (B) decay of E|eps G_[a,b](a,y;E)|^{1/2} (recursion, many samples) for several E in I,
     identical and non-identical densities; compared with the rate (1/4) log(1/||T^2||).
 (C) E sum_n |psi_n(x)||psi_n(y)| on intervals of two lengths, eps = 1 and 5.
All densities: |V_x| <= 1, density <= 2.5.
"""
import numpy as np, sys, time
from scipy.linalg import eigh_tridiagonal
rng = np.random.default_rng(20261222)

def draw(kind, shape):
    if kind == "uniform":
        return rng.uniform(-1, 1, shape)
    if kind == "bumps":            # two bumps [-1,-.6] u [.6,1]
        return rng.choice([-1.0, 1.0], shape)*rng.uniform(.6, 1, shape)
    if kind == "right":            # uniform on [0,1]
        return rng.uniform(0, 1, shape)
    if kind == "comb":
        return rng.choice([-.9, -.3, .3, .9], shape)+rng.uniform(-.05, .05, shape)
KINDS = ["uniform", "bumps", "right", "comb"]

def potential(mode, ns, n):        # ns samples of length n; "mixed": the law depends on the site
    if mode != "mixed":
        return draw(mode, (ns, n))
    V = np.empty((ns, n))
    for j in range(n):
        V[:, j] = draw(KINDS[(j*j+j//3) % 4], ns)
    return V

def partA():
    for eps in (1.0, -1.0, 5.0):
        n = 40
        V = potential("mixed", 1, n)[0]
        H = np.diag(V)+eps*(np.eye(n, k=1)+np.eye(n, k=-1))
        E = 0.37
        G = np.linalg.inv(H-E*np.eye(n))
        u = np.zeros(n+1)
        for j in range(n-1, -1, -1):
            u[j] = 1/((V[j]-E)/eps-u[j+1])
        err = np.max(np.abs(np.abs(eps*G[0])/np.cumprod(np.abs(u[:n]))-1))
        w, U = np.linalg.eigh(H)
        x, y = 11, 23
        lhs = np.sum(np.abs(U[x])**1.5*np.abs(U[y])**.5)
        rhs = 0.0
        for k in range(n):
            K = H[x+1:, x+1:]-w[k]*np.eye(n-x-1)
            g = np.linalg.solve(K, np.eye(n-x-1)[:, 0])[y-x-1]
            rhs += U[x, k]**2*abs(eps*g)**.5
        print("(A) eps = %4.1f: rel. error of the product formula %.1e; identity of Step 3: %.12f %.12f" % (eps, err, lhs, rhs))

def partB():
    T2 = {("uniform", 1.0): .9632, ("uniform", 5.0): .9985}
    for eps, n, ns, dist in ((1.0, 200, 40000, (20, 60, 100, 140)), (5.0, 3000, 4000, (300, 1000, 2000, 2900))):
        for mode in ("uniform", "mixed"):
            for E in (0.0, 1.3*eps, -1.9*eps, 1.0+2*eps-0.05):
                V = potential(mode, ns, n)
                u = np.zeros(ns)
                # u_j for j = n-1,...,0; the product from a = 0 to y is a product over j <= y: store logs
                lg = np.empty((ns, n), dtype=np.float32)
                for j in range(n-1, -1, -1):
                    u = 1/((V[:, j]-E)/eps-u)
                    lg[:, j] = np.log(np.abs(u))
                c = np.cumsum(lg, axis=1)
                m = [np.mean(np.exp(.5*c[:, y])) for y in dist]
                rate = -np.log(m[2]/m[0])/(dist[2]-dist[0])
                s = "" if mode != "uniform" else "  proved lower bound with ||T^2||: %.5f" % (-.25*np.log(T2[(mode, eps)]))
                print("(B) eps = %g %-8s E = %6.2f: E|eps G(a,y)|^(1/2) at y-a = %s: %s  rate %.5f%s"
                      % (eps, mode, E, dist, " ".join("%.2e" % v for v in m), rate, s), flush=True)

def partC(tmax):
    for eps, sizes, dist in ((1.0, ((200, 400), (500, 120)), (0, 20, 60, 120, 180)),
                             (5.0, ((1200, 24), (2400, 8)), (0, 100, 400, 800, 1150))):
        for mode in ("uniform", "mixed"):
            for n, ns in sizes:
                t0 = time.time(); acc = {r: 0.0 for r in dist}; mx = {r: 0.0 for r in dist}; k = 0
                prof = {r: np.zeros(n-r) for r in dist}
                for _ in range(ns):
                    V = potential(mode, 1, n)[0]
                    w, U = eigh_tridiagonal(V, np.full(n-1, eps))
                    A = np.abs(U)
                    for r in dist:
                        prof[r] += np.einsum('ij,ij->i', A[:n-r], A[r:])
                    k += 1
                    if time.time()-t0 > tmax: break
                line = []
                for r in dist:
                    p = prof[r]/k
                    line.append("%.3e" % p.mean())
                print("(C) eps = %g %-8s N = %4d (%3d samples): mean over x of E sum|psi_n(x)||psi_n(x+r)|, r = %s: %s"
                      % (eps, mode, n, k, dist, " ".join(line)), flush=True)

if __name__ == "__main__":
    what = sys.argv[1]
    if "A" in what: partA()
    if "B" in what: partB()
    if "C" in what: partC(float(sys.argv[2]))
