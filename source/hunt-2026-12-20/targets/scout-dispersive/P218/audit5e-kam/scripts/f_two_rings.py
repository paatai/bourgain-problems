#!/usr/bin/env python3
"""AUDIT5E-KAM, script f (driver).  Two stages of the scheme of Section 11 with all its parts (Birkhoff normal form in each ring, opening of
eigenfunctions, boundary terms, shell block across the two rings, KAM steps with diagonal normal operator).  The torus
   U(th) = O_1 o Phi^(1) o O_2 o Phi^(2) (th,0,0)
is compared with a direct integration of (1), and the derivatives of the FINAL frequencies in tau_n and V_x with (11.13) and D_x.
Build: g++ -O2 -std=c++17 -o f_two_rings f_two_rings.cpp ; usage: python3 f_two_rings.py CASE EPS [rho_1] [r_1] [steps 1] [steps 2] [twist]
CASE 0: V_0 ~ V_1 and V_6 ~ V_7 (resonant pairs, BOTH members excited), V_3 ~ V_4 (shell block mixed across the rings).
CASE 1: in addition V_6 = V_1+3e-3: modes of different rings in near resonance."""
import subprocess
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linear_sum_assignment

arg = sys.argv[1:] + [None] * 9
case = int(arg[0] or 0); eps = float(arg[1] or 0.01); rho1 = float(arg[2] or 1e-4); r1 = float(arg[3] or 1e-3); st1 = int(arg[4] or 2); st2 = int(arg[5] or 5); twist = arg[6]
lam, J, etamin = 1.0, 3, 0.05
V0 = np.array([0.62, 0.624, -0.35, 0.153, 0.150, -0.81, 0.91, 0.913])
if case == 1:
    V0[6] = V0[1] + 3e-3; V0[7] = -0.12
tau0 = np.array([1.3, 1.8, 1.6, 1.15])
rho = np.array([rho1, rho1, rho1 ** 2 ** 0.5, rho1 ** 2 ** 0.5])           # rho_{m+1} = rho_m^{2^beta}, beta = 1/2, as in the text
N = 8
hop = eps * (np.eye(N, k=1) + np.eye(N, k=-1))


def ring(V, I, ref=None):
    w, Q = np.linalg.eigh(np.diag(V[I]) + hop[np.ix_(I, I)])
    c = linear_sum_assignment(-(Q ** 2 if ref is None else (ref.T @ Q) ** 2))[1]; w, Q = w[c], Q[:, c]
    s = np.sign(Q[np.arange(4), np.arange(4)]) if ref is None else np.sign((ref * Q).sum(0))
    return w, Q * s


REF = [ring(V0, np.arange(4))[1], ring(V0, np.arange(4, 8))[1]]


def run(V, tau, quiet=False):
    E1, p1 = ring(V, np.arange(4), REF[0]); E2, p2 = ring(V, np.arange(4, 8), REF[1])
    inp = " ".join("%.17g" % v for v in np.concatenate([[lam, eps, J, st1, st2, r1, etamin], rho * tau, E1, p1.ravel(), E2, p2.ravel()]))
    out = subprocess.run(["./f_two_rings"], input=inp, capture_output=True, text=True)
    if not quiet:
        print(out.stdout, out.stderr)
    val = {l.split()[0]: np.array([float(v) for v in l.split()[1:]]) for l in out.stdout.splitlines() if l.split() and l.split()[0] in ("OMEGA", "OMEGA1", "NORMAL", "ETA")}
    gen = {}
    for l in open("f_gen.txt"):
        w = l.split(); gen.setdefault(w[0], {}).setdefault(int(w[1]), []).append([float(v) for v in w[2:]])
    return dict(E=np.concatenate([E1, E2]), p1=p1, p2=p2, gen={a: [np.array(g[i]) for i in sorted(g)] for a, g in gen.items()}, **val)


