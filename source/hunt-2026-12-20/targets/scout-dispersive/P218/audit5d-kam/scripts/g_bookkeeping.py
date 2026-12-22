#!/usr/bin/env python3
"""AUDIT5D-KAM, script g.  The identity (10.6) for m = 1 and the passage (J_1) => (J_2), evaluated point by point.

d = 1, sites -14..14, R_1 = 4, R_2 = 12, so B_1 = {|x|<=3}, |x| = 4, 5 in no ring, B_2 = {6<=|x|<=11} (not connected), |x| = 12 in no ring.
O_1, O_2 are the opening maps of Lemma 14.  X_F is the time one map of a random real gauge invariant F of degree <= 2 in theta,y (S_1)
and z_x (x in Lam_1\\S_1); the homological equation plays no role for the identity.  Compared are
   LHS = HH( O_1( X_F( O_2(theta,y,z) ) ) )
   RHS = const + om2.y + <z,(H_{Lam_2\\S_2}+M2)z> + P_2 + Gam_2 + HH_{Lam_2^c},  P_2 = P_1^fin + P_1^bd + P_2^op  (T_2, Y_2, last sum as in Lemma 16),
with P_1^fin := (N_1+P_1)∘X_F - const - omfin.y - <z,(H+Mfin)z> for ARBITRARY omfin, Mfin, and P_1^bd := Gam_1∘X_F - Gam_1.
Then the same is done for the KAM-free case F = 0, m = 1.  p = 1 and p = 2."""
import numpy as np
from scipy.integrate import solve_ivp

rng = np.random.default_rng(5)
X = list(range(-14, 15)); ix = {x: n for n, x in enumerate(X)}; N = len(X)
R1, R2 = 4, 12
eps, lam = 0.04, 0.7
V = rng.uniform(-1, 1, N)
V[ix[2]] = V[ix[3]] + 0.01                                  # a resonant pair of sites that are not excited
H = np.diag(V) + eps * (np.eye(N, k=1) + np.eye(N, k=-1))
B1 = [x for x in X if abs(x) <= R1 - 1]; B2 = [x for x in X if R1 + 2 <= abs(x) <= R2 - 1]
S1 = [-2, 0, 1]; S2 = [8, -9]
for a, v in ((-2, .93), (0, -.55), (1, .31), (8, .77), (-9, -.81)):
    V[ix[a]] = v; H[ix[a], ix[a]] = v
Lam1 = [x for x in X if abs(x) <= R1]; Lam2 = [x for x in X if abs(x) <= R2]


def sub(A, B):
    return H[np.ix_([ix[x] for x in A], [ix[x] for x in B])]


def opening(B, S):
    HB = sub(B, B); Z = [x for x in B if x not in S]
    w, Q = np.linalg.eigh(HB); xi, col = [], []
    for j in S:
        n = np.argmax(np.abs(Q[B.index(j)])); xi.append(w[n]); col.append(Q[:, n] * np.sign(Q[B.index(j), n]))
    Phi = np.array(col).T
    a = [B.index(j) for j in S]; c = [B.index(x) for x in Z]
    A1, F1 = Phi[a], Phi[c]
    ww, QQ = np.linalg.eigh(A1 @ A1.T); s = QQ @ np.diag(np.sqrt(ww)) @ QQ.T
    o = np.linalg.solve(s, A1); Fp = F1 @ o.T; g = np.linalg.inv(np.eye(len(S)) + s)
    U = np.zeros((len(B), len(Z))); U[a] = -Fp.T; U[c] = np.eye(len(Z)) - Fp @ g @ Fp.T
    M = U.T @ HB @ U - sub(Z, Z)
    J = np.hstack([Phi, U])
    assert np.abs(J.T @ J - np.eye(len(B))).max() < 1e-13 and np.abs(Phi.T @ HB @ U).max() < 1e-13
    return np.array(xi), Phi, U, M, Z


xi1, Ph1, U1, M1, Z1 = opening(B1, S1)
xi2, Ph2, U2, M2, Z2 = opening(B2, S2)
rho1 = 1e-3 * np.array([1.1, 1.7, 1.4]); rho2 = 2e-4 * np.array([1.9, 1.2])
W1 = [x for x in Lam1 if x not in S1]                         # normal sites of stage 1
W2 = [x for x in Lam2 if x not in S1 + S2]

