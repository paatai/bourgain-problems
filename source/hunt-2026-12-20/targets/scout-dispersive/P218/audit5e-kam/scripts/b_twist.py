#!/usr/bin/env python3
"""AUDIT5E-KAM, script b: the twist of Section 11.7 on true ring operators (d = 1 and d = 2, two rings, shell block in between).
(1) Z_4 = (lam/2) sum (2T_{nn'}-delta T_nn) I_n I_n' against a direct phase average of K_4.
(2) Lemma 23(b),(c) and formula (11.13): derivatives of d = k.om+s1 Om_a+s2 Om_b (with om, Om from (11.11), KAM changes omitted)
    in every V_x and in tau_{n0}, by central differences, against D_x and lam rho [2 sum psi_{n0}^2 D_x - T k_{n0}].
(3) The dichotomy of Prop. 26(a) for the WORST real vector k (|k_n| <= 1 = k_{n0}), found by linear programming:
    min_k max( 4|B| max_x |D_x| , 2|B| |2 sum psi_{n0}^2 D_x - T k_{n0}| ) >= 1 is what the proof claims (1/4 and 1-2/4)."""
import itertools
import sys
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(20261222)
lam = 1.0


class Rings:
    def __init__(self, d, R1, ell, eps, V=None, rho=(1e-5, 1e-6)):
        self.d, self.ell, self.eps, self.rho = d, ell, eps, rho
        R2 = 2 * R1
        self.sites = np.array(list(itertools.product(range(-R2, R2 + 1), repeat=d)))
        sup = np.abs(self.sites).max(1)
        self.ring = np.where(sup <= R1, 1, 2)
        self.R = {0: -1, 1: R1, 2: R2}
        D1 = np.abs(self.sites[:, None, :] - self.sites[None, :, :]).sum(2)
        self.dist = D1
        self.hop = eps * (D1 == 1)
        self.V = rng.uniform(-1, 1, len(self.sites)) if V is None else V
        self.centres = None

    def solve(self, V):
        """eigenpairs of H_{B_1}, H_{B_2}; psi as columns on all sites"""
        E, psi, q = [], [], []
        for m in (1, 2):
            I = np.where(self.ring == m)[0]
            w, U = np.linalg.eigh(self.hop[np.ix_(I, I)] + np.diag(V[I]))
            P = np.zeros((len(V), len(I))); P[I] = U
            E.append(w); psi.append(P); q += [m] * len(I)
        return np.concatenate(E), np.concatenate(psi, 1), np.array(q)

    def setup(self):
        E, psi, q = self.solve(self.V)
        x = np.abs(psi).argmax(0); self.centres = x; self.q = q
        # l^1 distances to Z^d minus Lam_q (cube: R_q+1-sup norm) and to Lam_{q-1}
        s = self.sites[x]; sup = np.abs(s).max(1)
        dp = np.array([self.R[a] + 1 - b for a, b in zip(q, sup)])
        dm = np.array([1e9 if a == 1 else np.maximum(np.abs(p) - self.R[1], 0).sum() for a, p in zip(q, s)])
        self.dp, self.dm = dp, dm
        out, inn = dp <= self.ell, dm <= self.ell
        self.S = np.where(~out & ~inn)[0]
        self.active = (dp > self.ell / 2) & (dm > self.ell / 2)
        self.Y = np.where((out & (q == 1)) | (inn & (q == 2)))[0]        # block out_1 u in_2
        self.out2 = np.where(out & (q == 2))[0]
        self.gaps = [np.diff(np.sort(E[q == m])).min() for m in (1, 2)]

    def freq(self, V, tau):
        """(11.11) without KAM changes: om_n = E_n+Z_n on S, block eigenvalues, E_a+Z_a on out_2.  Also psi^2 of all modes"""
        E, psi, q = self.solve(V)
        T = (psi ** 2).T @ (psi ** 2)
        I0 = np.zeros(len(E)); I0[self.S] = np.array(self.rho)[q[self.S] - 1] * tau[self.S]
        Z = np.where(self.active, lam * (2 * T @ I0 - np.diag(T) * I0), 0.0)
        Y = self.Y
        B0 = np.diag(E[Y]) + psi[:, Y].T @ self.hop @ psi[:, Y] * (q[Y][:, None] != q[Y][None, :])
        mu, eta = np.linalg.eigh(B0 + np.diag(Z[Y]))
        mu0, eta0 = np.linalg.eigh(B0)
        return dict(E=E, psi=psi, q=q, T=T, Z=Z, om=E + Z, mu=mu, eta=eta, mu0=mu0, eta0=eta0, psic=psi[:, Y] @ eta0, blockgap=np.diff(mu).min())


