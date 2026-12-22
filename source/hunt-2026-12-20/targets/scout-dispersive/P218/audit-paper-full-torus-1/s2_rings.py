"""Rings, boundary modes, shell modes: structure test for Sections 2, 5.3, 7.1, 9 of v02.tex (own script).

Small radii, so the exponentials are only "small", not negligible.  Checked:
 (1) |S_m|+|O_m| = |Lambda_m| and orthonormality (eq. basis)
 (2) Lemma 4(d): residual of the shell modes in H_{hat B_m}; Step 1 of Prop. eigen
 (3) Prop. eigen: bijection between S_m and eigenvectors of H_{Lambda_M}, sizes of |phi_n - psi_n|
 (4) (g): number of shell modes, position of the maximum points (nearshell)
 (5) Lemma 5(b): active a -> injective c(a)
 (6) Prop. four(a): C_{nn'} of the rotated quartic form minus A  versus 2 lambda (1-delta/2) T_{nn'}
 (7) identity (7.x): sum_n c_n T_{n n0} = sum_x psi_{n0}(x)^2 K_x, and the alternative of Prop. twist
"""
import numpy as np
import itertools, sys

rng = np.random.default_rng(20261222)


def sites(d, R):
    g = np.arange(-R, R + 1)
    return np.array(list(itertools.product(g, repeat=d)))


def build(d, Rs, ells, eps, nu):
    M = len(Rs) - 1
    X = sites(d, Rs[-1])
    ninf = np.abs(X).max(1)
    idx = {tuple(x): i for i, x in enumerate(X)}
    N = len(X)
    H = np.zeros((N, N))
    V = rng.uniform(-1, 1, N)
    H[np.arange(N), np.arange(N)] = V
    for i, x in enumerate(X):
        for k in range(d):
            y = x.copy(); y[k] += 1
            j = idx.get(tuple(y))
            if j is not None:
                H[i, j] = H[j, i] = eps
    ring = np.zeros(N, int)
    for m in range(1, M + 1):
        lo = Rs[m - 1] if m > 1 else -1
        ring[(ninf > lo) & (ninf <= Rs[m])] = m
    # eigenvectors of the rings
    lab, psi, E, xn = [], [], [], []
    for m in range(1, M + 1):
        I = np.where(ring == m)[0]
        e, U = np.linalg.eigh(H[np.ix_(I, I)])
        for k in range(len(I)):
            v = np.zeros(N); v[I] = U[:, k]
            lab.append(("N", m, k)); psi.append(v); E.append(e[k]); xn.append(X[np.argmax(np.abs(v))])
    xn = np.array(xn); psi = np.array(psi).T; E = np.array(E)
    mm = np.array([l[1] for l in lab])
    # l1-distances: to the complement of Lambda_m  = R_m+1-|x|_inf ; to Lambda_{m-1}: sum (|x_i|-R)^+
    def dplus(x, m): return Rs[m] + 1 - np.abs(x).max(-1)
    def dminus(x, m): return np.maximum(np.abs(x) - Rs[m - 1], 0).sum(-1)
    O, Iin = {0: np.array([], int)}, {1: np.array([], int)}
    for m in range(1, M + 1):
        sel = np.where(mm == m)[0]
        O[m] = sel[dplus(xn[sel], m) <= ells[m]]
        if m > 1:
            Iin[m] = sel[dminus(xn[sel], m) <= ells[m]]
        assert not set(O[m]) & set(Iin[m])
    S, info = [], []
    for m in range(1, M + 1):
        Y = np.concatenate([O[m - 1], Iin[m]]).astype(int)
        if m > 1:
            B0 = psi[:, Y].T @ H @ psi[:, Y]
            mu, eta = np.linalg.eigh(B0)
            for c in range(len(Y)):
                S.append(psi[:, Y] @ eta[:, c]); info.append((m, "shell", mu[c]))
        sel = np.where(mm == m)[0]
        for n in sel:
            if n not in O[m] and n not in Iin[m]:
                S.append(psi[:, n]); info.append((m, "bulk", E[n]))
    return dict(X=X, H=H, V=V, ring=ring, ninf=ninf, psi=psi, E=E, xn=xn, mm=mm, O=O, I=Iin,
                S=np.array(S).T, info=info, Rs=Rs, ells=ells, dplus=dplus, N=N, M=M)


