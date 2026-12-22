#!/usr/bin/env python3
"""AUDIT5D-KAM, script b.  Lemmas 13, 14, 19 with the literal definitions of Section 10.1, on rings in Z^1 and Z^2.
V uniform on [-1,1] (V_* = 1, D_0 = 1/2, A_0 = 3), eps such that q = 2 d A_0 eps^{1/2} <= e^{-5}.
Goodness is tested with a rescaled linear solve, so that G(x,y) is resolved relative to e^{-8|x-y|} (no underflow problem).
"""
import itertools
import math
import numpy as np

rng = np.random.default_rng(20261222)
np.set_printoptions(linewidth=160, precision=3)


def ring(d, r1, r2):
    R = range(-r2, r2 + 1)
    pts = [x for x in itertools.product(R, repeat=d) if r1 <= sum(map(abs, x)) <= r2]
    P = np.array(pts)
    D = np.abs(P[:, None, :] - P[None, :, :]).sum(2)
    return P, D


class Ring:
    def __init__(s, d, r1, r2, ell, eps):
        s.d, s.eps = d, eps
        s.P, s.D = ring(d, r1, r2)
        s.N = len(s.P)
        s.A = (s.D == 1).astype(float)
        a = np.abs(s.P).sum(1)
        s.inner = np.nonzero((a > r1 - 2 + ell) & (a < r2 + 1 - ell))[0]
        assert all((s.D[j] == 1).sum() == 2 * d for j in s.inner)

    def H(s, V):
        return s.eps * s.A + np.diag(V)

    def energy(s, V, j, E0=None):
        """fixed point E = V_j - eps^2 <chi, G_{B\\j}(E) chi>, returns E, idx of B\\j, G chi"""
        idx = np.delete(np.arange(s.N), j)
        K = s.H(V)[np.ix_(idx, idx)]
        chi = s.A[idx, j]
        E = V[j] if E0 is None else E0
        for _ in range(60):
            g = np.linalg.solve(K - E * np.eye(len(idx)), chi)
            E2 = V[j] - s.eps ** 2 * chi @ g
            if abs(E2 - E) < 1e-17:
                break
            E = E2
        return E, idx, g

    def goodness(s, V, j, E):
        """max over x,y of |G_{B\\j}(x,y;E)| / (|eps|^{-1/4} (1+|x-j|+|y-j|)^{4d+4} e^{-8|x-y|}): j is A-good (at this E) iff <= A"""
        idx = np.delete(np.arange(s.N), j)
        D = s.D[np.ix_(idx, idx)]
        dj = s.D[idx, j]
        K = s.H(V)[np.ix_(idx, idx)] - E * np.eye(len(idx))
        worst = 0.0
        # only y with a chance matter; do all y (batched)
        for ys in np.array_split(np.arange(len(idx)), max(1, len(idx) // 64)):
            W = np.exp(8.0 * (D[:, ys].T[:, :, None] - D[:, ys].T[:, None, :]))      # e^{8|x-y|} K e^{-8|x'-y|}
            M = K[None] * np.where(K[None] != 0, W, 0)
            rhs = np.zeros((len(ys), len(idx), 1))
            rhs[np.arange(len(ys)), ys, 0] = 1
            u = np.abs(np.linalg.solve(M, rhs)[:, :, 0])
            worst = max(worst, (u / (abs(s.eps) ** -0.25 * (1 + dj[None, :] + dj[ys][:, None]) ** (4.0 * s.d + 4))).max())
        return worst

    def opening(s, V, Sp):
        """Phi, U, M of Lemma 14 by the formulas of Lemma 12 (own code), xi"""
        N, eps = s.N, s.eps
        psi, xi = np.zeros((N, len(Sp))), np.zeros(len(Sp))
        for k, j in enumerate(Sp):
            E, idx, g = s.energy(V, j)
            psi[j, k] = 1
            psi[idx, k] = -eps * g
            xi[k] = E
        Bp = np.setdiff1d(np.arange(N), Sp)
        Gr = psi.T @ psi
        Phi = psi / np.sqrt(np.diag(Gr))
        A1, F1 = Phi[Sp], Phi[Bp]
        w, Q = np.linalg.eigh(A1 @ A1.T)
        sq = Q @ np.diag(np.sqrt(w)) @ Q.T
        o = np.linalg.solve(sq, A1)
        Fp = F1 @ o.T
        g = np.linalg.inv(np.eye(len(Sp)) + sq)
        U = np.zeros((N, len(Bp)))
        U[Sp] = -Fp.T
        U[Bp] = np.eye(len(Bp)) - Fp @ g @ Fp.T
        H = s.H(V)
        M = U.T @ H @ U - H[np.ix_(Bp, Bp)]
        return dict(psi=psi, xi=xi, Phi=Phi, U=U, M=M, Bp=Bp, Gr=Gr, H=H)


def test(d, r1, r2, ell, eps, label, nV=2):
    Rg = Ring(d, r1, r2, ell, eps)
    q = 2 * d * 3 * math.sqrt(eps)
    print(f"--- {label}: d={d}, ring {r1}..{r2}, {Rg.N} sites, inner {len(Rg.inner)}, eps={eps:g}, q={q:.4g} (e^-5={math.exp(-5):.4g})")
    for trial in range(nV):
        V = rng.uniform(-1, 1, Rg.N)
        h = 1e-9
        Vr = np.floor(V / h) * h
        A2, A4, A1 = [], [], []
        ratio = []
        for j in Rg.inner:
            Er = Rg.energy(Vr, j)[0]
            gr = Rg.goodness(Vr, j, Er)
            E = Rg.energy(V, j)[0]
            gv = Rg.goodness(V, j, E)
            ratio.append(gv / gr)
            if gr <= 2:
                A2.append(j)
                if gv > 4:
                    print("   !! 2-good for [V] but not 4-good for V")
            if gv <= 1:
                A1.append(j)
                if gr > 2:
                    print("   !! 1-good for V but not in S^(m)")
        Sp = np.array(A2)
        r = Rg.opening(V, Sp)
        n = len(Sp)
        offG = np.abs(r['Gr'] - np.diag(np.diag(r['Gr']))).max()
        eig = np.abs(r['H'] @ r['psi'] - r['psi'] * r['xi']).max()
        T = np.hstack([r['Phi'], r['U']])
        uni = np.abs(T.T @ T - np.eye(Rg.N)).max()
        cross = np.abs(r['U'].T @ r['H'] @ r['Phi']).max()
        dia = np.abs(r['Phi'].T @ r['H'] @ r['Phi'] - np.diag(r['xi'])).max()
        # decay (10.2) for M and U-1, sup part
        D, Bp = Rg.D, r['Bp']
        ds = D[np.ix_(Bp, Sp)].min(1)
        wt = np.exp(D[np.ix_(Bp, Bp)] + 2 * ds[:, None] + 2 * ds[None, :])
        Mw = np.abs(r['M']) * wt
        noise = 1e-15 * wt
        cM = np.where(np.abs(r['M']) > 1e-14, Mw, 0).max() / eps
        U1 = r['U'][Bp] - np.eye(len(Bp))
        cU = np.where(np.abs(U1) > 1e-14, np.abs(U1) * wt, 0).max() / eps
        cPhi = max((np.abs(r['psi'][x, k]) * math.exp(6 * D[x, j])) for k, j in enumerate(Sp) for x in range(Rg.N) if x != j and abs(r['psi'][x, k]) > 1e-15) / math.sqrt(eps)
        print(f"   V#{trial}: |S'|={n} of {len(Rg.inner)} inner sites (2-good for [V]); goodness ratio V/[V] in [{min(ratio):.6f},{max(ratio):.6f}]; Gram off-diag {offG:.1e}; "
              f"H psi-xi psi {eig:.1e}; unitarity {uni:.1e}; <U,H Phi> {cross:.1e}; Phi^T H Phi-diag xi {dia:.1e}")
        print(f"        sup constants: |psi-1|<= {cPhi:.3g} eps^1/2 e^-6|x-j|; |M_xy| <= {cM:.3g} eps e^-(|x-y|+2d+2d); |U-1| <= {cU:.3g} eps e^-(..); max|xi-V| = {np.abs(r['xi']-V[Sp]).max():.2e} (eps^3/2={eps**1.5:.1e})")
        spec = np.sort(np.concatenate([r['xi'], np.linalg.eigvalsh(r['H'][np.ix_(Bp, Bp)] + r['M'])])) if len(Bp) else np.sort(r['xi'])
        print(f"        spec(H_B) = {{xi_j}} u spec(H_(B\\S')+M): max difference {np.abs(spec-np.linalg.eigvalsh(r['H'])).max():.1e}")
        # Lipschitz bounds in one V_i, numerically (central difference), and column sums
        if len(Sp):
            worst_xi, worst_M = 0, 0
            for i in rng.choice(Sp, size=min(8, n), replace=False):
                dv = 1e-5
                Vp, Vm = V.copy(), V.copy()
                Vp[i] += dv; Vm[i] -= dv
                rp, rm = Rg.opening(Vp, Sp), Rg.opening(Vm, Sp)
                dxi = ((rp['xi'] - Vp[Sp]) - (rm['xi'] - Vm[Sp])) / (2 * dv)
                worst_xi = max(worst_xi, np.abs(dxi).sum())
                worst_M = max(worst_M, np.linalg.norm(rp['M'] - rm['M'], 2) / (2 * dv)) if len(Bp) else 0
            print(f"        one V_i varies: max_i sum_j |d(xi_j-V_j)/dV_i| = {worst_xi:.2e}, max_i ||dM/dV_i|| = {worst_M:.2e}  (allowed: 1/8)")


if __name__ == "__main__":
    test(1, 42, 79, 6, 1e-6, "ring in Z")
    test(1, 2, 60, 4, 1e-6, "ring in Z, larger inner part", nV=2)
    test(2, 8, 13, 2, 3e-7, "ring in Z^2", nV=1)
    # larger eps: the identities and the smallness needed for (N1') do not need the literal goodness, only |G| not too large
    test(1, 2, 20, 3, 1e-3, "ring in Z, eps = 1e-3", nV=2)
