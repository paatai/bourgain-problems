# Audit of Section 10, Lemma 14 (and Lemmas 11, 12): all good sites of a ring are opened at once.
# For random V and V' that differ on many sites of S' by amounts of order 1 (S' = sites that are good for V and for V'):
#  - H_B psi_j = xi_j psi_j, orthogonality, unitarity of (Phi,U), the quadratic form with M;
#  - quotients left side / (power of eps times |dV|_1) in (a), (b), (10.2) for growing |S'|: they must not grow.
# "good" here: |G_{B\j}(x,y;xi_j)| <= A eps^(-1/4) (1+|x-j|+|y-j|)^p0 exp(-kap|x-y|) for all pairs for which the right side is > 1e-11
# (p0 and kap are parameters, so that bad sites occur; the text has p0 = 4d+4, kap = 8).
import numpy as np, sys
rng = np.random.default_rng(11)

def ring(d, a, b):
    if d == 1:
        X = [(x,) for x in range(-b, b + 1) if a <= abs(x) <= b]
    else:
        X = [(x, y) for x in range(-b, b + 1) for y in range(-b, b + 1) if a <= abs(x) + abs(y) <= b]
    X = np.array(X)
    D = np.abs(X[:, None, :] - X[None, :, :]).sum(-1)
    return X, D

def goodset(V, D, eps, A, p0, kap, cand):
    """eigenvalue of H_B at j (largest component at j), test of the Green function of B minus j at this energy"""
    n = len(V)
    H = np.diag(V) + eps * (D == 1)
    E, W = np.linalg.eigh(H)
    good, xi = [], {}
    for j in cand:
        a = np.argmax(np.abs(W[j]))
        keep = np.arange(n) != j
        K = H[np.ix_(keep, keep)] - E[a] * np.eye(n - 1)
        try:
            G = np.linalg.inv(K)
        except np.linalg.LinAlgError:
            continue
        dj = D[keep, j]
        bound = A * abs(eps)**-0.25 * (1.0 + dj[:, None] + dj[None, :])**p0 * np.exp(-kap * D[np.ix_(keep, keep)])
        if np.all((np.abs(G) <= bound) | (bound < 1e-11)):
            good.append(j); xi[j] = E[a]
    return good, xi

def opening(V, D, eps, S):
    n = len(V); S = np.array(S, dtype=int); R = np.setdiff1d(np.arange(n), S)
    H = np.diag(V) + eps * (D == 1)
    E, W = np.linalg.eigh(H)
    P0 = np.zeros((n, len(S))); xi = np.zeros(len(S))
    for i, j in enumerate(S):
        a = np.argmax(np.abs(W[j])); xi[i] = E[a]; P0[:, i] = W[:, a] / W[j, a]
    Phi = P0 / np.linalg.norm(P0, axis=0)
    A1, F1 = Phi[S], Phi[R]
    s2, Q = np.linalg.eigh(A1 @ A1.T)
    s = Q @ np.diag(np.sqrt(s2)) @ Q.T
    o = np.linalg.solve(s, A1)
    Fp = F1 @ o.T
    g = np.linalg.inv(np.eye(len(S)) + s)
    U = np.zeros((n, len(R)))
    U[S] = -Fp.T
    U[R] = np.eye(len(R)) - Fp @ g @ Fp.T
    HR = H[np.ix_(R, R)]
    X = (D[np.ix_(R, S)] == 1).astype(float); HS = H[np.ix_(S, S)]
    Dm = U[R]
    HF = HR @ Fp
    M = Fp @ HS @ Fp.T - Fp @ (eps * X).T @ Dm - Dm @ (eps * X) @ Fp.T - Fp @ g @ HF.T - HF @ g @ Fp.T + Fp @ g @ (Fp.T @ HF) @ g @ Fp.T
    T = np.hstack([Phi, U])
    Z = T.T @ H @ T
    Z0 = np.zeros((n, n)); k = len(S)
    Z0[:k, :k] = np.diag(xi); Z0[k:, k:] = HR + M
    err = max(np.abs(T.T @ T - np.eye(n)).max(), np.abs(Z - Z0).max(), np.abs(P0.T @ P0 - np.diag((P0**2).sum(0))).max(),
              np.abs(H @ P0 - P0 * xi).max())
    return dict(S=S, R=R, xi=xi, P0=P0, Phi=Phi, U=U, M=M, err=err)