def test(d, Rs, ells, eps, nu):
    D = build(d, Rs, ells, eps, nu)
    H, S, info, N, M = D["H"], D["S"], D["info"], D["N"], D["M"]
    psiO = D["psi"][:, D["O"][M]]
    B = np.concatenate([S, psiO], 1)
    print(f"\n== d={d}, R={Rs[1:]}, ell={ells[1:]}, eps={eps}, nu={nu}, |Lambda|={N}")
    print(f"(1) |S|+|O_M| = {S.shape[1]}+{psiO.shape[1]} = {B.shape[1]}, |Lambda_M| = {N}, orthonormality error {np.abs(B.T@B-np.eye(B.shape[1])).max():.1e}")
    # (2)
    for m in range(2, M + 1):
        hatB = (D["ring"] == m) | (D["ring"] == m - 1)
        r1 = [np.linalg.norm(((H @ S[:, i]) - info[i][2] * S[:, i])[hatB]) for i in range(S.shape[1]) if info[i][:2] == (m, "shell")]
        r2 = [np.linalg.norm((H @ S[:, i]) - info[i][2] * S[:, i]) for i in range(S.shape[1]) if info[i][:2] == (m, "shell")]
        r3 = [np.linalg.norm((H @ S[:, i]) - info[i][2] * S[:, i]) for i in range(S.shape[1]) if info[i][:2] == (m, "bulk")]
        print(f"(2) m={m}: shell residual in hatB max {max(r1):.1e}, on Lambda {max(r2):.1e}; bulk residual {max(r3):.1e};  exp(-2 nu ell_{m-1})={np.exp(-2*nu*ells[m-1]):.1e}")
    # (3) eigenvectors of H on Lambda_M; S_{M-1} and bulk/shell of M except those coupled to the outside
    e, U = np.linalg.eigh(H)
    ov = np.abs(U.T @ B)
    best = ov.argmax(0)
    dist = np.sqrt(np.maximum(2 - 2 * ov.max(0), 0))
    nS = S.shape[1]
    print(f"(3) eigenvectors matched injectively: {len(set(best)) == B.shape[1]}; |phi_n-psi_n| over S: max {dist[:nS].max():.1e}, median {np.median(dist[:nS]):.1e}; |mu_n-E_n| max {np.abs(e[best[:nS]]-np.array([i[2] for i in info])).max():.1e}")
    # (4)
    for m in range(2, M + 1):
        sh = [i for i in range(nS) if info[i][:2] == (m, "shell")]
        Smm = [i for i in range(nS) if info[i][0] <= m]
        allsh = [i for i in Smm if info[i][1] == "shell"]
        mx = np.array([D["ninf"][np.argmax(np.abs(U[:, best[i]]))] for i in sh])
        lo, hi = Rs[m - 1] - 3 * ells[m - 1], Rs[m - 1] + 3 * ells[m]
        print(f"(4) m={m}: shell modes {len(sh)}; maximum points |x|_inf in [{mx.min()},{mx.max()}], claim ({lo:.0f},{hi:.0f}): {bool((mx>lo).all() and (mx<hi).all())}; share of shell modes in S_m: {len(allsh)/len(Smm):.3f}, ell_m/R_m={ells[m]/Rs[m]:.3f}")
    # (5),(6): block at the boundary Lambda_1|B_2
    lam = 1.0
    psi, O, Iin = D["psi"], D["O"], D["I"]
    for m in range(1, M):
        Y = np.concatenate([O[m], Iin[m + 1]]).astype(int)
        if len(Y) > 46:
            Y = None
        if Y is None:
            print(f"(6) block {m}|{m+1} too large, skipped"); continue
        nO = len(O[m])
        P = psi[:, Y]
        b = np.zeros(len(Y)); b[:nO] = 1e-6 * rng.uniform(-1, 1, nO)
        B0 = P.T @ H @ P
        mu, eta = np.linalg.eigh(B0 + np.diag(b)); mu0, eta0 = np.linalg.eigh(B0)
        h = nu * np.maximum(ells[m] - D["dplus"](D["xn"][Y[:nO]], m), 0)
        active = h < 0.5 * nu * ells[m]
        ca, second = [], 0
        for a in np.where(active)[0]:
            s = np.sort(np.abs(eta[a]))[::-1]
            ca.append(int(np.argmax(np.abs(eta[a])))); second = max(second, s[1])
        inB = D["ring"] == m; inB1 = D["ring"] == m + 1
        PO = P[:, :nO]
        W1 = np.einsum('xa,xb,xc,xd->abcd', *(4 * [PO[inB]]), optimize=True) * lam / 2
        idx = np.arange(nO)
        a_, b_, c_, d_ = np.meshgrid(idx, idx, idx, idx, indexing='ij')
        same = ((a_ == c_) & (b_ == d_)) | ((a_ == d_) & (b_ == c_))
        act = active[a_] & active[b_] & active[c_] & active[d_]
        A = W1 * (act & ~same)
        W = np.zeros((len(Y),) * 4)
        W[:nO, :nO, :nO, :nO] = W1 - A
        Wn = W.copy(); Wn[:nO, :nO, :nO, :nO] = W1 * same  # only the averages carried (wrong procedure)
        P2 = P[inB1]
        W2 = np.einsum('xa,xb,xc,xd->abcd', *(4 * [P2]), optimize=True) * lam / 2

        def Cmat(W):
            Wr = np.einsum('abcd,ai,bj,ci,dj->ij', W, eta, eta, eta, eta, optimize=True)
            C = 4 * Wr; C[np.diag_indices(len(Y))] = 2 * np.diag(Wr)
            return C
        C = Cmat(W + W2); Cn = Cmat(Wn + W2)
        Psh = P @ eta0
        T = (Psh**2).T @ (Psh**2)
        claim = 2 * lam * (T - 0.5 * np.diag(np.diag(T)))
        print(f"(5) block {m}|{m+1}: |Y|={len(Y)}, boundary modes {nO}, active {active.sum()}, c(a) injective: {len(set(ca))==len(ca)}, second largest |eta_c(a)| = {second:.1e} (e^-nu ell = {np.exp(-nu*ells[m]):.1e})")
        print(f"(6)  max |C - 2lam(1-d/2)T| = {np.abs(C-claim).max():.1e} with the complete form minus A;  {np.abs(Cn-claim).max():.1e} if only the averages were carried")
    # (7)
    q2 = B**2
    worst = 1
    for _ in range(300):
        c = np.zeros(B.shape[1])
        n0 = rng.integers(nS)
        nn = rng.choice(nS, 5)
        c[nn] = rng.integers(-2, 3, 5); c[n0] = 2
        K = q2 @ c
        T = q2.T @ q2[:, n0]
        worst = min(worst, 1e-9 - abs(c @ T - q2[:, n0] @ K))
        ks = np.abs(c).max()
        supp = np.where(q2[:, n0] > 0)[0]
        if np.abs(K[supp]).max() < ks / (4 * len(supp)):
            assert abs(2 * c @ T - c[n0] * T[n0]) >= 0.48 * ks / len(supp)
    print("(7) identity and alternative: ok", worst > 0)


test(1, [0, 60, 240, 720], [0, 8, 14, 22], 0.03, 0.7)
test(1, [0, 60, 240, 720], [0, 8, 14, 22], 0.10, 0.5)
test(2, [0, 6, 14, 24], [0, 1.6, 2.6, 4.0], 0.01, 0.9)
