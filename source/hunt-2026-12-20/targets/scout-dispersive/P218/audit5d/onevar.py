# Audit of Lemma 13(c), Prop. 15(B), Prop. 18: only V_i varies, all other V_x are fixed.
#  - number of histories (S^(1),S^(2)) along the line against 2V*/h+2;
#  - a history is in general NOT an interval of V_i; for each history with i in S all functions
#    d = k.xi + s1 nu + s2 nu'  (nu,nu' in spec(H_X+M) u spec(H_Sh), numbered increasingly) are compared at ALL pairs of points of the history:
#    min over pairs of |d-d'|/|V_i-V_i'| (must be >= 5/8 for |k_i| = max|k_l|), and the diameter of {|d|<g} against 3.2 g.
import numpy as np, itertools
rng = np.random.default_rng(5)
Vs = 1.0

def dist(X): return np.abs(X[:, None, :] - X[None, :, :]).sum(-1)

def good2(V, D, eps, A, p0, kap, cand):
    n = len(V); H = np.diag(V) + eps * (D == 1); E, W = np.linalg.eigh(H); out = []
    for j in cand:
        a = np.argmax(np.abs(W[j])); keep = np.arange(n) != j
        K = H[np.ix_(keep, keep)] - E[a] * np.eye(n - 1)
        try: G = np.linalg.inv(K)
        except np.linalg.LinAlgError: continue
        dj = D[keep, j]
        bound = A * eps**-0.25 * (1.0 + dj[:, None] + dj[None, :])**p0 * np.exp(-kap * D[np.ix_(keep, keep)])
        if np.all((np.abs(G) <= bound) | (bound < 1e-11)): out.append(j)
    return tuple(out)

def open_ring(V, D, eps, S):
    """xi, M (block form) for exact eigenvectors of H_B"""
    n = len(V); S = np.array(S, dtype=int); R = np.setdiff1d(np.arange(n), S)
    H = np.diag(V) + eps * (D == 1)
    if len(S) == 0: return np.zeros(0), np.zeros((n, n)), S, R
    E, W = np.linalg.eigh(H); P0 = np.zeros((n, len(S))); xi = np.zeros(len(S))
    for i, j in enumerate(S):
        a = np.argmax(np.abs(W[j])); xi[i] = E[a]; P0[:, i] = W[:, a] / W[j, a]
    Phi = P0 / np.linalg.norm(P0, axis=0); A1, F1 = Phi[S], Phi[R]
    s2, Q = np.linalg.eigh(A1 @ A1.T); s = Q @ np.diag(np.sqrt(s2)) @ Q.T; o = np.linalg.solve(s, A1); Fp = F1 @ o.T
    g = np.linalg.inv(np.eye(len(S)) + s); U = np.zeros((n, len(R))); U[S] = -Fp.T; U[R] = np.eye(len(R)) - Fp @ g @ Fp.T
    return xi, U.T @ H @ U - H[np.ix_(R, R)], S, R