def run(d, a, b, eps, A, p0, kap, frac, maxcand=None):
    X, D = ring(d, a, b)
    n = len(X)
    r = np.abs(X).sum(1)
    cand = np.where((r > a + 2) & (r < b - 2))[0]
    if maxcand and len(cand) > maxcand:
        cand = np.sort(rng.choice(cand, maxcand, replace=False))
    V = rng.uniform(-1, 1, n)
    V1 = V.copy()
    T = [j for j in cand if rng.random() < frac]
    V1[T] = rng.uniform(-1, 1, len(T))
    for it in range(60):
        g0, _ = goodset(V, D, eps, A, p0, kap, cand)
        g1, _ = goodset(V1, D, eps, A, p0, kap, cand)
        S = sorted(set(g0) & set(g1))
        badT = [j for j in np.where(V1 != V)[0] if j not in S]
        if not badT:
            break
        V1[badT] = V[badT]
    changed = np.where(V1 != V)[0]
    o0, o1 = opening(V, D, eps, S), opening(V1, D, eps, S)
    dV = np.abs(V1 - V).sum()
    S = o0['S']; R = o0['R']; e = abs(eps)
    distS = D[:, S].min(1)
    q = {}
    q['err'] = max(o0['err'], o1['err'])
    q['a: sum|d(xi-V)|/(eps^1.5|dV|)'] = np.abs((o0['xi'] - V[S]) - (o1['xi'] - V1[S])).sum() / (e**1.5 * dV)
    q['a: |d psi| e^{2|x-j|}/(eps^.5|dV|)'] = (np.abs(o0['P0'] - o1['P0']) * np.exp(np.minimum(2.0 * D[:, S], 25))).max() / (e**.5 * dV)
    q['b: |dM|_op/(eps|dV|)'] = np.linalg.norm(o0['M'] - o1['M'], 2) / (e * dV)
    W2 = np.exp(np.minimum(0.25 * D[np.ix_(R, R)] + 0.5 * distS[R][:, None] + 0.5 * distS[R][None, :], 25))
    q['10.2: |M|/eps'] = (np.abs(o0['M']) * W2).max() / e
    q['10.2: |dM|/(eps|dV|)'] = (np.abs(o0['M'] - o1['M']) * W2).max() / (e * dV)
    q['10.2: |U-1|/eps'] = (np.abs(o0['U'][R] - np.eye(len(R))) * W2).max() / e
    q['10.2: |U_jy|/eps^.5'] = np.abs(o0['U'][S]).max() / e**.5
    q['offdiag Phi/eps^.5'] = np.abs(o0['Phi'][S] - np.diag(np.diag(o0['Phi'][S]))).max() / e**.5
    q['min Phi_jj'] = np.diag(o0['Phi'][S]).min()
    print("d=%d ring %d..%d (%d sites), eps=%.0e, kap=%.1f: candidates %d, |S'|=%d, changed %d, |dV|_1=%.1f" % (d, a, b, n, eps, kap, len(cand), len(S), len(changed), dV))
    print("    " + "; ".join("%s=%.2g" % kv for kv in q.items()), flush=True)

if __name__ == "__main__":
    for b in (30, 60, 120, 240):
        run(1, 4, b, 1e-3, 1.0, 1, 3.0, 0.5)
    for b in (30, 60, 120):
        run(1, 4, b, 1e-5, 1.0, 1, 6.0, 0.5)
    for b in (9, 12, 15):
        run(2, 3, b, 1e-4, 1.0, 2, 4.0, 0.5)
    run(2, 3, 13, 1e-3, 1.0, 2, 2.5, 0.5)
    run(2, 3, 13, 1e-5, 1.0, 2, 6.0, 0.7)
