# Audit 2 of P218 (CONSTRUCTOR2.md): tests for remark R0 of AUDIT2.md. Lemma R: E |g|^(-t) <= C for 0 < t < 1, g = <delta_x,(A-z)^{-1}delta_y>, A = H_Lam with V_y -> K_0. One core.
# x = x^0,...,x^n = y shortest path in Lam; F = path u neighbours of x^0,...,x^{n-1}; N = neighbours of F in Lam\F; Z = Schur complement on N minus diag(V_N) (does not depend on V on F u N).
# MM = [[A_FF - z, eps T^t],[eps T, diag(V_N) + Z]].
# (1) |g| = |det MM without row y and column x| / |det MM|.
# (2) det(MM without row y, column x) is affine in each V_v; for K in N the coefficient of prod V_v over v in (F minus path) u (N minus K) is +- eps^n det Z_KK, for all values of V on the path.
# (3) max_K |det Z_KK| >= c_n max_{I,J} |det Z_IJ| for complex symmetric matrices (K = empty set gives 1); proof by principal pivots, c_2 = 1/sqrt(2).
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
from itertools import product, combinations
rng = np.random.default_rng(11); det = np.linalg.det; inv = np.linalg.inv
adj = lambda p, q: sum(abs(a - b) for a, b in zip(p, q)) == 1
def op(S, V, eps):
    n = len(S); A = np.zeros((n, n), complex)
    for i in range(n):
        A[i, i] = V[S[i]]
        for j in range(n):
            if adj(S[i], S[j]): A[i, j] = eps
    return A
def path(S, x, y):                                 # shortest path in the graph S (breadth first), None if x, y are not connected
    prev = {y: None}; todo = [y]
    for v in todo:
        for w in S:
            if w not in prev and adj(v, w): prev[w] = v; todo.append(w)
    if x not in prev: return None
    P = [x]
    while P[-1] != y: P.append(prev[P[-1]])
    return P
e1 = e2 = 0.; cnt = coef = 0; ln = 0
for d, L, reps in ((1, 9, 80), (2, 5, 150), (3, 3, 60)):
    for _ in range(reps):
        eps = rng.uniform(0.2, 1.5); z = complex(rng.uniform(-2, 2), rng.uniform(0.02, 1)); box = list(product(range(L), repeat=d)); S = [s for s in box if rng.random() < 0.75]
        if len(S) < 2: continue
        x, y = [S[i] for i in rng.choice(len(S), 2, replace=False)]; P = path(S, x, y)
        if P is None: continue
        n = len(P) - 1; ln = max(ln, n); F = P + [w for w in S if w not in P and any(adj(w, p) for p in P[:-1])]; N = [u for u in S if u not in F and any(adj(u, f) for f in F)]; rest = [s for s in S if s not in F and s not in N]
        assert not any(adj(u, p) for u in N for p in P[:-1])
        V = {s: rng.uniform(-1, 1) for s in S}; V[y] = 3 * (1 + 2 * d * eps); S2 = F + N + rest; A = op(S2, V, eps) - z * np.eye(len(S2)); f, k = len(F), len(N); a = f + k
        MM = A[:a, :a] - (A[:a, a:] @ inv(A[a:, a:]) @ A[a:, :a] if rest else 0); Z = MM[f:, f:] - np.diag([V[u] for u in N]) if k else np.zeros((0, 0)); rows = [i for i in range(a) if F[n] != (F + N)[i]]; cols = list(range(1, a))
        g = inv(A)[0, n]; num = det(MM[np.ix_(rows, cols)]); e1 = max(e1, abs(abs(num / det(MM)) / abs(g) - 1)); cnt += 1
        var = list(range(n + 1, a)); q = len(var)
        if q <= 9 and coef < 120:
            coef += 1; val = np.zeros(2 ** q, complex)
            for b in range(2 ** q):
                M1 = MM.copy()
                for i, v in enumerate(var): M1[v, v] += (b >> i & 1) - V[(F + N)[v]]
                val[b] = det(M1[np.ix_(rows, cols)])
            for i in range(q):                     # Moebius transform: coefficients of the polynomial that is affine in each variable
                for b in range(2 ** q):
                    if b >> i & 1: val[b] -= val[b ^ (1 << i)]
            sc = max(1, np.abs(val).max())
            for r in range(k + 1):
                for K in combinations(range(k), r):
                    b = sum(1 << i for i, v in enumerate(var) if v < f or (v - f) not in K); dz = det(Z[np.ix_(K, K)]) if r else 1.; e2 = max(e2, abs(abs(val[b]) - abs(eps) ** n * abs(dz)) / sc)
print('(1): %d random sets, d <= 3, distance up to %d: largest relative error %.1e;   (2): %d sets, all K: largest error %.1e' % (cnt, ln, e1, coef, e2))
def ratio(Z):
    n = len(Z); pr = 1.; al = 1.
    for k in range(1, n + 1):
        for I in combinations(range(n), k):
            for J in combinations(range(n), k):
                t = abs(det(Z[np.ix_(I, J)])); al = max(al, t); pr = max(pr, t) if I == J else pr
    return pr / al
for n in (2, 3, 4):
    best = 9.
    for rep in range(200 if n < 4 else 40):
        q = lambda sc: rng.normal(size=(n, n)) * 10 ** rng.uniform(-sc, sc, (n, n)) + 1j * rng.normal(size=(n, n)) * 10 ** rng.uniform(-sc, sc, (n, n)); Z = q(1.5); Z = Z + Z.T; r = ratio(Z); st = 0.3
        for _ in range(150 if n < 4 else 60):
            D = q(0) * st * np.abs(Z).max(); Y = Z + D + D.T; t = ratio(Y)
            if t < r: r, Z = t, Y
            else: st *= 0.97
        best = min(best, r)
    print('(3): n = %d, smallest quotient max|principal minor|/max|minor| found: %.3f' % (n, best))
for d, x, y, Ls in ((1, (0,), (4,), (12, 40)), (2, (1, 1), (3, 3), (5, 8, 11)), (3, (1, 1, 1), (2, 2, 2), (4, 5))):
    for L in Ls:
        eps = 0.5; box = list(product(range(L), repeat=d)); base = op(box, {s: 0. for s in box}, eps).real; ix, iy = box.index(x), box.index(y); g = []
        for _ in range(6000 if len(box) < 70 else 2500):
            v = rng.uniform(-1, 1, len(box)); v[iy] = 3 * (1 + 2 * d * eps); E = rng.choice([0., 0.7, 1.3]); e = np.zeros(len(box)); e[iy] = 1; g.append(abs(np.linalg.solve(base + np.diag(v - E), e)[ix]))
        g = np.array(g); print('d = %d, box side %2d, distance %d, real E: E|g|^(-0.45) = %5.2f;  P(|g| <= t) for t = 1e-1, 1e-2, 1e-3: %s' % (d, L, sum(abs(a - b) for a, b in zip(x, y)), (g ** -0.45).mean(), ' '.join('%.4f' % (g <= t).mean() for t in (1e-1, 1e-2, 1e-3))))
# exponents of the changed proof (kappa -> 0): s < 1/(m^2+m+1) in Theorems A and B, loss in the centres > d m^3 + d m^2 + (4d+3) m
print(' m | 1/s must exceed | loss in the centres must exceed, d = 1, 2, 3')
for m in (1, 2, 3, 4, 6, 10): print('%2d | %15d |' % (m, m * m + m + 1), ' '.join('%7d' % (d * m ** 3 + d * m ** 2 + (4 * d + 3) * m) for d in (1, 2, 3)))