def experiment(d, R1, R2, ell, eps, h, A, p0, kap, N, nk, seed):
    rng = np.random.default_rng(seed)
    g = range(-R2, R2 + 1)
    X = np.array([x for x in itertools.product(g, repeat=d) if sum(map(abs, x)) <= R2]); r = np.abs(X).sum(1); D = dist(X); n = len(X)
    B1 = np.where(r <= R1 - 1)[0]; B2 = np.where((r >= R1 + 2) & (r <= R2 - 1))[0]
    in1 = np.where(r < R1 - ell)[0]; in2 = np.where((r > R1 + ell) & (r < R2 - ell))[0]
    Sh = np.where(r >= R2 - ell)[0]
    V = rng.uniform(-Vs, Vs, n)
    results = []
    for region, name in ((in1, "ring 1"), (in2, "ring 2")):
        i = rng.choice(region)
        grid = np.sort(rng.uniform(-Vs, Vs, N)); hist = {}
        cache = {}
        for t in grid:
            V[i] = t
            key = np.floor(t / h)
            if key not in cache:
                VR = np.floor(V / h) * h
                S1 = good2(VR[B1], D[np.ix_(B1, B1)], eps, A, p0, kap, [np.where(B1 == j)[0][0] for j in in1])
                S2 = good2(VR[B2], D[np.ix_(B2, B2)], eps, A, p0, kap, [np.where(B2 == j)[0][0] for j in in2])
                cache[key] = (tuple(B1[list(S1)]), tuple(B2[list(S2)]))
            hist.setdefault(cache[key], []).append(t)
        nh = len(hist); worst = 9.9; worstdiam = 0.0; npairs = 0; nint = 0; skipped = 0
        HSh = lambda V: np.linalg.eigvalsh(np.diag(V[Sh]) + eps * (D[np.ix_(Sh, Sh)] == 1))
        big = sorted(hist.items(), key=lambda kv: -len(kv[1]))[:12]
        for (S1, S2), ts in big:
            if i not in S1 + S2: skipped += 1; continue
            if len(ts) < 2: continue
            idx = np.searchsorted(grid, ts); nint = max(nint, 1 + int(np.sum(np.diff(idx) > 1)))
            S = np.array(sorted(S1 + S2)); XX = np.setdiff1d(np.arange(n), S)
            XI = []; EV = []
            for t in ts:
                V[i] = t
                H = np.diag(V) + eps * (D == 1)
                M = np.zeros((n, n)); xi = np.zeros(n)
                for B, SS in ((B1, S1), (B2, S2)):
                    loc = [int(np.where(B == j)[0][0]) for j in SS]
                    x_, M_, S_, R_ = open_ring(V[B], D[np.ix_(B, B)], eps, loc)
                    xi[B[S_]] = x_; M[np.ix_(B[R_], B[R_])] += M_
                EV.append(np.concatenate([np.linalg.eigvalsh((H + M)[np.ix_(XX, XX)]), HSh(V)])); XI.append(xi[S])
            XI = np.array(XI); EV = np.array(EV); ts = np.array(ts); ii = int(np.where(S == i)[0][0])
            for q in range(nk):
                ki = rng.integers(1, 4) * rng.choice([-1, 1]); k = rng.integers(-abs(ki), abs(ki) + 1, len(S)) * (rng.random(len(S)) < 0.4); k[ii] = ki
                base = XI @ k
                a, b = rng.integers(0, EV.shape[1], 2); s1, s2 = rng.choice([-1, 0, 1], 2)
                f = base + s1 * EV[:, a] + s2 * EV[:, b]
                o = np.argsort(ts); tt = ts[o]; ff = f[o]
                dt = tt[None, :] - tt[:, None]; df = np.abs(ff[None, :] - ff[:, None]); iu = np.triu_indices(len(tt), 1)
                worst = min(worst, (df[iu] / dt[iu]).min()); npairs += len(iu[0])
                for c in np.quantile(ff, [0.1, 0.5, 0.9]):
                    for gm in (0.3, 0.03):
                        sel = tt[np.abs(ff - c) < gm]
                        if len(sel) > 1: worstdiam = max(worstdiam, (sel.max() - sel.min()) / gm)
        print("d=%d n=%d eps=%.0e h=%.0e seed %d, i in %s: histories %d (bound %d), most intervals of one history %d, pairs %.1e: min slope quotient %.4f (>= 0.625), max diam/g %.3f (<= 3.2)"
              % (d, n, eps, h, seed, name, nh, 2 * Vs / h + 2, nint, npairs, worst, worstdiam), flush=True)

if __name__ == "__main__":
    for seed in range(4):
        experiment(1, 14, 34, 3, 1e-2, 2e-2, 1.0, 1, 1.5, 500, 60, seed)
    for seed in range(3):
        experiment(1, 14, 34, 3, 1e-3, 5e-3, 1.0, 1, 3.0, 500, 60, 10 + seed)
    for seed in range(2):
        experiment(2, 5, 12, 2, 3e-3, 2e-2, 1.0, 2, 2.0, 250, 40, 20 + seed)