def flow(F, x, b, nn):
    """time-one map of X_F, x = (th, y, z, zb) complex"""
    k = F[:, :b]; ex = F[:, b:2 * b + 2 * nn].astype(int); c = F[:, -2] + 1j * F[:, -1]; nv = b + 2 * nn; mx = ex.max() + 1

    def rhs(t, u):
        x = u[:2 * b + 2 * nn] + 1j * u[2 * b + 2 * nn:]; v = x[b:]
        ph = c * np.exp(1j * (k @ x[:b])) if b else c; pw = np.array([v ** e for e in range(mx)])
        cols = [pw[ex[:, i], i] for i in range(nv)]; gth = (1j * k * (ph * np.prod(cols, axis=0))[:, None]).sum(0) if b else np.zeros(0); gv = np.zeros(nv, complex)
        for i in range(nv):
            m = ex[:, i] > 0
            if m.any():
                gv[i] = (ph[m] * np.prod([cols[q][m] for q in range(nv) if q != i], axis=0) * ex[m, i] * pw[ex[m, i] - 1, i]).sum()
        d = np.concatenate([gv[:b], -gth, -1j * gv[b + nn:], 1j * gv[b:b + nn]])
        return np.concatenate([d.real, d.imag])
    q = solve_ivp(rhs, (0, 1), np.concatenate([x.real, x.imag]), rtol=1e-12, atol=1e-18, method="DOP853"); n = 2 * b + 2 * nn
    return q.y[:n, -1] + 1j * q.y[n:, -1]


def torus(R, th, tau, with2=True):
    rt = rho * tau; u = np.zeros(N, complex)
    if with2:
        x = np.zeros(16, complex); x[:4] = th
        for F in reversed(R["gen"]["F2"]):
            x = flow(F, x, 4, 4)
        eta = R["ETA"].reshape(4, 4); z, zb = eta @ x[8:12], eta @ x[12:16]
        s = np.sqrt(rt[2:] + x[6:8]); q = np.concatenate([z[2:], s * np.exp(-1j * x[2:4]), zb[2:], s * np.exp(1j * x[2:4])])
        for F in reversed(R["gen"]["CHI2"]):
            q = flow(F, q, 0, 4)
        u[4:] = R["p2"] @ q[:4]; w = np.concatenate([x[:2], x[4:6], z[:2], zb[:2]]); dfc = max(np.abs(x[:8].imag).max(), np.abs(x[8:12] - x[12:16].conj()).max())
    else:
        w = np.zeros(8, complex); w[:2] = th[:2]; dfc = 0
    for F in reversed(R["gen"]["F1"]):
        w = flow(F, w, 2, 2)
    s = np.sqrt(rt[:2] + w[2:4]); q = np.concatenate([s * np.exp(-1j * w[:2]), w[4:6], s * np.exp(1j * w[:2]), w[6:8]])
    for F in reversed(R["gen"]["CHI1"]):
        q = flow(F, q, 0, 4)
    u[:4] = R["p1"] @ q[:4]
    return u, dfc


R = run(V0, tau0); om = R["OMEGA"]; Sm = [0, 1, 6, 7]; E = R["E"]
psi = np.zeros((N, N)); psi[:4, :4] = R["p1"]; psi[4:, 4:] = R["p2"]; T = (psi ** 2).T @ (psi ** 2)
print(f"CASE {case}, eps={eps}, lam={lam}, V={V0}, tau={tau0}, rho={rho}")
print("psi^2 of the opened modes (columns 0,1,6,7):\n", (psi[:, Sm] ** 2).round(3))
Hm = np.diag(V0) + hop


def nls(t, u):
    v = u[:N] + 1j * u[N:]; d = -1j * (Hm @ v + lam * np.abs(v) ** 2 * v)
    return np.concatenate([d.real, d.imag])