def phase_average_test():
    n, N = 4, 5
    psi = np.linalg.qr(rng.normal(size=(N, N)))[0][:, :n]
    I = rng.uniform(0.2, 1, n)
    M = 9; ph = 2 * np.pi * np.arange(M) / M                              # exact for trigonometric degree <= 8
    tot = 0.0
    for th in itertools.product(ph, repeat=n - 1):                        # one phase can be fixed by gauge invariance
        u = psi @ (np.sqrt(I) * np.exp(1j * np.array((0,) + th)))
        tot += lam / 2 * (np.abs(u) ** 4).sum()
    T = (psi ** 2).T @ (psi ** 2)
    return abs(tot / M ** (n - 1) - lam / 2 * I @ (2 * T - np.diag(np.diag(T))) @ I)


print("(1) phase average of K_4 against (lam/2)<I,(2T-diag T)I>: error %.1e" % phase_average_test())
bad = 0
for d, R1, ell, eps in ((1, 24, 6, 0.05), (1, 24, 6, 0.15), (1, 40, 10, 0.3), (2, 5, 2, 0.02), (2, 5, 2, 0.06)):
    r = Rings(d, R1, ell, eps)
    for _ in range(200):                                                 # avoid accidental tiny gaps: they are excluded by (G2), (G3)
        r.setup()
        f = r.freq(r.V, np.ones(len(r.V)))
        if min(r.gaps) > 1e-5 and f["blockgap"] > 1e-5:
            break
        r.V = rng.uniform(-1, 1, len(r.V))
    n = len(r.V); tau = rng.uniform(1, 2, n); f = r.freq(r.V, tau)
    print(f"d={d}, eps={eps}: |B_1|={sum(r.ring==1)}, |B_2|={sum(r.ring==2)}, |S|={len(r.S)}, block {len(r.Y)}, out_2 {len(r.out2)}; gaps {min(r.gaps):.1e}, {f['blockgap']:.1e}")
    # Lemma 23(b): exact derivative of mu0_c in V_x (first order perturbation theory for psi_a, no difference quotient)
    E, psi, q, Y = f["E"], f["psi"], f["q"], r.Y
    worst = 0.0
    for x in range(n):
        dpsi = np.zeros((n, n))
        for m in (1, 2):
            J = np.where(q == m)[0]; g = E[J][None, :] - E[J][:, None]; np.fill_diagonal(g, np.inf)
            dpsi[:, J] = psi[:, J] @ (np.outer(psi[x, J], psi[x, J]) / g)
        dB = np.diag(psi[x, Y] ** 2) + (dpsi[:, Y].T @ r.hop @ psi[:, Y] + psi[:, Y].T @ r.hop @ dpsi[:, Y]) * (q[Y][:, None] != q[Y][None, :])
        worst = max(worst, np.abs(np.einsum("ac,ab,bc->c", f["eta0"], dB, f["eta0"]) - f["psic"][x] ** 2).max())
    print(f"    Lemma 23(b): max |d mu0_c/dV_x - psi_c(x)^2| = {worst:.1e}")
    # Lemma 23(c)
    w23 = 0.0
    for m in (1, 2):
        a = [i for i, l in enumerate(Y) if q[l] == m and r.active[l]]; S = [l for l in r.S if q[l] == m]; Bq = r.ring == m
        if S:
            lhs = (f["eta"][a] ** 2).T @ f["T"][np.ix_(Y[a], S)]; rhs = (f["psic"][Bq] ** 2).T @ (psi[Bq][:, S] ** 2)
            w23 = max(w23, np.abs(lhs - rhs).max())
    print(f"    Lemma 23(c): max difference = {w23:.1e}")
    # (2) derivatives of d for random and for resonance-type k
    lab = [("mu", c) for c in range(len(Y))] + [("out", a) for a in r.out2]
    prof = lambda a: f["psic"][:, a[1]] ** 2 if a[0] == "mu" else psi[:, a[1]] ** 2
    val = lambda ff, a: ff["mu"][a[1]] if a[0] == "mu" else ff["om"][a[1]]
    e1 = e2 = 0.0; mins = 9e9; nV = nt = 0
    for trial in range(60):
        k = np.zeros(n)
        if trial % 3 == 0:                                                # e_i+e_j-e_l-e_n
            for s, l in zip((1, 1, -1, -1), rng.choice(r.S, 4)):
                k[l] += s
        elif trial % 3 == 1:                                              # long k, many components of the same size
            k[r.S] = rng.integers(-3, 4, len(r.S))
        else:
            k[rng.choice(r.S, 2, replace=False)] = (1, -1)
        if not k.any():
            continue
        s1, s2 = rng.integers(-1, 2, 2); a, b = lab[rng.integers(len(lab))], lab[rng.integers(len(lab))]
        kap = np.abs(k).max(); n0 = int(np.where(np.abs(k) == kap)[0][0]); m = q[n0]; Bq = np.where(r.ring == m)[0]; rho = r.rho[m - 1]
        D = (psi ** 2) @ k + s1 * prof(a) + s2 * prof(b)
        dd = lambda V, t: (lambda g: k @ np.where(np.isin(np.arange(n), r.S), g["om"], 0) + s1 * val(g, a) + s2 * val(g, b))(r.freq(V, t))
        h = 1e-6
        for x in rng.choice(Bq, 6):
            Vp, Vm = r.V.copy(), r.V.copy(); Vp[x] += h; Vm[x] -= h
            e1 = max(e1, abs((dd(Vp, tau) - dd(Vm, tau)) / (2 * h) - D[x]) / kap)
        # tau: d is linear in I up to the block, so take a large step
        tp, tm = tau.copy(), tau.copy(); tp[n0] += 0.4; tm[n0] -= 0.4
        num = (dd(r.V, tp) - dd(r.V, tm)) / 0.8
        th = lam * rho * (2 * (psi[Bq, n0] ** 2 * D[Bq]).sum() - f["T"][n0, n0] * k[n0])
        e2 = max(e2, abs(num - th) / (lam * rho * kap))
        c1, c2 = 6 * len(Bq) * np.abs(D[Bq]).max() / kap, 3 * len(Bq) * abs(th) / (lam * rho * kap)
        mins = min(mins, max(c1, c2)); nV += c1 >= 1; nt += c1 < 1
    print(f"    (11.12): |dd/dV_x - D_x|/kap <= {e1:.1e};  (11.13): error/(lam rho kap) <= {e2:.1e} (rounding level {1e-15/min(r.rho):.0e});  normalized speed max(6|B|D, 3|B|twist) >= {mins:.1f}")
    # (3) worst real k by linear programming, for several n0 and with normal modes
    best = 9e9
    for trial in range(12):
        m = 1 + trial % 2; Bq = np.where(r.ring == m)[0]; S = np.array([l for l in r.S if q[l] == m]); n0 = rng.choice(S); nB = len(Bq)
        P = psi[np.ix_(Bq, S)] ** 2; pn = psi[Bq, n0] ** 2; T0 = f["T"][n0, n0]
        extra = np.zeros(nB)
        if trial >= 4:
            s1, s2 = [(1, 0), (1, -1), (1, 1), (-1, -1)][trial % 4]; a, b = lab[rng.integers(len(lab))], lab[rng.integers(len(lab))]
            extra = (s1 * prof(a) + s2 * prof(b))[Bq]
        # variables k_S (k_{n0} = kap >= 1 scaled: use kap = 1 and extra scaled by c in [0,1]), t
        nv = len(S) + 2; c = np.zeros(nv); c[-1] = 1
        A = np.hstack([4 * nB * P, 4 * nB * extra[:, None], -np.ones((nB, 1))]); A = np.vstack([A, np.hstack([-4 * nB * P, -4 * nB * extra[:, None], -np.ones((nB, 1))])])
        tw = np.concatenate([2 * pn @ P, [2 * pn @ extra], [0]]) * 2 * nB; tw[list(S).index(n0)] -= 2 * nB * T0
        t1, t2 = tw.copy(), -tw.copy(); t1[-1] = t2[-1] = -1; A = np.vstack([A, t1, t2])
        bd = [(-1, 1)] * len(S) + [(0, 1), (0, None)]; bd[list(S).index(n0)] = (1, 1)
        res = linprog(c, A_ub=A, b_ub=np.zeros(len(A)), bounds=bd, method="highs")
        best = min(best, res.fun)
    print(f"    (3) worst real k: min max(4|B| max|D_x|, 2|B| twist) = {best:.2f} (the proof needs >= 1)")
    bad += best < 1 - 1e-9 or mins < 1
# the extreme case of the inequality: psi_{n0} constant on B, an eigenbasis for which D can vanish: T = 1/|B|
for nB in (8, 16):
    # discrete Hartley basis: psi_n^2 = (1+sin(4 pi n x/N))/N; n0 = 0 is constant
    x = np.arange(nB); P = np.array([(np.cos(2 * np.pi * l * x / nB) + np.sin(2 * np.pi * l * x / nB)) ** 2 / nB for l in range(nB)]).T
    T = P.T @ P; k = np.zeros(nB); k[0] = 1; k[nB // 2] = -1             # both constant: D = 0
    print(f"extreme case |B|={nB}: max|D|={np.abs(P@k).max():.1e}, |B|*|2 sum psi^2 D - T k| = {nB*abs(2*(P[:,0]*(P@k)).sum()-T[0,0]*k[0]):.3f} (proof: >= 1-2/3.9 = 0.487)")
print("ALL OK" if not bad else "FAILURE")
