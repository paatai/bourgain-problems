#!/usr/bin/env python3
"""AUDIT8-KAM, script c (driver).  Theorem G on a chain of N sites with several rings: i du/dt = Hu + f(|u|^2)u, f(t) = lam t^p + c t^{p+1}; ALL N modes
(also the shell modes) are opened.  Tests: (E_m)(c1)-(c3), Prop. 38(b'),(e); the torus U(theta) = Psi_M(theta,0) of full dimension against a direct
integration of the equation; the p-th divided differences (13.5) of all frequencies in every single amplitude.
Build: g++ -O2 -std=c++17 -o c_scheme_p c_scheme_p.cpp ;  usage: python3 c_scheme_p.py CASE p c eps rho1 ratio [twist]
environment: TR = "Dmax,DEGn,DEGk[;Dmax,DEGn,DEGk...]" for the stages, STEPS, THR, RHIGH, FULL=1 (print the output of the C++ part)"""
import subprocess, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linear_sum_assignment
import os
arg = sys.argv[1:] + [None] * 9
case = arg[0] or "A"; pp = int(arg[1] or 2); c2 = float(arg[2] or 0.); eps = float(arg[3] or 0.02); rho1 = float(arg[4] or 1e-2); ratio = float(arg[5] or 1e-2); twist = arg[6]
lam, steps, rfac, etamin = 1.0, int(os.environ.get("STEPS", "5")), 0.05, 0.05
TAG = os.environ.get("TAG", "x")
CASES = {   # ring sizes, (n_in, n_out) of each ring, potential
 "A": ([3, 3], [(0, 1), (1, 0)], [0.62, -0.35, 0.153, 0.150, -0.81, 0.91]),                                  # shell pair 2,3 in resonance
 "B": ([3, 3, 3], [(0, 1), (1, 1), (1, 0)], [0.62, -0.35, 0.153, 0.150, -0.81, 0.910, 0.907, -0.12, 0.44]),  # two resonant shell pairs 2,3 and 5,6
 "C": ([4, 4], [(0, 2), (2, 0)], [0.62, 0.624, -0.35, 0.153, 0.150, -0.352, 0.91, -0.6]),                    # a resonant pair in ring 1, shell block of 4 modes with two resonant pairs
 "G": ([5, 5], [(0, 3), (3, 0)], [0.62, -0.35, 0.21, -0.77, 0.4530, 0.4500, -0.12, 0.93, -0.56, 0.05]),           # regime of the theorem: rho_2 << rho_1^3, wide shell, forced oscillation g_n > rho_n^(1/2)
 "D": ([3, 2, 3], [(0, 1), (1, 1), (1, 0)], [0.62, -0.35, 0.153, 0.150, 0.91, 0.905, -0.81, 0.33]),          # ring 2 consists of shell modes only
}
sizes, io, V0 = CASES[case]; V0 = np.array(V0); N = len(V0); st = np.cumsum([0] + sizes)
tr = [[int(v) for v in t.split(",")] for t in os.environ.get("TR", "8,10,8").split(";")]; tr = (tr + [tr[-1]] * len(sizes))[:len(sizes)]
hop = eps * (np.eye(N, k=1) + np.eye(N, k=-1))
def ring(V, I, ref=None):
    w, Q = np.linalg.eigh(np.diag(V[I]) + hop[np.ix_(I, I)]); c = linear_sum_assignment(-(Q ** 2 if ref is None else (ref.T @ Q) ** 2))[1]; w, Q = w[c], Q[:, c]
    return w, Q * (np.sign(np.diag(Q)) if ref is None else np.sign((ref * Q).sum(0)))
RI = [np.arange(st[i], st[i + 1]) for i in range(len(sizes))]; REF = [ring(V0, I)[1] for I in RI]
nop = [(io[i - 1][1] if i else 0) + sizes[i] - io[i][1] for i in range(len(sizes))]          # number of modes opened at each stage
tau0 = np.array([1.3, 1.8, 1.6, 1.15, 1.45, 1.05, 1.9, 1.25, 1.7, 1.55])[:N]
rho0 = np.concatenate([[rho1 * ratio ** i] * k for i, k in enumerate(nop)])
def run(V, tau, quiet=False):
    inp = [lam, c2, eps, pp, len(sizes)] + sum(tr, []) + [steps, rfac, etamin, N]; P = []; o = 0
    for i, I in enumerate(RI):
        E, Q = ring(V, I, REF[i]); P.append(Q); inp += [sizes[i], io[i][0], io[i][1]] + list(E) + list(Q.ravel()) + list((rho0 * tau)[o:o + nop[i]]); o += nop[i]; inp += [1.5 * np.sqrt((rho0 * tau)[o:o + nop[i + 1]].max()) if i + 1 < len(sizes) else 0.]
    d = "/tmp/c8_" + TAG; os.makedirs(d, exist_ok=True)
    out = subprocess.run([os.path.abspath("c_scheme_p")], input=" ".join("%.17g" % v for v in inp), capture_output=True, text=True, cwd=d)
    if not quiet: print(out.stdout, out.stderr)
    val = {l.split()[0]: np.array([float(v) for v in l.split()[1:]]) for l in out.stdout.splitlines() if l.startswith(("OMEGA", "PSI"))}
    stages = []; cur = None; L = open(d + "/f_gen.txt").read().split("\n"); i = 0
    while i < len(L):
        w = L[i].split(); i += 1
        if not w: continue
        if w[0] == "STAGE": cur = dict(head=[int(v) for v in w[1:]], chi=[], F=[], P=P[int(w[1]) - 1]); stages.append(cur)
        elif w[0] == "ETA": cur["eta"] = np.array([float(v) for v in w[1:]])
        elif w[0] == "GEN":
            k = int(w[4]); A = np.array([[float(v) for v in l.split()] for l in L[i:i + k]]); i += k
            if w[1] == "CHI": cur["chi"].append((int(w[2]), int(w[3]), A))
            if w[1] == "F": cur["F"].append((int(w[2]), int(w[3]), A))
    return dict(om=val["OMEGA"], psi=val["PSI"].reshape(N, N), stages=stages)
