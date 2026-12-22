"""Theorem 6 (2.11) and Theorem 2(c): time evolution of delta_(k,k), opposite potentials, |u| > 4+2 lam.
Averages over 0<=t<=T are Riemann sums with step dt.  C0 computed from the strip [s-,s+] (smaller C0 = stronger claim)."""
import numpy as np, sys, time
from common import strip, GOLD, Cheb
from scipy.sparse.linalg import eigsh
def run(name, u, N, L, Tmax, dt, lam=None, th=.137, V=None, k=0):
    t0 = time.time()
    H, n1, n2, idx = strip(N, L, lam, GOLD, th, th + .5, u, V=V)
    off = np.nonzero(n1 != n2)[0]; GQ = H[off][:, off]
    b = eigsh(GQ, k=1, which='LA', return_eigenvectors=False, tol=1e-6)[0]
    C0 = (abs(u) + b) * (1 + 2 * 2 ** .5 / (abs(u) - b)); c = C0 ** -.5 / 16
    di = np.array([idx(n, n) for n in range(-N, N + 1)]); n = np.arange(-N, N + 1) - k
    psi = np.zeros(H.shape[0], complex); psi[idx(k, k)] = 1
    ch = Cheb(H); M = int(round(Tmax / dt)); D = np.zeros((M + 1, 2 * N + 1))
    tr0 = None; err = 0; sgn = (-1.) ** (np.arange(-N, N + 1))
    for j in range(M + 1):
        if j: psi = ch.step(psi, dt)
        d = psi[di]; D[j] = np.abs(d)
        s = (sgn * d).sum() * np.exp(1j * u * j * dt)
        tr0 = s if tr0 is None else tr0; err = max(err, abs(s - tr0))
    print(f"== {name}: u={u} N={N} L={L} C0={C0:.2f} c^-2={c**-2:.0f}  max|conservation error|={err:.1e}  |psi| at the ends {D[:, :20].max():.1e},{D[:, -20:].max():.1e}  norm error {abs(np.linalg.norm(psi)-1):.1e}  [{time.time()-t0:.0f}s]", flush=True)
    for T in [Tmax / 16, Tmax / 8, Tmax / 4, Tmax / 2, Tmax]:
        m = int(round(T / dt)); A = D[:m + 1]; ell = c * T ** .5
        l1 = A[:, np.abs(n) > ell].sum(axis=1).mean()
        s = f"  T={T:7.0f} cT^.5={ell:.2f} l1 mass outside={l1:8.2f} (>= .5)"
        for p in (1.1, 1.5, 2., 3.):
            Mp = (np.abs(n) ** p * A ** 2).sum(axis=1).mean(); bd = (p - 1) / (8 * p) * ell ** (p - 1)
            s += f"  M_{p}={Mp:.3g} (/bound {Mp/bd:.3g})"
        print(s + ("" if T >= c ** -2 else "   [T < c^-2]"), flush=True)
R = np.random.default_rng(7).uniform(-3, 3, 20001)
if sys.argv[1] == 'a': run("cos lam=2.5", 12., 2500, 3, 6800, 40., lam=2.5)
if sys.argv[1] == 'b': run("random V in [-3,3]", 14., 1200, 3, 8000, 40., V=lambda n: R[n + 10000])
