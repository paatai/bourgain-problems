#!/usr/bin/env python3
"""AUDIT5D-KAM, script i (driver).  Two stages of the scheme of Section 10.3 with all its parts: O_1, KAM steps on Lam_1, O_2 with the much smaller
actions tau r_2^{4/3} (r_2 = last radius of stage 1), boundary term P_1^bd, T_2, Y_2, KAM steps on Lam_2.  Then the torus
   U(th) = O_1 o Phi^(1) o O_2 o Phi^(2) (th,0,0)
is compared with a direct integration of (1) on the chain of 8 sites.  Geometry: see i_two_rings.cpp.
Build: g++ -O2 -std=c++17 -o i_two_rings i_two_rings.cpp ; usage: python3 i_two_rings.py EPS [r_1] [steps of stage 1] [steps of stage 2] [CASE]
CASE 0: generic; CASE 1: V_6 = V_0 + 4e-4, a new mode in near resonance with an old one far away (allowed by the definition of S)."""
import subprocess
import sys
import numpy as np
from scipy.integrate import solve_ivp

eps = float(sys.argv[1]) if len(sys.argv) > 1 else 0.01
r1 = float(sys.argv[2]) if len(sys.argv) > 2 else 2.5e-3
st1 = int(sys.argv[3]) if len(sys.argv) > 3 else 2
st2 = int(sys.argv[4]) if len(sys.argv) > 4 else 5
lam = 1.0
V = np.array([0.90, -0.35, 0.21, 0.215, -0.95, 0.52, -0.08, 0.66])      # sites 2, 3: resonant pair |V_2-V_3| < eps, not excited
if len(sys.argv) > 5 and sys.argv[5] == "1":
    V[6] = V[0] + 4e-4; V[7] = -0.17
tau = [1.3, 1.8, 1.6, 1.15]
N = 8
H = np.diag(V) + eps * (np.eye(N, k=1) + np.eye(N, k=-1))
B1, S1, Z1, B2, S2, Z2, X1, X2 = [0, 1, 2], [0, 1], [2], [5, 6, 7], [6, 7], [5], [2, 3], [2, 3, 4, 5]


def opening(B, S, Z):
    HB = H[np.ix_(B, B)]; w, Q = np.linalg.eigh(HB); xi, col = [], []
    for j in S:
        i = B.index(j); n = np.argmax(np.abs(Q[i])); xi.append(w[n]); col.append(Q[:, n] * np.sign(Q[i, n]))
    Phi = np.array(col).T; a = [B.index(j) for j in S]; c = [B.index(x) for x in Z]
    A1, F1 = Phi[a], Phi[c]; ww, QQ = np.linalg.eigh(A1 @ A1.T); s = QQ @ np.diag(np.sqrt(ww)) @ QQ.T
    o = np.linalg.solve(s, A1); Fp = F1 @ o.T; g = np.linalg.inv(np.eye(len(S)) + s)
    U = np.zeros((len(B), len(Z))); U[a] = -Fp.T; U[c] = np.eye(len(Z)) - Fp @ g @ Fp.T
    return np.array(xi), Phi, U, U.T @ HB @ U - H[np.ix_(Z, Z)]


xi1, Ph1, U1, M1 = opening(B1, S1, Z1)
xi2, Ph2, U2, M2 = opening(B2, S2, Z2)
HX1 = H[np.ix_(X1, X1)]; A1 = HX1.copy(); A1[0, 0] += M1[0, 0]
A2 = H[np.ix_(X2, X2)].copy(); A2[3, 3] += M2[0, 0]
inp = " ".join("%.17g" % v for v in [lam, eps, st1, st2, r1] + tau) + "\n"
for a in (xi1, Ph1, U1, A1, HX1, xi2, Ph2, U2, A2):
    inp += " ".join("%.17g" % v for v in np.asarray(a).ravel()) + "\n"
print(f"eps={eps}, lam={lam}, V={V}, S_1={S1}, S_2={S2}")
out = subprocess.run(["./i_two_rings"], input=inp, capture_output=True, text=True)
print(out.stdout, out.stderr)
val = {l.split()[0]: np.array([float(v) for v in l.split()[1:]]) for l in out.stdout.splitlines() if l.startswith(("RHO", "OMEGA"))}
rho, om, om1 = val["RHO"], val["OMEGA"], val["OMEGA1"]
F1s, F2s = {}, {}
for l in open("f_F2.txt"):
    w = l.split(); st = int(w[0]); n = 8 if st == 1 else 16
    (F1s if st == 1 else F2s).setdefault(int(w[1 + n]), []).append([float(v) for v in w[1:1 + n] + w[2 + n:]])
