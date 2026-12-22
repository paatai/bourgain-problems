#!/usr/bin/env python3
"""Test of Proposition 4, (2.7) with real compositions (not a proof).
p = 1, Anderson chain on the sites 0..NS-1, J = 1 and J = 2 (M = J+2 for p = 1).
   R_J := (H0+P) o Phi_1 o ... o Phi_J - H0 - Z_1 - ... - Z_J.
Claim: |d_k R(v)| <= C ||v||_a^{2M-1} e^{-4a(M-1)|x_k|} for all modes k, C independent of k, if |v_k| <= ||v||_a e^{-2a|x_k|}.
The vector field of g o Phi is the pull back DPhi^{-1} X_g o Phi; it is computed by integrating the linearized flow backwards.
80-bit arithmetic; the identity is algebraic in (E,T), so rounding in the eigenvectors plays no role."""
import itertools
import sys
import time
import numpy as np

t0 = time.time()
LD, CLD = np.longdouble, np.clongdouble


def con(T, vecs):
    """contract the LAST index of T successively with the vectors in the list"""
    for v in vecs:
        T = T @ v
    return T


def sym(T, r):
    """symmetrize in the first r and in the last r indices"""
    ax = range(r)
    out = np.zeros_like(T)
    n = 0
    for p1 in itertools.permutations(ax):
        for p2 in itertools.permutations(ax):
            out += T.transpose(*p1, *[r + j for j in p2])
            n += 1
    return out / n


def run(seed, NS, hop, a, J, size, verbose=True, trials=6):
    rng = np.random.default_rng(seed)
    V = rng.uniform(-2, 2, NS)
    H = np.diag(V) + hop * (np.eye(NS, k=1) + np.eye(NS, k=-1))
    E, U = np.linalg.eigh(H)
    cen = np.abs(U).argmax(0)
    if sorted(cen) != list(range(NS)):
        return None
    order = np.argsort(cen)
    E, psi = E[order].astype(LD), U[:, order].T.astype(LD)
    x = np.arange(NS)
    P2 = np.einsum('ax,bx,cx,dx->abcd', psi, psi, psi, psi).astype(CLD) / 2          # q q qb qb, lam = 1

    def split(G, r):
        """resonant part and generating function of a tensor of type (r,r)"""
        shp = [(-1,) + (1,) * (2 * r - 1 - j) for j in range(2 * r)]
        S = np.zeros((NS,) * r, dtype=LD)
        idx = np.indices((NS,) * r)
        for j in range(r):
            S = S + E[idx[j]]
        code = np.zeros((NS,) * r, dtype=np.int64)
        srt = np.sort(idx.reshape(r, -1), axis=0).reshape(idx.shape)
        for j in range(r):
            code = code * NS + srt[j]
        dE = S.reshape(S.shape + (1,) * r) - S.reshape((1,) * r + S.shape)
        res = code.reshape(code.shape + (1,) * r) == code.reshape((1,) * r + code.shape)
        Z = np.where(res, G, 0)
        F = np.where(res, 0, 1j * G / np.where(res, 1, dE))
        return Z, F, np.abs(dE[~res]).min()

    Z1, F1, d1 = split(P2, 2)
    gens, Zs = [(F1, 2)], [(Z1, 2)]
    divs = [float(d1)]
    if J == 2:
        G = (Z1 + P2) / 2
        n2 = NS * NS
        # {G,F} = -i r s ( G[n,a;c c'] F[b b';n,d] - G[a a';n,c] F[n,b;d d'] )
        A = np.tensordot(G, F1, axes=([0], [2]))            # a c c' b b' d
        A = A.transpose(0, 3, 4, 1, 2, 5)                    # a b b' ; c c' d
        B = np.tensordot(G, F1, axes=([2], [0]))            # a a' c b d d'
        B = B.transpose(0, 1, 3, 2, 4, 5)
        P3 = sym(-1j * 4 * (A - B), 3)
        Z2, F2, d2 = split(P3, 3)
        gens.append((F2, 3)); Zs.append((Z2, 3)); divs.append(float(d2))

    def XF(T, r, q):
        """-i dF/dqb"""
        qb = q.conj()
        # move: contract r q's (first indices) and r-1 qb's
        W = con(T, [qb] * (r - 1))                           # indices a1..ar c1
        W = np.moveaxis(W, -1, 0)
        return -1j * r * con(W, [q] * r)

    def DXF(T, r, q, xi):
        qb, xib = q.conj(), xi.conj()
        W = np.moveaxis(con(T, [qb] * (r - 1)), -1, 0)
        out = r * con(con(W, [xi]), [q] * (r - 1))
        W2 = np.moveaxis(con(con(T, [xib]), [qb] * (r - 2)), -1, 0)
        out = out + (r - 1) * con(W2, [q] * r)
        return -1j * r * out

    NST = 24

    def flow(T, r, q, sgn=1, xi=None):
        """RK4 with NST steps"""
        h = LD(sgn) / NST
        for _ in range(NST):
            k1 = XF(T, r, q); k2 = XF(T, r, q + h / 2 * k1); k3 = XF(T, r, q + h / 2 * k2); k4 = XF(T, r, q + h * k3)
            if xi is not None:
                l1 = DXF(T, r, q, xi); l2 = DXF(T, r, q + h / 2 * k1, xi + h / 2 * l1)
                l3 = DXF(T, r, q + h / 2 * k2, xi + h / 2 * l2); l4 = DXF(T, r, q + h * k3, xi + h * l3)
                xi = xi + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
            q = q + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return q, xi

    M = J + 2
    best = np.zeros(NS)
    first = np.zeros(NS)
    for trial in range(trials):
        ph = np.exp(1j * rng.uniform(0, 2 * np.pi, NS)).astype(CLD)
        v = LD(size) * np.exp(-2 * LD(a) * x) * ph
        NST = 24
        while True:
            w = v
            for T, r in reversed(gens):
                w, _ = flow(T, r, w)
            xi = -1j * E * w + XF(P2, 2, w)
            back = w
            for T, r in gens:
                back, xi = flow(T, r, back, -1, xi)
            if (np.abs(back - v) / np.abs(v)).max() < 1e-15:
                break
            NST *= 3
            if NST > 700:
                return None                       # generator too large for this size (tiny divisor): sample skipped
        XR = xi - (-1j * E * v)
        for T, r in Zs:
            XR = XR - XF(T, r, v)
        c = np.abs(XR) * np.exp(4 * a * (M - 1) * x) / size ** (2 * M - 1)
        best = np.maximum(best, c.astype(float))
        first = np.maximum(first, (np.abs(XR)).astype(float))
    if verbose:
        print(f"seed {seed}, J = {J}, M = {M}, hopping {hop}, a = {a}, ||v||_a = {size}: smallest divisors {['%.1e' % d for d in divs]}")
        print("   |d_k R|                                  :", " ".join(f"{b:.1e}" for b in first))
        print("   |d_k R| e^{4a(M-1)|x_k|}/||v||^{2M-1}    :", " ".join(f"{b:.1e}" for b in best))
    return best, divs