# random F of degree <= 2: coefficients c (k; type)
b1, n1 = len(S1), len(W1)
terms = []
for _ in range(60):
    k = rng.integers(-2, 3, b1); t = rng.integers(0, 6); c = 0.05 * (rng.normal() + 1j * rng.normal())
    if t == 0: k[0] -= k.sum(); terms.append((k, "1", None, c * 1e-3))
    if t == 1: k[0] -= k.sum(); terms.append((k, "y", rng.integers(b1), c))
    if t == 2: k[0] += 1 - k.sum(); terms.append((k, "z", rng.integers(n1), c * 1e-2))      # k.1 = |alpha|-|beta| = 1
    if t == 3: k[0] += 2 - k.sum(); terms.append((k, "zz", tuple(rng.integers(n1, size=2)), c))
    if t == 4: k[0] -= k.sum(); terms.append((k, "zbz", tuple(rng.integers(n1, size=2)), c))
    if t == 5: k[0] += 1 - k.sum(); terms.append((k, "z", W1.index([-4, 4][rng.integers(2)]), c * 1e-2))   # sources at the boundary


def Fval_grad(th, y, z):
    """F = 2 Re sum(c e^{ik.th} monomial); returns F, F_th, F_y, F_zbar"""
    zb = z.conj(); f = 0; ft = np.zeros(b1); fy = np.zeros(b1); fz = np.zeros(n1, complex); fzb = np.zeros(n1, complex)
    for k, t, i, c in terms:
        e = c * np.exp(1j * (k @ th))
        m = {"1": lambda: 1, "y": lambda: y[i], "z": lambda: z[i], "zz": lambda: z[i[0]] * z[i[1]], "zbz": lambda: zb[i[0]] * z[i[1]]}[t]()
        f += 2 * (e * m).real; ft += 2 * (1j * k * e * m).real
        if t == "y": fy[i] += 2 * e.real
        if t == "z": fz[i] += e; fzb[i] += np.conj(e)
        if t == "zz":
            fz[i[0]] += e * z[i[1]]; fz[i[1]] += e * z[i[0]]; fzb[i[0]] += np.conj(e * z[i[1]]); fzb[i[1]] += np.conj(e * z[i[0]])
        if t == "zbz":
            fzb[i[0]] += e * z[i[1]]; fz[i[1]] += e * zb[i[0]]; fz[i[0]] += np.conj(e * z[i[1]]); fzb[i[1]] += np.conj(e * zb[i[0]])
    return f, ft, fy, fzb


def XF(th, y, z):
    def rhs(t, u):
        _, ft, fy, fzb = Fval_grad(u[:b1], u[b1:2 * b1], u[2 * b1:2 * b1 + n1] + 1j * u[2 * b1 + n1:])
        d = -1j * fzb
        return np.concatenate([fy, -ft, d.real, d.imag])
    u = solve_ivp(rhs, (0, 1), np.concatenate([th, y, z.real, z.imag]), rtol=1e-13, atol=1e-17, method="DOP853").y[:, -1]
    return u[:b1], u[b1:2 * b1], u[2 * b1:2 * b1 + n1] + 1j * u[2 * b1 + n1:]


def quad(z, A):
    return (z.conj() @ A @ z).real


