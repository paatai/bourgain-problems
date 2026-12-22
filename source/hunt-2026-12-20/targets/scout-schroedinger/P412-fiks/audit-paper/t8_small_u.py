"""Theorem 2(b), interaction inside the non-interacting spectrum: lam=2.5, opposite potentials, full square [-N,N]^2.
Printed: M_2(0,T), M_1.5(0,T), the average of sum_{|n|>10}|psi_t(n,n)| (its lower limit must be >= 1), and the average
probability outside |x|<=10."""
import numpy as np, scipy.sparse as sp, sys
from common import GOLD, Cheb
def full(N, lam, th1, th2, u):
    n = np.arange(-N, N + 1); D = sp.diags([1., 1.], [-1, 1], shape=(2 * N + 1,) * 2)
    h = lambda t: D + sp.diags(lam * np.cos(2 * np.pi * (n * GOLD + t))); I = sp.identity(2 * N + 1)
    H = sp.kron(h(th1), I) + sp.kron(I, h(th2)) + u * sp.diags(np.eye(2 * N + 1).ravel()); return H.tocsr()
N = 70; n = np.arange(-N, N + 1); a = np.maximum(abs(n)[:, None], abs(n)[None, :]).ravel(); di = np.arange(2 * N + 1) * (2 * N + 2)
def run(lam, u, s, th, Ts=(500, 1000, 2000, 4000, 8000), dt=50.):
    H = full(N, lam, th, th + .5 + s, u); ch = Cheb(H); psi = np.zeros((2 * N + 1) ** 2, complex); psi[N * (2 * N + 2)] = 1
    M2, M15, l1, pr, t = [0.], [0.], [0.], [0.], 0; bd = 0
    out = []
    for T in Ts:
        while t < T - 1e-9:
            psi = ch.step(psi, dt); t += dt; P = abs(psi) ** 2
            M2.append(P @ a ** 2.); M15.append(P @ a ** 1.5); l1.append(np.abs(psi[di])[abs(n) > 10].sum()); pr.append(P[a > 10].sum()); bd = max(bd, P[a > N - 4].sum())
        out.append((T, np.mean(M2), np.mean(M15), np.mean(l1), np.mean(pr)))
    print(f"lam={lam} u={u} s={s} theta1={th}: " + "; ".join(f"T={T}: M2={x:.1f} M1.5={y:.1f} l1={z:.2f} P={w:.3f}" for T, x, y, z, w in out) + f"  (boundary {bd:.0e})", flush=True)
for th in (.137, .61):
    for u in (0., .3, 1., 3.): run(2.5, u, 0., th)
run(2.5, 1., .5, .137)
run(4., 1., 0., .137)
