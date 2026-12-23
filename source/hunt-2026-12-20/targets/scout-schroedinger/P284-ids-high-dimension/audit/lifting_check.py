"""Deterministic part of Prop. 5 (no bad cubes): one raised bump in the half-size cube of every cube of side L moves every eigenvalue
up by more than 2 eps_L.  Test: min over k of lambda_k(H+U_b) - lambda_k(H) for lambda_k(H) <= E0, as a function of L.
Prop. 5 (with eps < eps_L) says: N_{H+U_b}(E+eps) <= N_H((E-eps)-), i.e. no eigenvalue is lifted by less than 2 eps.
(The bumps cover 2 grid points in d=1 and 2x2 grid points in d=2.  With one grid point per bump a degenerate eigenspace of the discrete free
Laplacian can vanish on all bumps and the lift is 0: a lattice effect, unique continuation fails on Z^2.)
Printed: min lift, and log(1/min lift)/L  (Prop. 5 allows growth like L^{1/3} log L; in these small examples it stays bounded).
"""
import numpy as np, time
from scipy.linalg import eigvalsh
rng = np.random.default_rng(11)
def lap1(n, dx):
    D = np.zeros((n, n)); i = np.arange(n)
    D[i, i] = 2 / dx**2; D[i, (i + 1) % n] = -1 / dx**2; D[i, (i - 1) % n] = -1 / dx**2
    return D
def one_d(M, L, H, p, E0, pts=8, reps=5):
    n = M * pts; dx = 1 / pts; out = []
    for _ in range(reps):
        V = np.repeat(rng.random(M) < p, pts) * float(H); U = np.zeros(n)
        for c in range(M // L):
            y = c * L + L / 4 + rng.random() * (L / 2 - 0.25); a = int(y * pts); U[a:a + 2] = 1.0
        A = lap1(n, dx) + np.diag(V); w = eigvalsh(A); w2 = eigvalsh(A + np.diag(U)); k = w <= E0
        out.append((w2 - w)[k].min())
    m = min(out); print(f"d=1 M={M} L={L:3d} V=Bernoulli({p})*{H}, E0={E0}: #ev={k.sum():3d}  min lift={m:.2e}  log(1/min lift)/L={np.log(1/m)/L:.2f}")
def two_d(M, L, H, p, E0, pts=4, reps=2):
    n = M * pts; dx = 1 / pts; I = np.eye(n); D = lap1(n, dx); Lp = np.kron(D, I) + np.kron(I, D); out = []
    for _ in range(reps):
        V = np.repeat(np.repeat(rng.random((M, M)) < p, pts, 0), pts, 1) * float(H); U = np.zeros((n, n))
        for c in range(M // L):
            for e in range(M // L):
                y = [int((q * L + L / 4 + rng.random() * (L / 2 - 0.5)) * pts) for q in (c, e)]; U[y[0]:y[0] + 2, y[1]:y[1] + 2] = 1.0
        A = Lp + np.diag(V.ravel()); w = eigvalsh(A); w2 = eigvalsh(A + np.diag(U.ravel())); k = w <= E0
        out.append((w2 - w)[k].min())
    m = min(out); print(f"d=2 M={M} L={L:3d} V=Bernoulli({p})*{H}, E0={E0}: #ev={k.sum():3d}  min lift={m:.2e}  log(1/min lift)/L={np.log(1/m)/L:.2f}")
t = time.time()
for L in (2, 4, 6, 8, 12): one_d(96, L, 6.0, 0.5, 5.0)
for L in (2, 4, 6, 8, 12): one_d(96, L, 0.0, 0.5, 5.0, reps=2)
for L in (2, 3, 4, 6): two_d(12, L, 6.0, 0.5, 5.0)
for L in (2, 3, 4, 6): two_d(12, L, 0.0, 0.5, 5.0, reps=1)
print(f"time {time.time()-t:.0f}s")
