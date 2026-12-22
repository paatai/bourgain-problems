#!/usr/bin/env python3
"""AUDIT7-KAM, script f (driver).  The scheme of Section 12 on a chain of N sites with several rings; ALL N modes (also the shell modes) are opened.
The torus U(theta) = Psi_M(theta,0) (dimension N = full dimension) is compared with a direct integration of (1).
Build: g++ -O2 -std=c++17 -o f_full_torus f_full_torus.cpp ;  usage: python3 f_full_torus.py CASE [eps] [rho1] [ratio] [twist]"""
import subprocess, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import linear_sum_assignment
arg = sys.argv[1:] + [None] * 9
case = arg[0] or "A"; eps = float(arg[1] or 0.02); rho1 = float(arg[2] or 1e-4); ratio = float(arg[3] or 1e-2); twist = arg[4]
lam, Dmax, DEGn, DEGk, steps, rfac, etamin = 1.0, 6, 8, 6, 5, 0.05, 0.05
CASES = {   # ring sizes, (n_in, n_out) of each ring, potential
 "A": ([3, 3], [(0, 1), (1, 0)], [0.62, -0.35, 0.153, 0.150, -0.81, 0.91]),                                  # shell pair 2,3 in resonance
 "B": ([3, 3, 3], [(0, 1), (1, 1), (1, 0)], [0.62, -0.35, 0.153, 0.150, -0.81, 0.910, 0.907, -0.12, 0.44]),  # two resonant shell pairs 2,3 and 5,6
 "C": ([4, 4], [(0, 2), (2, 0)], [0.62, 0.624, -0.35, 0.153, 0.150, -0.352, 0.91, -0.6]),                    # a resonant pair in ring 1, shell block of 4 modes with two resonant pairs
 "D": ([3, 2, 3], [(0, 1), (1, 1), (1, 0)], [0.62, -0.35, 0.153, 0.150, 0.91, 0.905, -0.81, 0.33]),          # ring 2 consists of shell modes only
}
sizes, io, V0 = CASES[case]; V0 = np.array(V0); N = len(V0); st = np.cumsum([0] + sizes)
hop = eps * (np.eye(N, k=1) + np.eye(N, k=-1))
def ring(V, I, ref=None):
    w, Q = np.linalg.eigh(np.diag(V[I]) + hop[np.ix_(I, I)]); c = linear_sum_assignment(-(Q ** 2 if ref is None else (ref.T @ Q) ** 2))[1]; w, Q = w[c], Q[:, c]
    return w, Q * (np.sign(np.diag(Q)) if ref is None else np.sign((ref * Q).sum(0)))
RI = [np.arange(st[i], st[i + 1]) for i in range(len(sizes))]; REF = [ring(V0, I)[1] for I in RI]
nop = [(io[i - 1][1] if i else 0) + sizes[i] - io[i][1] for i in range(len(sizes))]          # number of modes opened at each stage
tau0 = np.array([1.3, 1.8, 1.6, 1.15, 1.45, 1.05, 1.9, 1.25, 1.7])[:N]
rho0 = np.concatenate([[rho1 * ratio ** i] * k for i, k in enumerate(nop)])
def run(V, tau, quiet=False):
    inp = [lam, eps, len(sizes), Dmax, DEGn, DEGk, steps, rfac, etamin, N]; P = []; o = 0
    for i, I in enumerate(RI):
        E, Q = ring(V, I, REF[i]); P.append(Q); inp += [sizes[i], io[i][0], io[i][1]] + list(E) + list(Q.ravel()) + list((rho0 * tau)[o:o + nop[i]]); o += nop[i]
    out = subprocess.run(["./f_full_torus"], input=" ".join("%.17g" % v for v in inp), capture_output=True, text=True)
    if not quiet: print(out.stdout, out.stderr)
    val = {l.split()[0]: np.array([float(v) for v in l.split()[1:]]) for l in out.stdout.splitlines() if l.startswith(("OMEGA", "PSI"))}
    stages = []; cur = None; L = open("f_gen.txt").read().split("\n"); i = 0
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
    v = u[:N] + 1j * u[N:]; d = -1j * (H @ v + lam * np.abs(v) ** 2 * v); return np.concatenate([d.real, d.imag])
if __name__ == "__main__":
    R = run(V0, tau0); om, psi = R["om"], R["psi"]; ro = rho0 * tau0; T = (psi ** 2) @ (psi ** 2).T
    E = np.array([p @ H @ p for p in psi])
    print(f"CASE {case}: eps={eps}, rings {sizes}, V={V0}\nactions rho = {ro}\npsi_n^2 (rows = modes in the order of opening):\n{(psi**2).round(3)}")
    print("orthonormal basis: |psi psi^T-1| = %.1e" % np.abs(psi @ psi.T - np.eye(N)).max())
    print("om-E       :", om - E); print("lam(2T-diag T)rho:", lam * (2 * T @ ro - np.diag(T) * ro))
    th = np.array([0.3, 1.7, 2.9, 4.4, 5.1, 0.9, 3.6, 2.2, 1.1])[:N]; u0 = torus(R, th, tau0); worst = 0
    print("|<psi_n,U(theta)>|/rho_n^(1/2):", (np.abs(psi @ u0) / np.sqrt(ro)).round(4))
    for t in (1.0, 30.0, 400.0, 3000.0):
        q = solve_ivp(nls, (0, t), np.concatenate([u0.real, u0.imag]), rtol=1e-13, atol=1e-19, method="DOP853"); ut = q.y[:N, -1] + 1j * q.y[N:, -1]
        e = np.abs(psi @ (torus(R, th + t * om, tau0) - ut)) / np.sqrt(ro); lin = np.abs(psi @ ut - np.sqrt(ro) * np.exp(-1j * (th + t * E))) / np.sqrt(ro)
        print(f"t={t:7.1f}: error in the mode n, divided by rho_n^(1/2): {np.array2string(e, precision=1)};  linear flow: {np.array2string(lin, precision=1)}"); worst = max(worst, e.max())
    print("FULL TORUS OK" if worst < 1e-5 else "LARGE ERROR", "%.1e" % worst)
    if twist:
        h = 0.02; dt = np.zeros((N, N))
        for j in range(N):
            tp, tm = tau0.copy(), tau0.copy(); tp[j] += h; tm[j] -= h; dt[:, j] = (run(V0, tp, True)["om"] - run(V0, tm, True)["om"]) / (2 * h * rho0[j] * lam)
        F = 2 * T - np.diag(np.diag(T)); print("d omega_n/d tau_n0 / (lam rho_n0^0), all KAM steps of all stages, minus (2T-diag T): max over n, for each n0:", np.array2string(np.abs(dt - F).max(0), precision=1)); print("2T-diag T:\n", F.round(3))