F1s = [np.array(F1s[n]) for n in sorted(F1s)]; F2s = [np.array(F2s[n]) for n in sorted(F2s)]


def flow(F, x, b, nn):
    k = F[:, :b]; ex = F[:, b:2 * b + 2 * nn].astype(int); c = F[:, -2] + 1j * F[:, -1]; nv = b + 2 * nn

    def rhs(t, u):
        x = u[:2 * b + 2 * nn] + 1j * u[2 * b + 2 * nn:]; v = x[b:]
        ph = c * np.exp(1j * (k @ x[:b])); pw = np.array([np.ones_like(v), v, v * v])
        cols = [pw[ex[:, i], i] for i in range(nv)]; gth = (1j * k * (ph * np.prod(cols, axis=0))[:, None]).sum(0); gv = np.zeros(nv, complex)
        for i in range(nv):
            m = ex[:, i] > 0
            if m.any():
                gv[i] = (ph[m] * np.prod([cols[q][m] for q in range(nv) if q != i], axis=0) * ex[m, i] * pw[ex[m, i] - 1, i]).sum()
        d = np.concatenate([gv[:b], -gth, -1j * gv[b + nn:], 1j * gv[b:b + nn]])
        return np.concatenate([d.real, d.imag])
    q = solve_ivp(rhs, (0, 1), np.concatenate([x.real, x.imag]), rtol=1e-12, atol=1e-18, method="DOP853"); n = 2 * b + 2 * nn
    return q.y[:n, -1] + 1j * q.y[n:, -1]


def torus(th, with2=True):
    """with2=False: the torus after stage 1 alone (ring 2 at rest, its couplings ignored)"""
    u = np.zeros(N, complex)
    if with2:
        x = np.zeros(16, complex); x[:4] = th
        for F in reversed(F2s):
            x = flow(F, x, 4, 4)
        zeta2 = np.sqrt(rho[2:] + x[6:8]) * np.exp(-1j * x[2:4]); u[B2] = Ph2 @ zeta2 + U2[:, 0] * x[11]; u[4] = x[10]
        w = np.concatenate([x[:2], x[4:6], x[8:10], x[12:14]]); dfc = np.abs(x[:8].imag).max()
    else:
        w = np.zeros(8, complex); w[:2] = th[:2]; dfc = 0
    for F in reversed(F1s):
        w = flow(F, w, 2, 2)
    zeta1 = np.sqrt(rho[:2] + w[2:4]) * np.exp(-1j * w[:2]); u[B1] = Ph1 @ zeta1 + U1[:, 0] * w[4]; u[3] = w[5]
    return u, dfc


def nls(t, u):
    v = u[:N] + 1j * u[N:]; d = -1j * (H @ v + lam * np.abs(v) ** 2 * v)
    return np.concatenate([d.real, d.imag])


th = np.array([0.3, 1.7, 2.9, 4.4]); u0, dfc = torus(th); S = S1 + S2; sr = np.sqrt(rho)
print("reality defect %.1e;" % dfc, "|u_j|/rho_j^(1/2) on S:", np.abs(u0[S]) / sr, "; |u_x| elsewhere:", np.abs(u0[X2]))
print("om-xi:", om - np.concatenate([xi1, xi2]), "; change of om_0, om_1 by stage 2:", om[:2] - om1)
print("largest change of U on Lam_1 by stage 2: %.2e" % np.abs(u0[:4] - torus(th, False)[0][:4]).max())
worst = 0
for t in (1.0, 30.0, 400.0, 3000.0):
    q = solve_ivp(nls, (0, t), np.concatenate([u0.real, u0.imag]), rtol=1e-13, atol=1e-18, method="DOP853"); ut = q.y[:N, -1] + 1j * q.y[N:, -1]
    e = np.abs(torus(th + t * om)[0] - ut); u1 = torus(th + t * np.concatenate([om1, xi2]))[0]
    lin = np.zeros(N, complex); lin[B1] = Ph1 @ (sr[:2] * np.exp(-1j * (th[:2] + t * xi1))); lin[B2] = Ph2 @ (sr[2:] * np.exp(-1j * (th[2:] + t * xi2)))
    print(f"t={t:7.1f}: error on Lam_1 {e[:4].max():.2e}, on ring 2 and site 4 {e[4:].max():.2e} = {e[4:].max()/sr[2:].min():.2e} rho_(2)^(1/2);"
          f"  linear flow only: {np.abs(lin-ut)[:4].max():.2e}, {np.abs(lin-ut)[4:].max():.2e};  frequencies before stage 2: {np.abs(u1-ut)[4:].max():.2e}")
    worst = max(worst, e[:4].max() / sr[:2].min(), e[4:].max() / sr[2:].min())
print("ALL OK" if worst < 1e-6 else "LARGE ERROR")