def flow(G, x):
    b, nn, F = G
    if len(F) == 0: return x
    k = F[:, :b]; ex = F[:, b:2 * b + 2 * nn].astype(int); c = F[:, -2] + 1j * F[:, -1]; nv = b + 2 * nn; mx = ex.max() + 1
    def rhs(t, u):
        x = u[:2 * b + 2 * nn] + 1j * u[2 * b + 2 * nn:]; v = x[b:]; ph = c * np.exp(1j * (k @ x[:b])) if b else c; pw = np.array([v ** e for e in range(mx)])
        cols = [pw[ex[:, i], i] for i in range(nv)]; full = np.prod(cols, axis=0); gth = (1j * k * (ph * full)[:, None]).sum(0) if b else np.zeros(0); gv = np.zeros(nv, complex)
        for i in range(nv):
            m = ex[:, i] > 0
            if m.any(): gv[i] = (ph[m] * np.prod([cols[q][m] for q in range(nv) if q != i] or [np.ones(m.sum())], axis=0) * ex[m, i] * pw[ex[m, i] - 1, i]).sum()
        d = np.concatenate([gv[:b], -gth, -1j * gv[b + nn:], 1j * gv[b:b + nn]]); return np.concatenate([d.real, d.imag])
    q = solve_ivp(rhs, (0, 1), np.concatenate([x.real, x.imag]), rtol=1e-12, atol=1e-19, method="DOP853"); n = 2 * b + 2 * nn
    return q.y[:n, -1] + 1j * q.y[n:, -1]
def torus(R, th, tau):
    """Psi_M(theta,0): coordinates x = (theta,y,z,zbar) of the stage"""
    u = np.zeros(N, complex); x = np.concatenate([np.array(th, complex), np.zeros(N)]); ro = rho0 * tau
    for s in reversed(R["stages"]):
        m, bo, nout, nin, n, no = s["head"]; nnew = nout + n; b2 = bo + nnew - no
        for F in reversed(s["F"]): x = flow(F, x)
        sq = np.sqrt(ro[bo:b2] + x[b2 + bo:2 * b2]); q = np.concatenate([sq * np.exp(-1j * x[bo:b2]), x[2 * b2:2 * b2 + no]]); qb = np.concatenate([sq * np.exp(1j * x[bo:b2]), x[2 * b2 + no:]])
        x = np.concatenate([x[:bo], x[b2:b2 + bo], q, qb])
        for c in reversed(s["chi"]): x = flow(c, x)
        q, qb = x[2 * bo:2 * bo + nnew], x[2 * bo + nnew:]; nb = nout + nin; eta = s["eta"].reshape(nb, nb)
        f = lambda v: (eta @ v[:nb] if nb else v[:0], v[nb:])
        (z, r), (zb, rb) = f(q), f(qb); u[RI[m - 1]] = s["P"] @ np.concatenate([z[nout:], r]); x = np.concatenate([x[:2 * bo], z[:nout], zb[:nout]])
    return u
H = np.diag(V0) + hop
def nls(t, u):
    v = u[:N] + 1j * u[N:]; a2 = np.abs(v) ** 2; d = -1j * (H @ v + (lam * a2 ** pp + c2 * a2 ** (pp + 1)) * v); return np.concatenate([d.real, d.imag])
