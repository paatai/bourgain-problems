"""Section 10 on real rings (uses build() of s2_rings.py), own script.

(A) p = 2: C_{n n0} of Prop. nfp(e) for one boundary block: complete sextic form of the old modes minus the terms A_2
    (non-averaged, active variables only), rotated to the shell modes, plus K_new, against lam (p+1-p delta) T^(2).
    Control: the same with only the averages of the old modes carried (would be the wrong procedure).
(B) third estimate of Lemma modesp(b): sum_a eta_c^0(a)^2 T^(p)_{a n0} against T^(p)_{n n0}
(C) K_new, (sizesp): exact maximum over ALL monomials of degree 2i of
    log prod |psi_{n_j}(x)| + spread + weight exponent; must be O(log), not proportional to nu ell.
"""
import io, contextlib, itertools, math
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import s2_rings as S2


def block(D, m, nu, lam, p_list, tag):
    psi, O, Iin, H = D["psi"], D["O"], D["I"], D["H"]
    ells = D["ells"]
    Y = np.concatenate([O[m], Iin[m + 1]]).astype(int)
    nO = len(O[m])
    P = psi[:, Y]
    b = np.zeros(len(Y)); b[:nO] = 1e-6 * S2.rng.uniform(-1, 1, nO)
    B0 = P.T @ H @ P
    mu0, eta0 = np.linalg.eigh(B0)
    mu, eta = np.linalg.eigh(B0 + np.diag(b))
    eta *= np.sign((eta * eta0).sum(0))
    h = nu * np.maximum(ells[m] - D["dplus"](D["xn"][Y[:nO]], m), 0)
    act = h < 0.5 * nu * ells[m]
    inB, inB1 = D["ring"] == m, D["ring"] == m + 1
    Psh = P @ eta0
    # (B): n0 in S^(m): bulk modes of ring m that are neither in O nor in I, and shell modes of the inner boundary
    sel = [n for n in np.where(D["mm"] == m)[0] if n not in set(O[m]) and n not in set(Iin.get(m, []))]
    for p in p_list:
        T1 = (P[:, :nO] ** 2).T @ (psi[:, sel] ** (2 * p))
        T2 = (Psh ** 2).T @ (psi[:, sel] ** (2 * p))
        T1w = (P[:, :nO][inB] ** 2).T @ (psi[inB][:, sel] ** (2 * p))
        err = np.abs((eta0[:nO] ** 2).T @ T1w - T2).max()
        print(f"  (B) p={p}: max |sum eta^2 T_a - T_n| = {err:.1e}, max T_(n n0) = {T2.max():.1e}")
    # (A)
    p = 2
    trip = list(itertools.combinations_with_replacement(range(nO), p + 1))
    PO = P[:, :nO][inB]
    Cx = np.zeros((inB.sum(), len(trip)))
    isact = np.zeros(len(trip), bool)
    for i, a in enumerate(trip):
        mult = math.factorial(p + 1)
        for v in set(a): mult //= math.factorial(a.count(v))
        Cx[:, i] = mult * PO[:, a[0]] * PO[:, a[1]] * PO[:, a[2]]
        isact[i] = act[list(a)].all()
    M = Cx.T @ Cx * lam / (p + 1)
    off = ~np.eye(len(trip), dtype=bool)
    Mc = M.copy(); Mc[np.ix_(isact, isact)] *= ~off[np.ix_(isact, isact)]       # minus A_2
    Ma = M * ~off                                                              # only the averages
    a1, a2, a3 = np.array(trip).T
    nY = len(Y)
    # coefficient of q_n q_{n0}^2 in z_{a1} z_{a2} z_{a3}
    e = eta[:nO]
    def w(n):      # returns matrix trip x n0
        x1, x2, x3 = e[a1], e[a2], e[a3]
        W = x1[:, [n]] * x2 * x3 + x1 * x2[:, [n]] * x3 + x1 * x2 * x3[:, [n]]
        W[:, n] = x1[:, n] * x2[:, n] * x3[:, n]
        return W
    psib = P @ eta
    def coef(M):
        C = np.zeros((nY, nY))
        for n in range(nY):
            W = w(n)
            C[n] = ((M @ W) * W).sum(0)
            C[n, n] *= p + 1        # derivative of I^{p+1}
        new = lam * (p + 1) * (psib[inB1] ** 2).T @ (psib[inB1] ** (2 * p))
        new[np.diag_indices(nY)] = lam * (psib[inB1] ** (2 * p + 2)).sum(0)
        return C + new
    T = (Psh ** 2).T @ (Psh ** (2 * p))
    claim = lam * (p + 1) * T; claim[np.diag_indices(nY)] = lam * np.diag(T)
    C, Cw = coef(Mc), coef(Ma)
    print(f"  (A) p=2, {tag}: |Y|={nY}, old modes {nO}, active {act.sum()}: max |C - lam(p+1-p d)T| = {np.abs(C-claim).max():.1e};"
          f" with only the averages carried {np.abs(Cw-claim).max():.1e};  e^-nu ell = {np.exp(-nu*ells[m]):.1e}")


