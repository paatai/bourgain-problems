#!/usr/bin/env python3
"""AUDIT5D-KAM, script f (driver).  Small chain: b sites opened AT THE SAME TIME by the map O of Lemma 14, the other sites (a resonant pair,
|V_x-V_y| < eps) stay normal modes with the non-diagonal operator H_X+M.  KAM steps of Prop. 15 (C++), then the torus
U(th) = O(Phi_0(Phi_1(...(th,0,0)))) is compared with a direct integration of (1).
Build first: g++ -O2 -std=c++17 -o f_toy_kam f_toy_kam.cpp ; usage: python3 f_toy_kam.py CASE [r]; degree of truncation: environment variable DEG (default 6)."""
import subprocess
import sys
import numpy as np
from scipy.integrate import solve_ivp

CASE = int(sys.argv[1]) if len(sys.argv) > 1 else 0
eps, lam = 0.05, 1.0
if CASE == 0:
    V = np.array([0.90, -0.35, 0.21, 0.23, -0.95, 0.52])       # sites 2,3: resonant pair (bad); 0,1,4,5 are opened
    S = [0, 1, 4, 5]
    tau = np.array([1.3, 1.8, 1.0, 1.6])
else:
    V = np.array([0.90, -0.35, 0.21, 0.23, -0.95, 0.52, -0.08])
    S = [0, 1, 4, 5, 6]
    tau = np.array([1.3, 1.8, 1.0, 1.6, 1.15])
r = float(sys.argv[2]) if len(sys.argv) > 2 else 2.5e-3
N = len(V)
H = np.diag(V) + eps * (np.eye(N, k=1) + np.eye(N, k=-1))
X = [x for x in range(N) if x not in S]
b, nn = len(S), len(X)
rho = tau * r ** (4 / 3)
# opening (Lemma 14)
w, Q = np.linalg.eigh(H)
psi = np.zeros((N, b)); xi = np.zeros(b)
for c, j in enumerate(S):
    n = np.argmax(np.abs(Q[j]))
    psi[:, c] = Q[:, n] / Q[j, n]; xi[c] = w[n]
Phi = psi / np.linalg.norm(psi, axis=0)
A1, F1 = Phi[S], Phi[X]
ww, QQ = np.linalg.eigh(A1 @ A1.T)
s = QQ @ np.diag(np.sqrt(ww)) @ QQ.T
o = np.linalg.solve(s, A1); Fp = F1 @ o.T; g = np.linalg.inv(np.eye(b) + s)
U = np.zeros((N, nn)); U[S] = -Fp.T; U[X] = np.eye(nn) - Fp @ g @ Fp.T
A0 = U.T @ H @ U
print(f"case {CASE}: V={V}, eps={eps}, S={S}, xi-V={xi-V[S]}, H_X+M=\n{A0}\nrho={rho}")
inp = " ".join(map(repr, [b, nn, N, lam])) + "\n"
for a in (xi, A0, Phi, U, rho):
    inp += " ".join("%.17g" % v for v in np.asarray(a).ravel()) + "\n"
inp += "%.17g 8\n" % r
out = subprocess.run(["./f_toy_kam"], input=inp, capture_output=True, text=True)
print(out.stdout, out.stderr)
om = np.array([float(v) for v in out.stdout.split("OMEGA")[1].split()])
D = np.loadtxt("f_F.txt")
Fs = [D[D[:, 0] == n] for n in range(int(D[:, 0].max()) + 1)]


def flow(F, x):
    k, l, a, bb = F[:, 1:1 + b], F[:, 1 + b:1 + 2 * b], F[:, 1 + 2 * b:1 + 2 * b + nn], F[:, 1 + 2 * b + nn:1 + 2 * b + 2 * nn]
    c = F[:, -2] + 1j * F[:, -1]
    ex = np.hstack([l, a, bb]).astype(int)

    def rhs(t, u):
        x = u[:2 * b + 2 * nn] + 1j * u[2 * b + 2 * nn:]
        th, v = x[:b], x[b:]
        ph = c * np.exp(1j * (k @ th))
        pw = np.array([np.ones_like(v), v, v * v])
        cols = [pw[ex[:, i], i] for i in range(ex.shape[1])]
        full = ph * np.prod(cols, axis=0)
        gth = (1j * k * full[:, None]).sum(0)
        gv = np.zeros(ex.shape[1], complex)
        for i in range(ex.shape[1]):
            m = ex[:, i] > 0
            if m.any():
                gv[i] = (ph[m] * np.prod([cols[q][m] for q in range(ex.shape[1]) if q != i], axis=0) * ex[m, i] * pw[ex[m, i] - 1, i]).sum()
        gy, gz, gzb = gv[:b], gv[b:b + nn], gv[b + nn:]
        d = np.concatenate([gy, -gth, -1j * gzb, 1j * gz])
        return np.concatenate([d.real, d.imag])
    q = solve_ivp(rhs, (0, 1), np.concatenate([x.real, x.imag]), rtol=1e-12, atol=1e-16, method="DOP853")
    n = 2 * b + 2 * nn
    return q.y[:n, -1] + 1j * q.y[n:, -1]


def torus(th):
    x = np.zeros(2 * b + 2 * nn, complex); x[:b] = th
    for F in reversed(Fs):
        x = flow(F, x)
    zeta = np.sqrt(rho + x[b:2 * b]) * np.exp(-1j * x[:b])
    return Phi @ zeta + U @ x[2 * b:2 * b + nn], max(np.abs(x[:2 * b].imag).max(), np.abs(x[2 * b:2 * b + nn] - x[2 * b + nn:].conj()).max())


def nls(t, u):
    v = u[:N] + 1j * u[N:]
    d = -1j * (H @ v + lam * np.abs(v) ** 2 * v)
    return np.concatenate([d.real, d.imag])


th = np.array([0.3, 1.7, 2.9, 4.4, 5.6])[:b]
u0, rd = torus(th)
print("reality defect:", rd, " |u_j|/rho_j^(1/2) on S:", np.abs(u0[S]) / np.sqrt(rho), " |u_x| on X:", np.abs(u0[X]))
print("om - xi =", om - xi)
worst = 0
for t in (1.0, 30.0, 400.0, 3000.0):
    q = solve_ivp(nls, (0, t), np.concatenate([u0.real, u0.imag]), rtol=1e-13, atol=1e-17, method="DOP853")
    ut = q.y[:N, -1] + 1j * q.y[N:, -1]
    e1 = np.abs(torus(th + t * om)[0] - ut).max()
    e0 = np.abs(Phi @ (np.sqrt(rho) * np.exp(-1j * (th + t * xi))) - ut).max()
    print(f"t={t:7.1f}: |U(th+t om)-u(t)| = {e1:.2e}  relative to rho^(1/2): {e1/np.sqrt(rho.max()):.2e}   (linear flow only: {e0:.2e})")
    worst = max(worst, e1 / np.sqrt(rho.max()))
print("ALL OK" if worst < 1e-7 else "LARGE ERROR")
