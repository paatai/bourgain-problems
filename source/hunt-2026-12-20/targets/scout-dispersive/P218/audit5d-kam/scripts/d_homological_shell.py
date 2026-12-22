#!/usr/bin/env python3
"""AUDIT5D-KAM, script d.  Prop. 15, weighted bounds (1)-(3), with the weight only in the boundary shell.
Lam = chain of n sites, core = first nc sites (contains S), shell Sh = last ell sites, X = Lam \\ S.  A = H_X + M with a random symmetric M,
w_x w_x' |M_xx'| <= 1.  Right sides with w_x |Y_x| <= 1, w_x w_y |Y_xy| <= 1 are chosen as the WORST ones (l^1-dual), i.e. we compute
the exact norms of the solution operators.  The number  k.omega =: a  is tuned so that divisors of core type and of shell type are
of size gam AT THE SAME TIME.  Checked: max ratio * gam^2 (vectors), * gam^3 (matrices), * gam^6 (Lipschitz) bounded as gam -> 0,
and the entries of F at |x| = R_m are <= Q^C gam^-3 e^{-ell}.
"""
import numpy as np

rng = np.random.default_rng(7)
np.set_printoptions(linewidth=170, precision=3)


def setup(nc, ell, eps, seed):
    r = np.random.default_rng(seed)
    n = nc + ell
    V = r.uniform(-1, 1, n)
    S = np.sort(r.choice(np.arange(nc - 1), size=nc // 2, replace=False))
    X = np.setdiff1d(np.arange(n), S)
    H = np.diag(V) + eps * (np.eye(n, k=1) + np.eye(n, k=-1))
    HX = H[np.ix_(X, X)]
    w = np.exp(np.maximum(0, X - (nc - 1)).astype(float))
    M = r.uniform(-1, 1, (len(X), len(X)))
    M = 0.5 * (M + M.T) / np.outer(w, w)
    sh = X >= nc
    return HX, M, w, sh, X, S


def vec_op(A, w, a, s1):
    """norm of Y -> g, (-a + s1 A) g = Y, w-weighted sup norms on both sides"""
    G = np.linalg.inv(-a * np.eye(len(w)) + s1 * A)
    return (w[:, None] * np.abs(G) / w[None, :]).sum(1).max(), G


def mat_op(A, w, a, s1, s2, n):
    I = np.eye(n)
    L = -a * np.eye(n * n) + s1 * np.kron(A, I) + s2 * np.kron(I, A)
    G = np.linalg.inv(L)
    W = np.outer(w, w).ravel()
    T = W[:, None] * np.abs(G) / W[None, :]
    return T.sum(1).max(), G


print("nc ell   gam      vec*gam   vec*gam^2 |  mat*gam   mat*gam^2  mat*gam^3 | boundary row of F: max_y w_y|B_{R,y}| e^{ell} gam^3 | min divisors (core-core, core-shell, shell-shell)")
for nc, ell, seed in ((8, 6, 1), (8, 6, 2), (6, 8, 3)):
    HX, M, w, sh, X, S = setup(nc, ell, 0.02, seed)
    A = HX + M
    n = len(X)
    mu = np.linalg.eigvalsh(A)
    Es = np.linalg.eigvalsh(HX[np.ix_(sh, sh)])
    for gam in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        # vectors: tune a so that |a - mu_c| = gam and shift the shell potential so that |a - E_nu| = gam as well
        best = (0,)
        for s1 in (1, -1):
            for c in range(n):
                a = s1 * mu[c] + gam
                dv = np.concatenate([np.abs(-a + s1 * mu), np.abs(-a + s1 * Es)]).min()
                if dv < gam * 0.99:
                    continue
                v, _ = vec_op(A, w, a, s1)
                best = max(best, (v,))
        # make a resonance between core and shell: shift V in the shell by a constant so that one E_nu equals one mu_c up to 2 gam
        HX2 = HX.copy()
        cidx = np.argmax((np.linalg.eigh(A)[1][:3] ** 2).sum(0))      # an eigenvalue living in the core
        for _ in range(40):
            A2 = HX2 + M
            m2, U2 = np.linalg.eigh(A2)
            cidx = np.argmax((U2[:3] ** 2).sum(0))
            E2 = np.linalg.eigvalsh(HX2[np.ix_(sh, sh)])
            k0 = np.argmin(np.abs(E2 - m2[cidx]))
            shift = m2[cidx] - E2[k0]
            HX2[sh, sh] += shift
            if abs(shift) < 1e-14:
                break
        A2 = HX2 + M
        m2, E2 = np.linalg.eigvalsh(A2), np.linalg.eigvalsh(HX2[np.ix_(sh, sh)])
        vec = 0
        for s1 in (1, -1):
            for t in (-1, 1):
                a = s1 * m2[cidx] + t * gam
                dv = np.concatenate([np.abs(-a + s1 * m2), np.abs(-a + s1 * E2)]).min()
                # rescale to the true smallest divisor
                v, _ = vec_op(A2, w, a, s1)
                vec = max(vec, v * dv ** 2 / 1.0)
        vec1 = max(best[0] * gam, 0)
        mat, bnd, dd = 0, 0, None
        nu_all = np.concatenate([m2, E2])
        for s1, s2 in ((1, 1), (1, -1), (-1, -1)):
            for (p, q_) in ((cidx, cidx), (cidx, (cidx + 1) % n), (cidx, n - 1)):
                a = s1 * m2[p] + s2 * m2[q_] + gam
                D = np.abs(-a + s1 * nu_all[:, None] + s2 * nu_all[None, :])
                dv = D.min()
                v, G = mat_op(A2, w, a, s1, s2, n)
                val = v * dv ** 3
                if val > mat:
                    mat, matraw, dmin = val, v, dv
                    dd = (D[:n, :n].min(), D[:n, n:].min(), D[n:, n:].min())
                # boundary row: x = last site; Y worst
                row = np.abs(G.reshape(n, n, n * n)[-1]) / np.outer(w, w).ravel()[None, :]
                bnd = max(bnd, (w[:, None] * row).sum(1).max() * np.exp(ell) * dv ** 3)
        print(f"{nc:2d} {ell:2d}  {gam:.0e}   {vec1:9.3g} {vec:9.3g} | {matraw*dmin:9.3g} {matraw*dmin**2:9.3g} {mat:9.3g} | {bnd:9.3g} | {dd[0]:.1e} {dd[1]:.1e} {dd[2]:.1e}")
print("bounded columns: vec*gam^2, mat*gam^3 and the boundary column must not grow when gam -> 0")

# (3) Lipschitz: a pair of equations with A' = A + dM, a' = a + da: dB computed directly against Q^C gam^-6 (|da| + |dM|_w)
print("\nLipschitz constants: ||B(A',a')-B(A,a)||_w gam^6 / (|da|+||dM||_w), worst Y replaced by 200 random sign matrices")
HX, M, w, sh, X, S = setup(8, 6, 0.02, 1)
n = len(X)
W = np.outer(w, w)
for gam in (1e-2, 1e-3, 1e-4, 1e-5):
    wm = 0
    for trial in range(200):
        dM = rng.uniform(-1, 1, (n, n)); dM = (dM + dM.T) / 2 / W * gam * 1e-2
        A, Ap = HX + M, HX + M + dM
        m, U = np.linalg.eigh(A); mp_, Up = np.linalg.eigh(Ap)
        p, q_ = rng.integers(0, n, 2)
        a = m[p] - m[q_] + gam
        da = rng.uniform(-1, 1) * gam * 1e-2
        Y = np.sign(rng.uniform(-1, 1, (n, n))) / W
        E = np.linalg.eigvalsh(HX[np.ix_(sh, sh)])
        nu = np.concatenate([m, E]); dv = np.abs(-a + nu[:, None] - nu[None, :]).min()
        nu = np.concatenate([mp_, E]); dv = min(dv, np.abs(-a - da + nu[:, None] - nu[None, :]).min())
        B = U @ ((U.T @ Y @ U) / (-a + m[:, None] - m[None, :])) @ U.T
        Bp = Up @ ((Up.T @ Y @ Up) / (-a - da + mp_[:, None] - mp_[None, :])) @ Up.T
        wm = max(wm, (W * np.abs(B - Bp)).max() * dv ** 6 / (abs(da) + (W * np.abs(dM)).max()))
    print(f"  gam {gam:.0e}: {wm:.3g}")