def knew(D, m, nu, degs):
    """stage with new ring m (= m+1 of the text): W = O_m (weights), bulk and shell modes (h = 0)"""
    psi, O, Iin, H, ells = D["psi"], D["O"], D["I"], D["H"], D["ells"]
    mm = D["mm"]
    old = np.concatenate([O[m - 1], Iin[m]]).astype(int)
    B0 = psi[:, old].T @ H @ psi[:, old]
    _, eta = np.linalg.eigh(B0)
    shell = psi[:, old] @ eta
    ring = [n for n in np.where(mm == m)[0] if n not in set(Iin[m])]
    Q = np.concatenate([shell, psi[:, ring]], 1)
    h = np.zeros(Q.shape[1])
    h[len(old):] = nu * np.maximum(ells[m] - D["dplus"](D["xn"][ring], m), 0) * np.isin(ring, O[m])
    X = np.where(D["ring"] == m)[0]
    # the variables q_n^b with |psi^b_n(x)|: decay estimate used in the text is e^{-4 nu |x-x_n|}
    L = np.log(np.abs(Q[X]) + 1e-300)
    res = {}
    for deg in degs:
        for g in (2, 1, 0):          # number of derivatives in z, zbar taken (weights in the denominator)
            # total = sum L + (h_A - h_B) + sum_{der} h - sum_{others} h   (g=0: no weight factor)
            up = L + h; lo = L - h if g else L
            best = np.full(len(X), -np.inf)
            nd, no = g, deg - g
            mxu, mxl = up.max(1), lo.max(1)
            # A in der or others; B in der or others; A != B (A = B gives spread >= 0 contribution 0)
            uA, lA = (up + h).max(1), (lo + h).max(1)
            uB, lB = (up - h).max(1), (lo - h).max(1)
            cand = [nd * mxu + no * mxl]
            if nd >= 1 and no >= 1:
                cand.append(uA + lB + (nd - 1) * mxu + (no - 1) * mxl)
                cand.append(uB + lA + (nd - 1) * mxu + (no - 1) * mxl)
            if nd >= 2: cand.append(uA + uB + (nd - 2) * mxu + no * mxl)
            if no >= 2: cand.append(lA + lB + nd * mxu + (no - 2) * mxl)
            res[deg, g] = float(np.max(cand))
    dist = np.abs(D["X"][X][:, None, :] - D["xn"][ring][None, :, :]).sum(-1)
    A = np.abs(psi[np.ix_(X, ring)])
    pref = float((np.log(A + 1e-300) + 4 * nu * dist)[A > 1e-9].max())   # log of the factor R^C in |psi_n(x)| <= R^C e^{-4 nu |x-x_n|}; entries below 1e-9 (rounding, small gaps) are left out
    assert all(v <= k[0] * max(pref, 0) + 1e-9 for k, v in res.items())
    print(f"  (C) ring {m}: nu ell = {nu*ells[m]:.1f}, log of the localization constant {pref:.2f}; max over all monomials of log|coef|+spread+weight: "
          + ", ".join(f"deg {k[0]}/{k[1]} der: {v:.2f}" for k, v in res.items()))


# nu is chosen so that 4 nu is below the mean decay rate log(1/eps)-1 of the one-dimensional modes; the third line violates this on purpose
for args in [(1, [0, 60, 240, 720], [0, 8, 14, 22], 0.03, 0.5), (1, [0, 60, 240, 720], [0, 8, 14, 22], 0.10, 0.25),
             (1, [0, 60, 240, 720], [0, 8, 14, 22], 0.10, 0.45), (1, [0, 60, 240, 720], [0, 10, 24, 50], 0.02, 0.6)]:
    D = S2.build(*args)
    d, Rs, ells, eps, nu = args
    print(f"== d={d}, R={Rs[1:]}, ell={ells[1:]}, eps={eps}, nu={nu}")
    block(D, 1, nu, 1.0, (1, 2, 3), "block 1|2")
    for m in (2, 3):
        knew(D, m, nu, (4, 6))
D = S2.build(2, [0, 6, 14, 24], [0, 1.6, 2.6, 4.0], 0.01, 0.7)
print("== d=2, R=[6, 14, 24], ell=[1.6, 2.6, 4.0], eps=0.01, nu=0.7")
for m in (2, 3):
    knew(D, m, 0.7, (4, 6))