th = np.array([0.3, 1.7, 2.9, 4.4]); u0, dfc = torus(R, th, tau0); sr = np.sqrt(rho * tau0)
print("reality defect %.1e; |<psi_n,U>|/rho_n^(1/2) on S:" % dfc, np.abs(psi[:, Sm].T @ u0) / sr, "; |<psi_a,U>| of the shell modes 2..5:", np.abs(psi[:, 2:6].T @ u0))
I0 = np.zeros(N); I0[Sm] = rho * tau0
print("om-E:", om - E[Sm], "; first order lam((2T-diag T)I):", (lam * (2 * T @ I0 - np.diag(T) * I0))[Sm], "; change of om_0, om_1 by stage 2:", om[:2] - R["OMEGA1"])
worst = 0
for t in (1.0, 30.0, 400.0, 3000.0):
    q = solve_ivp(nls, (0, t), np.concatenate([u0.real, u0.imag]), rtol=1e-13, atol=1e-18, method="DOP853"); ut = q.y[:N, -1] + 1j * q.y[N:, -1]
    e = np.abs(torus(R, th + t * om, tau0)[0] - ut); lin = psi[:, Sm] @ (sr * np.exp(-1j * (th + t * E[Sm])))
    first = psi[:, Sm] @ (sr * np.exp(-1j * (th + t * (E[Sm] + (lam * (2 * T @ I0 - np.diag(T) * I0))[Sm]))))
    print(f"t={t:7.1f}: error on ring 1 {e[:4].max():.2e} = {e[:4].max()/sr[:2].min():.1e} rho_1^(1/2), on ring 2 {e[4:].max():.2e} = {e[4:].max()/sr[2:].min():.1e} rho_2^(1/2);"
          f"  linear flow: {np.abs(lin-ut)[:4].max():.1e}, {np.abs(lin-ut)[4:].max():.1e};  psi_n with first order frequencies: {np.abs(first-ut)[:4].max():.1e}, {np.abs(first-ut)[4:].max():.1e}")
    worst = max(worst, e[:4].max() / sr[:2].min(), e[4:].max() / sr[2:].min())
print("TORUS OK" if worst < 1e-6 else "LARGE ERROR")
if twist:
    print("derivatives of the final frequencies (all KAM steps of both stages) by central differences")
    ks = [np.array(k) for k in ((1, -1, 0, 0), (0, 0, 1, -1), (1, 0, -1, 0), (2, -1, -1, 0), (1, 1, 1, 1))]
    h = 0.02; dt = np.zeros((4, 4)); dn = np.zeros((4, 4))
    for j in range(4):
        tp, tm = tau0.copy(), tau0.copy(); tp[j] += h; tm[j] -= h; a, b_ = run(V0, tp, True), run(V0, tm, True)
        dt[:, j] = (a["OMEGA"] - b_["OMEGA"]) / (2 * h); dn[:, j] = (np.sort(a["NORMAL"]) - np.sort(b_["NORMAL"])) / (2 * h)
    hv = 1e-6; dV = np.zeros((4, N))
    for x in range(N):
        Vp, Vm = V0.copy(), V0.copy(); Vp[x] += hv; Vm[x] -= hv; dV[:, x] = (run(Vp, tau0, True)["OMEGA"] - run(Vm, tau0, True)["OMEGA"]) / (2 * hv)
    TS = (2 * T - np.diag(np.diag(T)))[np.ix_(Sm, Sm)]
    for k in ks:
        D = (psi[:, Sm] ** 2) @ k; tw = k @ dt / rho / lam; n0 = int(np.abs(k).argmax()); Bq = range(4) if n0 < 2 else range(4, 8)
        form = 2 * (psi[:, Sm[n0]] ** 2 * D)[list(Bq)].sum() - T[Sm[n0], Sm[n0]] * k[n0]
        print(f"k={k}: d(k.om)/dV_x = {np.round(k @ dV, 5)}\n      D_x           = {np.round(D, 5)}\n      d(k.om)/dtau_n/(lam rho_n) = {np.round(tw, 5)}, (2T-diag T)k = {np.round(TS @ k, 5)}; at n0={Sm[n0]}: formula (11.13) {form:.5f};"
              f"  dichotomy: |B|max|D_x|/kap = {4*np.abs(D[list(Bq)]).max()/abs(k[n0]):.3f}, |B||twist|/kap = {4*abs(tw[n0])/abs(k[n0]):.3f}")
