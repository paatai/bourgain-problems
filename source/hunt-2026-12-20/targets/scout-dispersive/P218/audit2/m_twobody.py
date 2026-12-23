# Tests for remark R6 of AUDIT2.md (AI-generated; evidence only).
# D finite, H = eps Delta + V on D, P = (psi_i(x)^2), L_o = off-diagonal part of B -> [H,B] on matrices B with zero diagonal,
# lambda_o = smallest |eigenvalue| of L_o. Claim: |P^T sig|_2 >= |sig|_2 lambda_o / (lambda_o^2 + 8 d eps^2)^{1/2} for all real sig.
#  (a) the claim, and det(L: Sym_o -> Anti) = +- det(d c_i / d V_x), c_i = coefficients of the characteristic polynomial
#  (b) size of the smallest singular value of P for growing boxes, all tuples of eigenvalues at once
import itertools, math
import numpy as np

rng = np.random.default_rng(218)


def adj(shape):
    pts = list(itertools.product(*[range(s) for s in shape]))
    X = np.array(pts)
    return (np.abs(X[:, None] - X[None]).sum(2) == 1).astype(float)


def two_body(H):
    # matrix of S -> [H,S], S symmetric with zero diagonal, in the coordinates x < y (domain and range), size n(n-1)/2
    n = len(H)
    iu = np.triu_indices(n, 1)
    M = np.zeros((len(iu[0]),) * 2)
    for c, (a, b) in enumerate(zip(*iu)):
        S = np.zeros((n, n)); S[a, b] = S[b, a] = 1
        M[:, c] = (H @ S - S @ H)[iu]
    return M


print("(a) smallest singular value of P against the lower bound; comparison of the two determinants")
for shape, eps in [((6,), .5), ((9,), 1.), ((3, 3), .5), ((4, 3), .3), ((2, 2, 2), .4)]:
    A, d = adj(shape), len(shape)
    n, worst, dets = len(A), np.inf, []
    for _ in range(300):
        H = eps * A + np.diag(rng.uniform(-1, 1, n))
        E, U = np.linalg.eigh(H)
        P = (U ** 2).T
        L = two_body(H)
        lam = np.linalg.svd(L, compute_uv=False)[-1]
        s = np.linalg.svd(P, compute_uv=False)[-1]
        worst = min(worst, s / (lam / math.sqrt(lam ** 2 + 8 * d * eps ** 2)))
        vand = np.prod([E[j] - E[i] for i in range(n) for j in range(i + 1, n)])
        dets.append(abs(np.linalg.det(L)) / abs(np.linalg.det(P) * vand))
    print(f"  D = {shape}, eps = {eps}: min over 300 samples of sigma_min(P)/bound = {worst:.3f};  |det L| / |det P prod(E_j-E_i)| between {min(dets):.8f} and {max(dets):.8f}")

print("(b) sigma_min(P), uniform law on [-1,1]: median and 1% quantile; exponent = slope of log(median) in log(number of sites)")
for d, eps, sides, S in [(1, .5, (8, 16, 32, 64, 128, 256), 300), (1, .2, (8, 16, 32, 64, 128, 256), 300), (2, .1, (4, 6, 8, 12, 16), 300), (2, .3, (4, 6, 8, 12, 16), 300)]:
    med, q, N = [], [], []
    for L in sides:
        A = eps * adj((L,) * d)
        n = len(A)
        v = []
        for _ in range(S):
            E, U = np.linalg.eigh(A + np.diag(rng.uniform(-1, 1, n)))
            v.append(np.linalg.svd(U ** 2, compute_uv=False)[-1])
        med.append(np.median(v)); q.append(np.quantile(v, .01)); N.append(n)
    sl = np.diff(np.log(med)) / np.diff(np.log(N))
    print(f"  d={d} eps={eps} sites {N}: median " + " ".join(f"{x:.1e}" for x in med) + "; 1% " + " ".join(f"{x:.1e}" for x in q) + "; slopes " + " ".join(f"{x:.2f}" for x in sl))
