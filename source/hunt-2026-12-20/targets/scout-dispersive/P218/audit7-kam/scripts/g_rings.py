#!/usr/bin/env python3
"""AUDIT7-KAM, script g: the linear objects of Section 12 on true rings (d = 1 and d = 2): modes W_m, S^(m), shell modes, active/inactive modes.
(1) (psi_n), n in S u out_M, is an orthonormal basis of l^2(Lam_M); supports; residuals (H-E_n)psi_n.
(2) Lemma 28(b): |eta_c(a)| for active a and c != c(a); c(a) injective.  (c): T_{la} for inactive a, and sum_a eta_c(a)^2 T_{la} = T_{ln}.  (d): weighted sums.
(3) Prop. 30(e): coefficients of I_n I_n' from {quartic form of (E_m)(c) without the set A} + {quartic form of the ring m+1} after the rotation, with random D.
(4) Lemma 35: bijection of S with the eigenfunctions of H (large box), distances.
(5) Prop. 33: the smallest value of max(4|Bh_q| max_x|D_x|/kap, |bracket| |Bh_q|/(0.487 kap)) over ALL real vectors (k,j), by a linear program (must be >= 1)."""
import itertools
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(5)
def sites(d, r): return np.array(list(itertools.product(range(-r, r + 1), repeat=d)))
def model(d, eps, L, A, M, gam, V=None):
    R = [0] + [A ** m * L for m in range(1, M + 1)]; X = sites(d, R[M]); nr = np.abs(X).max(1); V = rng.uniform(-1, 1, len(X)) if V is None else V
    D = np.abs(X[:, None, :] - X[None, :, :]).sum(2) if d > 1 else np.abs(X - X.T)
    H = np.diag(V) + eps * (D == 1); ell = [0] + [R[m] ** gam for m in range(1, M + 1)]
    B = [None] + [np.where((nr <= R[m]) & (nr > (R[m - 1] if m > 1 else -1)))[0] for m in range(1, M + 1)]
    ring = [None]
    for m in range(1, M + 1):
        w, Q = np.linalg.eigh(H[np.ix_(B[m], B[m])]); P = np.zeros((len(X), len(w))); P[B[m]] = Q; c = np.abs(P).argmax(0)
        dp = R[m] + 1 - nr[c]; dm = nr[c] - (R[m - 1] if m > 1 else -10 ** 9); ring.append(dict(E=w, P=P, dp=dp, dm=dm, out=np.where(dp <= ell[m])[0], inn=np.where((dm <= ell[m]) & (dp > ell[m]))[0] if m > 1 else np.array([], int)))
    return dict(X=X, nr=nr, H=H, R=R, ell=ell, B=B, ring=ring, D=D)
def modes(G, Dvec=None):
    """list of W_m: (E, psi, h, isout, label a of out)"""
    W = [None]
    for m in range(1, len(G["ring"])):
        r = G["ring"][m]; E, P, h, io = [], [], [], []
        if m > 1:
            p = G["ring"][m - 1]; a, b = p["out"], r["inn"]; Pa = np.concatenate([p["P"][:, a], r["P"][:, b]], 1); Hc = G["H"] - np.diag(np.diag(G["H"]))
            BB = np.diag(np.concatenate([p["E"][a], r["E"][b]])); C = p["P"][:, a].T @ Hc @ r["P"][:, b]; BB[:len(a), len(a):] = C; BB[len(a):, :len(a)] = C.T
            if Dvec is not None: BB[np.arange(len(a)), np.arange(len(a))] += Dvec[m - 1]
            mu, eta = np.linalg.eigh(BB); E += list(mu); P.append(Pa @ eta); h += [0] * len(mu); io += [False] * len(mu); r["eta"] = eta
        keep = np.setdiff1d(np.arange(len(r["E"])), r["inn"]); E += list(r["E"][keep]); P.append(r["P"][:, keep]); h += list(np.maximum(G["ell"][m] - r["dp"][keep], 0)); io += [q in set(r["out"]) for q in keep]
        W.append(dict(E=np.array(E), P=np.concatenate(P, 1), h=np.array(h, float), out=np.array(io), ny=len(mu) if m > 1 else 0))
    return W