ok = True
for J, NS, hop, seeds in ((1, 16, 0.02, range(1, 41)), (2, 10, 0.01, range(1, 15))):
    M = J + 2
    print(f"=== J = {J} (M = {M}), {NS} sites, hopping {hop}, a = 0.15: v decays like e^(-2a|x|), claimed decay of d_k R: e^(-{4*(M-1)}a|x_k|)")
    logs, skipped = [], 0
    for seed in seeds:
        r = run(seed, NS, hop, 0.15, J, 0.05, verbose=(seed <= 3), trials=2)
        if r is None:
            skipped += 1
            continue
        logs.append(np.log10(r[0]))
        if seed <= 3:
            r2 = run(seed, NS, hop, 0.15, J, 0.025, verbose=False, trials=2)
            print(f"   homogeneity: constants for ||v|| = 0.05 and 0.025: {r[0].max():.4e}, {r2[0].max():.4e}")
    logs = np.array(logs)
    slope = np.polyfit(np.arange(NS), logs.mean(0), 1)[0]
    print(f"   {len(logs)} potentials used, {skipped} skipped (centres not one to one, or generator too large)")
    print("   mean of log10(|d_k R| e^(4a(M-1)|x_k|)/||v||^(2M-1)) :", " ".join(f"{m:5.2f}" for m in logs.mean(0)))
    print("   max  of the same                                     :", " ".join(f"{m:5.2f}" for m in logs.max(0)))
    print(f"   slope of the mean per site = {slope:.3f} (no growth means <= 0; the proof gives an extra factor (1+|x|)^A e^(-2a|x|), slope {-0.3/np.log(10):.3f} without the power)")
    ok = ok and slope < 0.02
print("time %.0f s" % (time.time() - t0))
print("ALL OK" if ok else "GROWTH SEEN")
