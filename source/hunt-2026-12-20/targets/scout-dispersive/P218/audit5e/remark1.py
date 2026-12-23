# Audit of Remark 1 (ring modes against eigenfunctions of H) and of the density statement.  d = 1 and d = 2, H on the box Lam_{M+1}, rings B_1..B_M.
# For n in S^(m): distance of psi_n to the nearest eigenfunction phi_j of H (up to sign), number of j that are used twice, residual ||(H-E_n)psi_n||, smallest gap;
# conversely: eigenfunctions of H centred in B_m farther than 2 ell from its boundary that are not reached.
import os
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import itertools
import numpy as np

def run(d, L, M, eps, ell, seed):
    R = [0] + [L * 2**m for m in range(1, M + 2)]; X = np.array(list(itertools.product(range(-R[M + 1], R[M + 1] + 1), repeat=d))); sup = np.abs(X).max(1); N = len(X)
    rng = np.random.default_rng(seed); V = rng.uniform(-1, 1, N); H = np.diag(V)
    for i in range(d):
        side = 2 * R[M + 1] + 1; step = side**(d - 1 - i); ok = np.where(X[:, i] < R[M + 1])[0]; H[ok, ok + step] = H[ok + step, ok] = eps
    e, P = np.linalg.eigh(H); cen = np.abs(P).argmax(0); used = {}; worst = 0; res = 0; nS = nall = 0; bad = 0
    for m in range(1, M + 1):
        B = np.where((sup <= R[m]) & (sup > (R[m - 1] if m > 1 else -1)))[0]; E, W = np.linalg.eigh(H[np.ix_(B, B)]); c = B[np.abs(W).argmax(0)]; nall += len(B)
        dp = R[m] + 1 - sup[c]; dm = np.maximum(np.abs(X[c]) - R[m - 1], 0).sum(1) if m > 1 else np.full(len(c), 10**9); S = np.where((dp > ell) & (dm > ell))[0]; nS += len(S)
        for n in S:
            v = np.zeros(N); v[B] = W[:, n]; o = P.T @ v; j = np.abs(o).argmax(); worst = max(worst, np.linalg.norm(v - np.sign(o[j]) * P[:, j])); used[j] = used.get(j, 0) + 1; res = max(res, np.linalg.norm(H @ v - E[n] * v))
        cx = X[cen]; cs = np.abs(cx).max(1); inside = (R[m] + 1 - cs > 2 * ell) & (cs <= R[m]) & ((np.maximum(np.abs(cx) - R[m - 1], 0).sum(1) > 2 * ell) if m > 1 else True)
        bad += sum(1 for j in np.where(inside)[0] if j not in used)
    return worst, sum(1 for v in used.values() if v > 1), res, np.diff(e).min(), nS / nall, bad

print(" d eps  ell | max ||psi_n -+ phi_j||  used twice  residual  smallest gap  |S|/|N|  not reached | e^{-ell}")
for d, L, M, eps, ells in ((1, 40, 3, .05, (4, 8, 12, 16)), (1, 40, 3, .02, (4, 8, 12)), (2, 3, 2, .02, (1, 2, 3)), (2, 5, 1, .02, (2, 4, 6, 8)), (2, 5, 1, .005, (2, 4, 6, 8))):
    for ell in ells:
        r = [run(d, L, M, eps, ell, sd) for sd in range(3)]
        print("%2d %.3f %3d | %.1e  %d  %.1e  %.1e  %.2f  %d | %.1e" % (d, eps, ell, max(x[0] for x in r), sum(x[1] for x in r), max(x[2] for x in r), min(x[3] for x in r), min(x[4] for x in r), sum(x[5] for x in r), np.exp(-ell)), flush=True)