for p in (1, 2):
    G = lambda t: lam * t ** (p + 1) / (p + 1)

    def HH(u):                                                # u: vector on X
        return quad(u, H) + G(np.abs(u) ** 2).sum()

    def HHpart(z, Y):
        zz = np.array([z[x] for x in Y]); return quad(zz, sub(Y, Y)) + G(np.abs(zz) ** 2).sum()

    def bond(z, inside, outside):                              # 2 eps Re sum conj(z_x) z_x', x inside, x' outside, |x-x'| = 1
        return 2 * eps * sum((np.conj(z[x]) * z[y]).real for x in inside for y in outside if abs(x - y) == 1)

    def op_terms(B, S, Ph, U, Z, zeta, z, lam_old, lam_new):   # T, Y, last sum of Lemma 16
        zB = np.array([z[x] for x in Z]); hat = Ph @ zeta + U @ zB
        full = dict(zip(B, hat)); minus = {x: full[x] - (z[x] if x in Z else 0) for x in B}
        T = 2 * eps * sum((np.conj(minus[x]) * z[y]).real for x in B for y in X if y not in B and abs(x - y) == 1 and y in lam_new)
        assert all(x not in S and y in lam_new for x in B for y in X if y not in B and abs(x - y) == 1)
        Y = G(np.abs(hat) ** 2).sum()
        last = sum(G(abs(z[x]) ** 2) for x in lam_new if x not in lam_old and x not in B)
        return T, Y, last

    worst1 = worst2 = 0
    for trial in range(6):
        sc = 10. ** -rng.uniform(2.2, 3.5)
        th1, th2 = rng.uniform(0, 2 * np.pi, 3), rng.uniform(0, 2 * np.pi, 2)
        y1, y2 = 1e-4 * rng.normal(size=3), 1e-5 * rng.normal(size=2)
        z = {x: sc * (rng.normal() + 1j * rng.normal()) for x in X if x not in S1 + S2}
        # --- m = 1 without KAM: HH∘O_1, variables z on X \ S_1
        zz1 = dict(z); zz1.update({x: sc * (rng.normal() + 1j * rng.normal()) for x in S2})

        def O1(th, y, zd):
            zeta = np.sqrt(rho1 + y) * np.exp(-1j * th); u = np.array([zd.get(x, 0) for x in X], complex)
            hat = Ph1 @ zeta + U1 @ np.array([zd[x] for x in Z1])
            for x, v in zip(B1, hat): u[ix[x]] = v
            return u, zeta

        def N1P1(th, y, zd):                                   # part of (10.6), m = 1, in Lam_1 (without const)
            zeta = np.sqrt(rho1 + y) * np.exp(-1j * th); zv = np.array([zd[x] for x in W1])
            A = sub(W1, W1).copy(); a = [W1.index(x) for x in Z1]; A[np.ix_(a, a)] += M1
            return xi1 @ y + quad(zv, A) + sum(op_terms(B1, S1, Ph1, U1, Z1, zeta, zd, [], Lam1))
        out1 = [x for x in X if abs(x) > R1]
        lhs = HH(O1(th1, y1, zz1)[0])
        rhs = xi1 @ rho1 + N1P1(th1, y1, zz1) + bond(zz1, Lam1, out1) + HHpart(zz1, out1)
        worst1 = max(worst1, abs(lhs - rhs) / abs(lhs))
        # --- (J_1) => (J_2)
        zeta2 = np.sqrt(rho2 + y2) * np.exp(-1j * th2)
        after2 = dict(z)                                       # O_2
        for x, v in zip(B2, Ph2 @ zeta2 + U2 @ np.array([z[x] for x in Z2])): after2[x] = v
        th_, y_, w_ = XF(th1, y1, np.array([after2[x] for x in W1]))
        moved = np.abs(w_ - np.array([after2[x] for x in W1])).max()
        afterF = dict(after2); afterF.update(zip(W1, w_))
        lhs = HH(O1(th_, y_, afterF)[0])
        omfin = xi1 + 1e-3 * rng.normal(size=3); Mf = 1e-3 * rng.normal(size=(n1, n1)); Mf = (Mf + Mf.T) / 2   # arbitrary splitting
        a = [W1.index(x) for x in Z1]; Mf[np.ix_(a, a)] += M1
        zv1 = np.array([z[x] for x in W1])
        P1fin = N1P1(th_, y_, afterF) - omfin @ y1 - quad(zv1, sub(W1, W1) + Mf)
        P1bd = bond(afterF, Lam1, out1) - bond(after2, Lam1, out1)
        T2, Y2, last2 = op_terms(B2, S2, Ph2, U2, Z2, zeta2, z, Lam1, Lam2)
        A2 = sub(W2, W2).copy(); a1 = [W2.index(x) for x in W1]; A2[np.ix_(a1, a1)] += Mf
        a2 = [W2.index(x) for x in Z2]; A2[np.ix_(a2, a2)] += M2
        zv2 = np.array([z[x] for x in W2]); out2 = [x for x in X if abs(x) > R2]
        rhs = xi1 @ rho1 + xi2 @ rho2 + omfin @ y1 + xi2 @ y2 + quad(zv2, A2) + P1fin + P1bd + T2 + Y2 + last2 + bond(z, Lam2, out2) + HHpart(z, out2)
        # P_1^bd depends only on th_1,y_1 and z in Lam_1^+ (unchanged by O_2)
        zt = dict(z); zt.update({x: 0 for x in S2 + Z2 + [x for x in X if abs(x) >= R2]})
        afF2 = dict(zt); afF2.update(zip(W1, w_))
        assert abs(bond(afF2, Lam1, out1) - bond(zt, Lam1, out1) - P1bd) < 1e-18
        assert np.isfinite(lhs) and np.isfinite(rhs)               # y stays > -rho
        worst2 = max(worst2, abs(lhs - rhs) / abs(lhs))
        print(f"p={p} trial {trial}: |z|~{sc:.1e}, X_F moves z by {moved:.1e}, P_1^bd={P1bd:+.2e}, T_2={T2:+.2e}, Y_2={Y2:+.2e}; relative error (J_1)=>(J_2): {abs(lhs-rhs)/abs(lhs):.1e}")
    print(f"p={p}: identity (10.6), m=1: worst relative error {worst1:.1e};  (J_1)=>(J_2): {worst2:.1e}")
    ok = worst1 < 1e-12 and worst2 < 1e-10
    print("OK" if ok else "PROBLEM")