if __name__ == "__main__":
    R = run(V0, tau0); om, psi = R["om"], R["psi"]; ro = rho0 * tau0; T = (psi ** 2) @ (psi ** (2 * pp)).T      # T[n,n0] = sum_x psi_n(x)^2 psi_n0(x)^{2p}
    E = np.array([p @ H @ p for p in psi])
    print(f"CASE {case}: p={pp}, f(t) = {lam} t^{pp} + {c2} t^{pp+1}, eps={eps}, rings {sizes}, V={V0}, truncation (Dmax,DEGn,DEGk) per stage {tr}\nactions rho = {ro}\npsi_n^2 (rows = modes in the order of opening):\n{(psi**2).round(3)}")
    print("orthonormal basis: |psi psi^T-1| = %.1e" % np.abs(psi @ psi.T - np.eye(N)).max())
    print("om-E       :", om - E)
    th = np.array([0.3, 1.7, 2.9, 4.4, 5.1, 0.9, 3.6, 2.2, 1.1, 5.7])[:N]; u0 = torus(R, th, tau0); worst = 0
    print("|<psi_n,U(theta)>|/rho_n^(1/2):", (np.abs(psi @ u0) / np.sqrt(ro)).round(4))
    for t in (1.0, 30.0, 400.0, 3000.0):
        q = solve_ivp(nls, (0, t), np.concatenate([u0.real, u0.imag]), rtol=1e-13, atol=1e-19, method="DOP853"); ut = q.y[:N, -1] + 1j * q.y[N:, -1]
        e = np.abs(psi @ (torus(R, th + t * om, tau0) - ut)) / np.sqrt(ro); lin = np.abs(psi @ ut - np.sqrt(ro) * np.exp(-1j * (th + t * E))) / np.sqrt(ro)
        print(f"t={t:7.1f}: error in the mode n, divided by rho_n^(1/2): {np.array2string(e, precision=1)};  linear flow: {np.array2string(lin, precision=1)}"); worst = max(worst, e.max())
    print("FULL TORUS OK" if worst < 1e-5 else "LARGE ERROR", "%.1e" % worst)
    print("(12.12): for every mode n: |mean over theta_n of e^{i theta_n}Q_n|/rho_n^(1/2)-1, the rest h_n, and |g_n|/rho_n^(1/2), g_n = mean over the angles of the stage of n")
    q = np.repeat(np.arange(len(nop)), nop); res = []
    for n in range(N):
        val = []
        for a in range(4):
            for c in range(4):                    # theta_n takes 4 values; the other angles of the same stage are shifted together by 4 values
                t2 = th.copy(); t2[q == q[n]] += np.pi / 2 * c; t2[n] = th[n] + np.pi / 2 * a; val.append((t2[n], psi[n] @ torus(R, t2, tau0)))
        ang, Q = np.array([v[0] for v in val]), np.array([v[1] for v in val]); s0 = np.sqrt(ro[n]); g = Q.mean(); cn = (np.exp(1j * ang) * Q).mean(); res.append((abs(cn) / s0 - 1, np.abs(Q - g - cn * np.exp(-1j * ang)).max() / s0, abs(g) / s0))
    print("  c_n/rho_n^(1/2)-1:", np.array2string(np.array([r[0] for r in res]), precision=1)); print("  h_n:", np.array2string(np.array([r[1] for r in res]), precision=1)); print("  g_n:", np.array2string(np.array([r[2] for r in res]), precision=3))
    if twist:
        from itertools import combinations
        pts = np.linspace(1, 2, pp + 1); F = lam * ((pp + 1) * T - pp * np.diag(np.diag(T))); DD = np.zeros((N, N)); D1 = np.zeros((N, N))
        for j in range(N):
            O = []
            for v in pts: t = tau0.copy(); t[j] = v; O.append(run(V0, t, True)["om"])
            a = list(O); D1[:, j] = (a[-1] - a[0]) / rho0[j] ** pp
            for k in range(1, pp + 1): a = [(a[i + 1] - a[i]) / (pts[i + k] - pts[i]) for i in range(len(a) - 1)]
            DD[:, j] = a[0] / rho0[j] ** pp
        np.set_printoptions(linewidth=220, suppress=True)
        print("(13.5): p-th divided difference of omega_n in tau_n0 (points %s), divided by rho_n0^p; rows n, columns n0:\n" % pts, DD.round(5)); print("lam(p+1-p delta)T_{n n0}:\n", F.round(5)); np.set_printoptions(suppress=False)
        w, Q = np.linalg.eigh(H); ex = Q[:, linear_sum_assignment(-(psi @ Q) ** 2)[1]].T; Tx = (ex ** 2) @ (ex ** (2 * pp)).T; Fx = lam * ((pp + 1) * Tx - pp * np.diag(np.diag(Tx)))
        print("max over n of the difference, for each n0:", np.array2string(np.abs(DD - F).max(0), precision=1)); print("the same, with T from the exact eigenfunctions of H (|psi-exact| = %.1e, residual linear coupling %.1e):" % (np.abs(np.abs(psi) - np.abs(ex)).max(), np.abs(psi @ H @ psi.T - np.diag(E)).max()), np.array2string(np.abs(DD - Fx).max(0), precision=1)); print("for comparison: max_n |omega_n(tau_n0=2)-omega_n(tau_n0=1)|/rho_n0^p:", np.array2string(np.abs(D1).max(0), precision=2))