for d, eps, L, A, M, gam in ((1, 0.05, 12, 3, 3, 0.62), (1, 0.4, 12, 3, 3, 0.7), (2, 0.02, 2, 2, 3, 0.45), (2, 0.1, 2, 2, 3, 0.5)):
    G = model(d, eps, L, A, M, gam); W = modes(G); Dv = [None] + [rng.uniform(-1, 1, len(G["ring"][m]["out"])) * 1e-6 for m in range(1, M)] + [None]
    S = np.concatenate([W[m]["P"][:, ~W[m]["out"]] for m in range(1, M + 1)] + [W[M]["P"][:, W[M]["out"]]], 1); ES = np.concatenate([W[m]["E"][~W[m]["out"]] for m in range(1, M + 1)] + [W[M]["E"][W[M]["out"]]])
    q = np.concatenate([[m] * int((~W[m]["out"]).sum()) for m in range(1, M + 1)] + [[M + 1] * int(W[M]["out"].sum())]).astype(int); res = np.linalg.norm(G["H"] @ S - S * ES, axis=0)
    print(f"d={d}, eps={eps}, R={G['R'][1:]}, ell={[round(float(v),1) for v in G['ell'][1:]]}: |S^(m)| = {[int((q==m).sum()) for m in range(1,M+1)]}, shell modes {[W[m]['ny'] for m in range(1,M+1)]}, left out_M {int((q==M+1).sum())}, sites {len(S)}")
    print("  (1) |S S^T-1| = %.1e; support in Bh_q: %s; max residual per stage: %s" % (np.abs(S @ S.T - np.eye(len(S))).max(), all(np.abs(S[(G['nr'] <= G['R'][max(q[i] - 2, 0)]) & (q[i] > 2) | (G['nr'] > G['R'][min(q[i], M)]), i]).max(initial=0) < 1e-13 for i in range(len(q))), ["%.1e" % res[q == m].max() for m in range(1, M + 1)]))
    for m in range(1, M):                                             # Lemma 28 for the block 𝒴_{m+1}
        W2 = modes(G, Dv); r = G["ring"][m]; eta = G["ring"][m + 1]["eta"]; a = r["out"]; act = G["ell"][m] - r["dp"][a] < G["ell"][m] / 2; e = np.abs(eta[:len(a)]); cc = e.argmax(1); rest = np.array([np.delete(e[i], cc[i]).max() for i in range(len(a))])
        SS = np.concatenate([W2[i]["P"][:, ~W2[i]["out"]] for i in range(1, m + 1)], 1); Ta = (SS ** 2).T @ (r["P"][:, a] ** 2); Tn = (SS ** 2).T @ (W[m + 1]["P"][:, :W[m + 1]["ny"]] ** 2)
        print(f"  (2) block {m+1}: {act.sum()} active, {(~act).sum()} inactive modes in out_{m}; active a: max over c != c(a) |eta_c(a)| = {rest[act].max(initial=0):.1e}, c(a) injective: {len(set(cc[act]))==act.sum()}; inactive a: max T_la = {Ta[:, ~act].max(initial=0):.1e} (active: {Ta[:, act].max(initial=0):.1e}), largest mixing of an inactive a: {rest[~act].max(initial=0):.2f}; max|sum_a eta_c(a)^2 T_la-T_ln| = {np.abs(Ta @ e**2-Tn).max():.1e}")
        w = W2[m + 1]; hx = np.maximum(G["ell"][m + 1] - (G["R"][m + 1] + 1 - G["nr"]), 0); x = G["B"][m + 1]
        print("      (d) max w(n)^(3/2)|psi_n(x)|e^(-3h(x)/2) = %.1e, max w(n)^(-3/2)|psi_n(x)|e^(3h(x)/2) = %.1e" % ((np.exp(1.5 * w["h"]) * np.abs(w["P"][x]) * np.exp(-1.5 * hx[x])[:, None]).max(), (np.exp(-1.5 * w["h"]) * np.abs(w["P"][x]) * np.exp(1.5 * hx[x])[:, None]).max()))
        # (3) quartic forms: z_a = sum_c eta_c(a) q_c; monomials in I_n I_n' of (lam/2) sum_{B_m}|sum psi_a z_a|^4 - A + (lam/2) sum_{B_{m+1}}|sum psi_n^D q_n|^4
        n1, ny = len(a), W2[m + 1]["ny"]; psiD = W2[m + 1]["P"][:, :ny]; Pa = r["P"][:, a]; Bm, Bn = G["B"][m], G["B"][m + 1]
        F = lambda P: 0.5 * np.einsum("xa,xb,xc,xd->abcd", P, P, P, P, optimize=True)                  # coefficients of z_a z_b conj(z_c z_d)
        if ny <= 60:
            Q = F(Pa[Bm]); idx = np.array(np.meshgrid(*[np.arange(n1)] * 4, indexing="ij")); srt = lambda i, j: (np.minimum(i, j), np.maximum(i, j)); u, v = srt(idx[0], idx[1]), srt(idx[2], idx[3])
            isA = act[idx].all(0) & ~((u[0] == v[0]) & (u[1] == v[1])); removed = Q[isA]; Q[isA] = 0; et = eta[:n1]
            Qq = np.einsum("abcd,ai,bj,ck,dl->ijkl", Q, et, et, et, et, optimize=True) + F(psiD[Bn]); C = np.zeros((ny, ny))
            for i in range(ny):
                for j in range(ny): C[i, j] = 2 * Qq[i, i, i, i] if i == j else Qq[i, j, i, j] + Qq[i, j, j, i] + Qq[j, i, i, j] + Qq[j, i, j, i]
            T = (psiD ** 2).T @ psiD ** 2; print(f"  (3) block {m+1}: max|C_nn'-lam(2T-delta T)_nn'| = {np.abs(C-(2*T-np.diag(np.diag(T)))).max():.1e}; set A: {int(isA.sum())} index tuples, largest coefficient {np.abs(removed).max(initial=0):.1e}; T^D-T: {np.abs(T-(W[m+1]['P'][:, :ny]**2).T@W[m+1]['P'][:, :ny]**2).max():.1e}")
    # (4) comparison with the eigenfunctions of H on a larger box
    if d == 1:
        ext = 60; Xb = np.arange(-G["R"][M] - ext, G["R"][M] + ext + 1); Vb = rng.uniform(-1, 1, len(Xb)); Vb[ext:-ext] = np.diag(G["H"]); Hb = np.diag(Vb) + eps * (np.eye(len(Xb), k=1) + np.eye(len(Xb), k=-1)); w, Phi = np.linalg.eigh(Hb); ov = np.abs(Phi[ext:-ext].T @ S)
        j = ov.argmax(0); dist = np.sqrt(np.maximum(2 - 2 * ov.max(0), 0)); g = q <= M; cen = np.abs(np.abs(Phi).argmax(0) - ext - G["R"][M]); need = np.where(cen <= G["R"][M] - 2 * G["ell"][M])[0]
        print(f"  (4) S -> eigenfunctions of H: injective {len(set(j[g]))==g.sum()}; every eigenfunction with centre at distance > 2 ell_M from the boundary is reached: {set(need) <= set(j[g])}; max distance per stage: {['%.1e' % dist[q==m].max() for m in range(1,M+1)]}")
    # (5) dichotomy: linear program over real vectors c, c_{n0} = 1, |c_n| <= 1 (n in S_m), |c_n| <= 2602 (n in W_{m+1})
    P2 = S ** 2; T = P2.T @ P2; val = []
    for t in range(12 if d == 1 else 3):
        n0 = int(rng.choice(np.where((q <= M - 1) & ((np.arange(len(q)) % 2 == t % 2)))[0])); m = int(rng.integers(q[n0], M)); use = np.where(q <= m + 1)[0]; k0 = int(np.where(use == n0)[0][0]); qq = q[n0]
        Bh = np.where((G["nr"] <= G["R"][qq]) & (G["nr"] > (G["R"][qq - 2] if qq > 2 else -1)))[0]; b = len(Bh); D_ = P2[np.ix_(Bh, use)] * 4 * b; br = 2 * T[n0, use]; br[k0] -= T[n0, n0]; br = br * b / 0.487
        A_ = np.concatenate([D_, -D_, br[None], -br[None]]); A_ = np.concatenate([A_, -np.ones((len(A_), 1))], 1); bd = [(-1, 1) if q[u] <= m else (-2602, 2602) for u in use]; bd[k0] = (1, 1)
        val.append(linprog(np.r_[np.zeros(len(use)), 1], A_ub=A_, b_ub=np.zeros(len(A_)), bounds=bd + [(0, None)], method="highs").fun)
    print("  (5) dichotomy, worst case over all real (k,j) (linear program), for some n_0 (shell modes too): max of the two normalized twists >=", np.round(val, 2), " (>= 1.01 is what the proof gives)")
